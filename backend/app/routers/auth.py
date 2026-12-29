import json

from fastapi import APIRouter, BackgroundTasks, Depends, HTTPException, Query, Request, Response, status
from sqlalchemy import func
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.core import email_challenges as ec
from app.core.auth_rate import check_limit, clear_login
from app.core.database import get_db
from app.core.config import settings
from app.core.emailer import (
    send_password_reset_email, send_verification_code_email, email_lang_for_country,
)
from app.core.languages import DEFAULT_PRIMARY_LANGUAGE
from app.core.regions import currency_for_country, valid_time_zone
from app.core.security import create_access_token, hash_password, verify_password, request_token_payload, decode_access_token, revoke_session, DUMMY_HASH
from app.core.slugs import generate_unique_slug
from app.models.cafe import Cafe
from app.models.translation import CafeLanguageSettings
from app.core.auth import clear_preview_cookie, get_current_cafe, set_preview_cookie
from app.schemas.cafe import LoginIn, RegisterIn, RegisterOut, TokenOut, EmailAvailabilityOut
from app.schemas.email_verification import (
    EmailIn, MessageOut, PasswordResetConfirmIn, PendingVerificationOut, VerifyEmailIn,
)

router = APIRouter(prefix="/auth", tags=["auth"])

RESET_GENERIC = "Jeśli konto z tym adresem istnieje, wysłaliśmy na niego kod do zresetowania hasła."


def _email_taken(email: str, db: Session) -> bool:
    return db.query(Cafe.id).filter(func.lower(Cafe.email) == email.lower()).first() is not None


@router.get("/email-available", response_model=EmailAvailabilityOut,
            summary="Sprawdź czy adres e-mail jest wolny")
def check_email(request: Request, email: str = Query(..., max_length=254), db: Session = Depends(get_db)):
    check_limit(db, request, "email_check", email)
    exists = db.query(Cafe.id).filter(func.lower(Cafe.email) == email.strip().lower()).first()
    return EmailAvailabilityOut(email=email, available=exists is None)


@router.post("/refresh", response_model=TokenOut, summary="Odnów token właściciela")
def refresh(request: Request, response: Response, current_cafe: Cafe = Depends(get_current_cafe),
            db: Session = Depends(get_db)):
    claims = request_token_payload(request, request.headers["authorization"].partition(" ")[2], db)
    token = create_access_token(data={"sub": current_cafe.id, "sst": claims["sst"], "sid": claims["sid"]}, db=db)
    set_preview_cookie(response, current_cafe.id, token, db)
    return TokenOut(
        access_token=token, cafe_id=current_cafe.id,
        cafe_name=current_cafe.cafe_name, owner_name=current_cafe.owner_name,
    )


@router.post("/logout", summary="Wyloguj właściciela (czyści ciasteczko podglądu)")
def logout(request: Request, response: Response, db: Session = Depends(get_db)):
    bearer = request.headers.get("authorization", "")
    tokens = [bearer[7:] if bearer.lower().startswith("bearer ") else "",
              request.cookies.get(settings.PREVIEW_COOKIE_NAME, "")]
    for token in tokens:
        claims = decode_access_token(token, db) if token else None
        if claims and claims.get("role") in (None, "preview"):
            revoke_session(claims, db)
    clear_preview_cookie(response)
    return {"ok": True}


# ══════════════════════════════════════════════════════════════════════════════
# REJESTRACJA — krok 1: formularz + kod na email (konto jeszcze NIE powstaje)
# ══════════════════════════════════════════════════════════════════════════════

@router.post("/register", response_model=PendingVerificationOut, status_code=status.HTTP_202_ACCEPTED,
             summary="Rejestracja kawiarni — krok 1: wyślij kod weryfikacyjny")
def register(payload: RegisterIn, background_tasks: BackgroundTasks, request: Request, db: Session = Depends(get_db)):
    check_limit(db, request, "register", payload.email, mail=True)
    if _email_taken(payload.email, db):
        raise HTTPException(status.HTTP_409_CONFLICT, detail="Konto z podanym adresem email już istnieje.")

    data = {
        "owner_name": payload.owner_name,
        "cafe_name": payload.cafe_name,
        "email": payload.email,
        "phone": payload.phone,
        "password_hash": hash_password(payload.password),
        "country": payload.address.country,
        "city": payload.address.city,
        "street": payload.address.street,
        "building_number": payload.address.building_number,
        "postal_code": payload.address.postal_code,
        "time_zone": payload.time_zone,
    }
    code = ec.issue(db, ec.REGISTER_CAFE, payload.email, data)
    background_tasks.add_task(
        send_verification_code_email, payload.email, code, "company", ec.CODE_TTL_MINUTES,
        email_lang_for_country(payload.address.country),
    )
    return ec.pending_response(payload.email)


@router.post("/register/resend", response_model=PendingVerificationOut,
             summary="Wyślij kod weryfikacyjny ponownie")
