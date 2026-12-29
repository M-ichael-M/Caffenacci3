from __future__ import annotations

import secrets
import string
from datetime import datetime, timedelta

from fastapi import APIRouter, BackgroundTasks, Depends, HTTPException, Request, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.orm import Session

from app.core.auth import get_current_cafe
from app.core.auth_rate import check_limit
from app.core.database import get_db
from app.core.config import settings
from app.core.cafe_time import cafe_tz_name
from app.core.currency import cafe_currency
from app.core.security import request_token_payload, create_access_token, revoke_session
from app.core.time import utcnow
from app.core.emailer import send_employee_invite_email, email_lang_for_country
from app.models.cafe import Cafe
from app.models.cafe_profile import CafeProfile, ProfileEmployee
from app.models.order import OrderSettings
from app.models.reservation import ReservationSettings
from app.models.loyalty import LoyaltySettings
from app.schemas.employee_auth import (
    EmployeeLoginIn, EmployeeLoginOut, EmployeeVerifyOut, InviteSentOut,
)

router = APIRouter(prefix="/employee-auth", tags=["employee-auth"])
bearer_scheme = HTTPBearer()

INVITE_CODE_TTL_MINUTES = 30
CODE_ALPHABET = string.ascii_uppercase + string.digits


def _generate_code(db: Session, *, check_employee: bool, check_cafe: bool) -> str:
    while True:
        code = "".join(secrets.SystemRandom().choices(CODE_ALPHABET, k=8))
        exists = False
        if check_employee:
            exists = exists or db.query(ProfileEmployee).filter(ProfileEmployee.invite_code == code).first()
        if check_cafe:
            exists = exists or db.query(Cafe).filter(Cafe.staff_code == code).first()
        if not exists:
            return code


def ensure_staff_code(cafe: Cafe, db: Session) -> str:
    if not cafe.staff_code:
        cafe.staff_code = _generate_code(db, check_employee=False, check_cafe=True)
        db.commit()
        db.refresh(cafe)
    return cafe.staff_code


# ── Właściciel: zaproś / usuń dostęp ────────────────────────────────────────
# (montowane pod /profile w main.py, ale trzymane tutaj razem z resztą logiki)

@router.post("/employees/{employee_id}/invite", response_model=InviteSentOut,
             summary="Wyślij (lub wyślij ponownie) zaproszenie do aplikacji pracowniczej")
def invite_employee(
    employee_id: str,
    background_tasks: BackgroundTasks,
    request: Request,
    current_cafe: Cafe = Depends(get_current_cafe),
    db: Session = Depends(get_db),
):
    employee = (
        db.query(ProfileEmployee)
        .join(CafeProfile, ProfileEmployee.profile_id == CafeProfile.id)
        .filter(ProfileEmployee.id == employee_id, CafeProfile.cafe_id == current_cafe.id)
        .first()
    )
    if not employee:
        raise HTTPException(404, detail="Pracownik nie istnieje.")
    if not employee.email:
        raise HTTPException(400, detail="Ten pracownik nie ma przypisanego adresu e-mail.")

    check_limit(db, request, "account_email", employee.email, mail=True, actor=f"cafe:{current_cafe.id}")
    employee.invite_code = _generate_code(db, check_employee=True, check_cafe=False)
    employee.invite_code_expires_at = utcnow() + timedelta(minutes=INVITE_CODE_TTL_MINUTES)
    employee.invited_at = utcnow()
    db.commit()

    background_tasks.add_task(
        send_employee_invite_email,
        employee.email, current_cafe.cafe_name, employee.invite_code,
        email_lang_for_country(current_cafe.country),
        INVITE_CODE_TTL_MINUTES,
    )
    return InviteSentOut()


@router.delete("/employees/{employee_id}/access", status_code=status.HTTP_204_NO_CONTENT,
               summary="Usuń dostęp pracownika do aplikacji")
def revoke_employee_access(
    employee_id: str,
    current_cafe: Cafe = Depends(get_current_cafe),
    db: Session = Depends(get_db),
):
    employee = (
        db.query(ProfileEmployee)
        .join(CafeProfile, ProfileEmployee.profile_id == CafeProfile.id)
        .filter(ProfileEmployee.id == employee_id, CafeProfile.cafe_id == current_cafe.id)
        .first()
    )
    if not employee:
        raise HTTPException(404, detail="Pracownik nie istnieje.")
    employee.access_enabled = False
    employee.invite_code = None
    employee.invite_code_expires_at = None
    db.commit()


# ── Pracownik: logowanie i weryfikacja ──────────────────────────────────────