def register_resend(payload: EmailIn, background_tasks: BackgroundTasks, request: Request, db: Session = Depends(get_db)):
    check_limit(db, request, "resend", payload.email, mail=True)
    lang = email_lang_for_country(ec.pending_payload(db, ec.REGISTER_CAFE, payload.email).get("country"))
    code = ec.resend(db, ec.REGISTER_CAFE, payload.email)
    background_tasks.add_task(
        send_verification_code_email, payload.email, code, "company", ec.CODE_TTL_MINUTES, lang)
    return ec.pending_response(payload.email)


# ══════════════════════════════════════════════════════════════════════════════
# REJESTRACJA — krok 2: kod → dopiero teraz powstaje konto
# ══════════════════════════════════════════════════════════════════════════════

@router.post("/register/verify", response_model=RegisterOut, status_code=status.HTTP_201_CREATED,
             summary="Rejestracja kawiarni — krok 2: potwierdź kod i załóż konto")
def register_verify(payload: VerifyEmailIn, request: Request, db: Session = Depends(get_db)):
    check_limit(db, request, "code_verify", payload.email)
    row = ec.check(db, ec.REGISTER_CAFE, payload.email, payload.code)
    data = ec.load_payload(row)

    if _email_taken(data["email"], db):
        db.delete(row)
        db.commit()
        raise HTTPException(status.HTTP_409_CONFLICT, detail="Konto z podanym adresem email już istnieje.")

    cafe = Cafe(
        owner_name=data["owner_name"], cafe_name=data["cafe_name"], email=data["email"],
        phone=data["phone"], password_hash=data["password_hash"],
        country=data["country"], city=data["city"], street=data["street"],
        building_number=data["building_number"], postal_code=data.get("postal_code"),
    )
    cafe.slug = generate_unique_slug(data["cafe_name"], data["city"], db)

    from app.routers.employee_auth import _generate_code
    cafe.staff_code = _generate_code(db, check_employee=False, check_cafe=True)

    db.add(cafe)
    db.flush()          # id kawiarni potrzebne do wiersza ustawień
    db.add(CafeLanguageSettings(
        cafe_id=cafe.id,
        primary_language=DEFAULT_PRIMARY_LANGUAGE,
        currency=currency_for_country(data["country"]),
        time_zone=valid_time_zone(data.get("time_zone")),
        region_confirmed=False,
    ))
    db.delete(row)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status.HTTP_409_CONFLICT, detail="Konto z podanym adresem email już istnieje.")
    db.refresh(cafe)
    return RegisterOut(id=cafe.id, cafe_name=cafe.cafe_name, email=cafe.email)


# ══════════════════════════════════════════════════════════════════════════════
# LOGOWANIE
# ══════════════════════════════════════════════════════════════════════════════

@router.post("/login", response_model=TokenOut, summary="Logowanie właściciela kawiarni")
def login(payload: LoginIn, response: Response, request: Request, db: Session = Depends(get_db)):
    check_limit(db, request, "owner_login", payload.email)
    cafe = db.query(Cafe).filter(func.lower(Cafe.email) == payload.email.lower()).first()
    if not verify_password(payload.password, cafe.password_hash if cafe else DUMMY_HASH) or not cafe:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Nieprawidłowy email lub hasło.",
            headers={"WWW-Authenticate": "Bearer"},
        )
    clear_login(db, request, "owner_login", payload.email)
    token = create_access_token(data={"sub": cafe.id}, db=db)
    set_preview_cookie(response, cafe.id, token, db)
    return TokenOut(
        access_token=token, cafe_id=cafe.id, cafe_name=cafe.cafe_name, owner_name=cafe.owner_name,
    )


# ══════════════════════════════════════════════════════════════════════════════
# RESET HASŁA
# ══════════════════════════════════════════════════════════════════════════════

@router.post("/password-reset/request", response_model=MessageOut,
             summary="Reset hasła — wyślij kod na email (odpowiedź zawsze taka sama)")
def password_reset_request(payload: EmailIn, background_tasks: BackgroundTasks, request: Request, db: Session = Depends(get_db)):
    check_limit(db, request, "reset", payload.email, mail=True)
    cafe = db.query(Cafe).filter(func.lower(Cafe.email) == payload.email.lower()).first()
    if cafe:
        try:
            code = ec.issue(db, ec.RESET_CAFE, payload.email)
        except HTTPException:       # cooldown — nie zdradzamy niczego, kod już wysłano
            code = None
        if code:
            background_tasks.add_task(
                send_password_reset_email, payload.email, code, ec.CODE_TTL_MINUTES,
                email_lang_for_country(cafe.country))
    return MessageOut(message=RESET_GENERIC)


@router.post("/password-reset/confirm", response_model=MessageOut,
             summary="Reset hasła — podaj kod i nowe hasło")
def password_reset_confirm(payload: PasswordResetConfirmIn, request: Request, db: Session = Depends(get_db)):
    check_limit(db, request, "code_verify", payload.email)
    row = ec.check(db, ec.RESET_CAFE, payload.email, payload.code)
    cafe = db.query(Cafe).filter(func.lower(Cafe.email) == payload.email).first()
    if not cafe:
        db.delete(row)
        db.commit()
        raise HTTPException(400, detail=ec.INVALID_CODE)
    cafe.password_hash = hash_password(payload.new_password)
    db.delete(row)
    db.commit()
    return MessageOut(message="Hasło zostało zmienione. Możesz się zalogować.")