@router.post("/login", response_model=EmployeeLoginOut, summary="Logowanie pracownika w aplikacji mobilnej")
def employee_login(payload: EmployeeLoginIn, request: Request, db: Session = Depends(get_db)):
    check_limit(db, request, "employee_login",
                f"{payload.cafe_code.strip().upper()}:{payload.employee_code.strip().upper()}",
                cafe_code=payload.cafe_code)
    cafe = db.query(Cafe).filter(Cafe.staff_code == payload.cafe_code.strip().upper()).first()
    if not cafe:
        raise HTTPException(401, detail="Nieprawidłowy kod kawiarni lub pracownika.")

    employee = (
        db.query(ProfileEmployee)
        .join(CafeProfile, ProfileEmployee.profile_id == CafeProfile.id)
        .filter(
            CafeProfile.cafe_id == cafe.id,
            ProfileEmployee.invite_code == payload.employee_code.strip().upper(),
        )
        .first()
    )
    if not employee:
        raise HTTPException(401, detail="Nieprawidłowy kod pracownika.")

    if not employee.invite_code_expires_at or utcnow() > employee.invite_code_expires_at:
        raise HTTPException(401, detail="Kod zaproszenia wygasł. Poproś właściciela kawiarni o nowe zaproszenie.")
    employee.access_enabled = True
    employee.access_granted_at = utcnow()
    employee.invite_code = None  # kod działa tylko raz
    employee.invite_code_expires_at = None
    db.commit()
    db.refresh(employee)

    token = create_access_token(
        data={"sub": employee.id, "role": "employee"},
        expires_minutes=settings.EMPLOYEE_TOKEN_EXPIRE_MINUTES,
        db=db,
    )
    return EmployeeLoginOut(
        access_token=token,
        employee_id=employee.id,
        full_name=employee.full_name,
        role=employee.role,
        cafe_id=cafe.id,
        cafe_name=cafe.cafe_name,
    )


def _employee_session(request: Request, db: Session) -> dict:
    bearer = request.headers.get("authorization", "")
    claims = request_token_payload(request, bearer[7:], db) if bearer.lower().startswith("bearer ") else None
    if not claims or claims.get("role") != "employee":
        raise HTTPException(401, detail="Nieprawidłowy lub wygasły token.")
    employee = db.get(ProfileEmployee, claims["sub"])
    if not employee or not employee.access_enabled:
        raise HTTPException(401, detail="Dostęp pracownika został cofnięty.")
    return claims


@router.post("/refresh")
def employee_refresh(request: Request, db: Session = Depends(get_db)):
    claims = _employee_session(request, db)
    token = create_access_token(
        {"sub": claims["sub"], "role": "employee", "sst": claims["sst"], "sid": claims["sid"]},
        expires_minutes=settings.EMPLOYEE_TOKEN_EXPIRE_MINUTES, db=db,
    )
    return {"access_token": token, "token_type": "bearer"}


@router.post("/logout")
def employee_logout(request: Request, db: Session = Depends(get_db)):
    revoke_session(_employee_session(request, db), db)
    return {"ok": True}


@router.get("/verify", response_model=EmployeeVerifyOut,
            summary="Sprawdź czy pracownik nadal ma dostęp (wywoływane przy każdym otwarciu aplikacji)")
def employee_verify(
    request: Request,
    credentials: HTTPAuthorizationCredentials = Depends(bearer_scheme),
    db: Session = Depends(get_db),
):
    payload = request_token_payload(request, credentials.credentials, db)
    if not payload or payload.get("role") != "employee":
        raise HTTPException(401, detail="Nieprawidłowy lub wygasły token.")

    employee = db.query(ProfileEmployee).filter(ProfileEmployee.id == payload.get("sub")).first()
    if not employee or not employee.access_enabled:
        raise HTTPException(401, detail="Dostęp pracownika został cofnięty.")

    profile = db.query(CafeProfile).filter(CafeProfile.id == employee.profile_id).first()
    if not profile:
        raise HTTPException(404, detail="Kawiarnia nie znaleziona.")
    cafe = db.query(Cafe).filter(Cafe.id == profile.cafe_id).first()
    if not cafe:
        raise HTTPException(404, detail="Kawiarnia nie znaleziona.")

    order_settings = db.query(OrderSettings).filter(OrderSettings.cafe_id == cafe.id).first()
    res_settings = db.query(ReservationSettings).filter(ReservationSettings.cafe_id == cafe.id).first()
    loyalty_settings = db.query(LoyaltySettings).filter(LoyaltySettings.cafe_id == cafe.id).first()

    return EmployeeVerifyOut(
        employee_id=employee.id,
        full_name=employee.full_name,
        role=employee.role,
        cafe_id=cafe.id,
        cafe_name=cafe.cafe_name,
        loyalty_enabled=bool(loyalty_settings and loyalty_settings.enabled),
        orders_enabled=bool(order_settings and order_settings.enabled),
        reservations_enabled=bool(res_settings and res_settings.enabled),
        loyalty_mode=loyalty_settings.mode if loyalty_settings else "points",
        time_zone=cafe_tz_name(cafe.id, db),
        currency=cafe_currency(cafe.id, db),
    )
