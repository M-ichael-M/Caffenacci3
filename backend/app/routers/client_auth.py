from __future__ import annotations

import secrets
import string

from fastapi import APIRouter, BackgroundTasks, Depends, HTTPException, Query, Request, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.orm import Session
from sqlalchemy import func
from sqlalchemy.exc import IntegrityError

from app.core.country_languages import country_from_phone, country_from_request, remember_country
from app.core.database import get_db
from app.core.security import request_token_payload, create_access_token, decode_access_token, hash_password, verify_password, session_start, DUMMY_HASH
from app.core import email_challenges as ec
from app.core.auth_rate import check_limit, clear_login
from app.core.emailer import (
    send_password_reset_email, send_verification_code_email, email_lang_for_phone,
)
from app.models.client import Client
from app.schemas.client import (
    ClientRegisterIn, ClientRegisterOut,
    ClientLoginIn, ClientTokenOut,
    ClientProfileOut, NickAvailabilityOut, EmailAvailabilityOut,
)
from app.schemas.email_verification import (
    EmailIn, MessageOut, PasswordResetConfirmIn, PendingVerificationOut, VerifyEmailIn,
)

router = APIRouter(prefix="/client-auth", tags=["client-auth"])
bearer_scheme = HTTPBearer()


# ── Kod lojalnościowy ─────────────────────────────────────────────────────
# 8 znaków, litery (wielkie) + cyfry. Niezależny od `id` klienta — to on
# jest pokazywany klientowi (w formie kodu QR) i wpisywany przez obsługę
# kawiarni przy kasie w systemie lojalnościowym.

LOYALTY_CODE_ALPHABET = string.ascii_uppercase + string.digits


def _generate_loyalty_code(db: Session) -> str:
    while True:
        code = "".join(secrets.SystemRandom().choices(LOYALTY_CODE_ALPHABET, k=8))
        exists = db.query(Client).filter(Client.loyalty_code == code).first()
        if not exists:
            return code


# ── Auth helper (do wykorzystania w przyszłych publicznych/klienckich endpointach:
#    rezerwacje, opinie, zamówienia — żeby automatycznie dołączać client_id) ──────

def get_current_client(
    request: Request,
    credentials: HTTPAuthorizationCredentials = Depends(bearer_scheme),
    db: Session = Depends(get_db),
) -> Client:
    payload = request_token_payload(request, credentials.credentials)
    if not payload or payload.get("role") != "client":
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Nieprawidłowy lub wygasły token.",
            headers={"WWW-Authenticate": "Bearer"},
        )
    client = db.query(Client).filter(Client.id == payload.get("sub")).first()
    if not client:
        raise HTTPException(status_code=404, detail="Użytkownik nie został znaleziony.")
    return client


@router.post("/refresh", response_model=ClientTokenOut, summary="Odnów token klienta")
def refresh(request: Request, current_client: Client = Depends(get_current_client),
            db: Session = Depends(get_db)):
    remember_country(current_client, request, db)
    token = create_access_token(
        data={"sub": current_client.id, "role": "client",
              "sst": session_start(request.headers.get("authorization"))}
    )
    return ClientTokenOut(
        access_token=token,
        user_id=current_client.id,
        nick=current_client.nick,
        full_name=current_client.full_name,
    )


# ══════════════════════════════════════════════════════════════════════════════
# SPRAWDZENIE DOSTĘPNOŚCI NICKU (na żywo w formularzu rejestracji)
# ══════════════════════════════════════════════════════════════════════════════

@router.get("/nick-available", response_model=NickAvailabilityOut,
            summary="Sprawdź czy nick jest dostępny")
def check_nick(request: Request, nick: str = Query(..., max_length=100), db: Session = Depends(get_db)):
    check_limit(db, request, "nick_check", nick)
    exists = db.query(Client).filter(func.lower(Client.nick) == nick.strip().lower()).first()
    return NickAvailabilityOut(nick=nick, available=exists is None)


@router.get("/email-available", response_model=EmailAvailabilityOut,
            summary="Sprawdź czy adres e-mail jest wolny")
def check_email(request: Request, email: str = Query(..., max_length=254), db: Session = Depends(get_db)):
    check_limit(db, request, "email_check", email)
    exists = db.query(Client.id).filter(func.lower(Client.email) == email.strip().lower()).first()
    return EmailAvailabilityOut(email=email, available=exists is None)


# ══════════════════════════════════════════════════════════════════════════════
# REJESTRACJA
# ══════════════════════════════════════════════════════════════════════════════

RESET_GENERIC = "Jeśli konto z tym adresem istnieje, wysłaliśmy na niego kod do zresetowania hasła."


def _email_taken(email: str, db: Session) -> bool:
    return db.query(Client.id).filter(func.lower(Client.email) == email.lower()).first() is not None


def _nick_taken(nick: str, db: Session) -> bool:
    return db.query(Client.id).filter(func.lower(Client.nick) == nick.lower()).first() is not None


@router.post("/register", response_model=PendingVerificationOut, status_code=status.HTTP_202_ACCEPTED,
             summary="Rejestracja klienta — krok 1: wyślij kod weryfikacyjny")
def register(payload: ClientRegisterIn, background_tasks: BackgroundTasks, request: Request, db: Session = Depends(get_db)):
    check_limit(db, request, "register", payload.email, mail=True)
    if _email_taken(payload.email, db):
        raise HTTPException(status.HTTP_409_CONFLICT, detail="Konto z podanym adresem email już istnieje.")
    if _nick_taken(payload.nick, db):
        raise HTTPException(status.HTTP_409_CONFLICT, detail="Ten nick jest już zajęty. Wybierz inny.")

    data = {
        "full_name": payload.full_name,
        "nick": payload.nick,
        "email": payload.email,
        "phone": payload.phone,
        "password_hash": hash_password(payload.password),
        "accept_terms": payload.accept_terms,
        "accept_privacy": payload.accept_privacy,
    }
    code = ec.issue(db, ec.REGISTER_CLIENT, payload.email, data)
    background_tasks.add_task(
        send_verification_code_email, payload.email, code, "customer", ec.CODE_TTL_MINUTES,
        email_lang_for_phone(payload.phone))
    return ec.pending_response(payload.email)


@router.post("/register/resend", response_model=PendingVerificationOut,
             summary="Wyślij kod weryfikacyjny ponownie")
def register_resend(payload: EmailIn, background_tasks: BackgroundTasks, request: Request, db: Session = Depends(get_db)):
    check_limit(db, request, "resend", payload.email, mail=True)
    lang = email_lang_for_phone(ec.pending_payload(db, ec.REGISTER_CLIENT, payload.email).get("phone"))
    code = ec.resend(db, ec.REGISTER_CLIENT, payload.email)
    background_tasks.add_task(
        send_verification_code_email, payload.email, code, "customer", ec.CODE_TTL_MINUTES, lang)
    return ec.pending_response(payload.email)


@router.post("/register/verify", response_model=ClientRegisterOut, status_code=status.HTTP_201_CREATED,
             summary="Rejestracja klienta — krok 2: potwierdź kod i załóż konto")
def register_verify(payload: VerifyEmailIn, request: Request, db: Session = Depends(get_db)):
    check_limit(db, request, "code_verify", payload.email)
    row = ec.check(db, ec.REGISTER_CLIENT, payload.email, payload.code)
    data = ec.load_payload(row)

    if _email_taken(data["email"], db):
        db.delete(row)
        db.commit()
        raise HTTPException(status.HTTP_409_CONFLICT, detail="Konto z podanym adresem email już istnieje.")
    if _nick_taken(data["nick"], db):
        db.delete(row)
        db.commit()
        raise HTTPException(status.HTTP_409_CONFLICT,
                            detail="Ten nick został w międzyczasie zajęty. Zarejestruj się ponownie z innym nickiem.")

    client = Client(
        full_name=data["full_name"], nick=data["nick"], email=data["email"], phone=data["phone"],
        password_hash=data["password_hash"],
        accepted_terms=data["accept_terms"], accepted_privacy=data["accept_privacy"],
        loyalty_code=_generate_loyalty_code(db),
        country_code=country_from_request(request) or country_from_phone(data["phone"]),
    )
    db.add(client)
    db.delete(row)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status.HTTP_409_CONFLICT,
                            detail="Konto z podanym adresem email lub nickiem już istnieje.")
    db.refresh(client)
    return ClientRegisterOut(id=client.id, nick=client.nick, email=client.email)


# ══════════════════════════════════════════════════════════════════════════════
# LOGOWANIE
# ══════════════════════════════════════════════════════════════════════════════

@router.post(
    "/login",
    response_model=ClientTokenOut,
    summary="Logowanie użytkownika",
)
def login(payload: ClientLoginIn, request: Request, db: Session = Depends(get_db)):
    check_limit(db, request, "client_login", payload.email)
    client = db.query(Client).filter(func.lower(Client.email) == payload.email.lower()).first()

    if not verify_password(payload.password, client.password_hash if client else DUMMY_HASH) or not client:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Nieprawidłowy email lub hasło.",
            headers={"WWW-Authenticate": "Bearer"},
        )

    clear_login(db, request, "client_login", payload.email)
    remember_country(client, request, db)
    token = create_access_token(data={"sub": client.id, "role": "client"})

    return ClientTokenOut(
        access_token=token,
        user_id=client.id,
        nick=client.nick,
        full_name=client.full_name,
    )


# ══════════════════════════════════════════════════════════════════════════════
# PROFIL ZALOGOWANEGO UŻYTKOWNIKA
# ══════════════════════════════════════════════════════════════════════════════

@router.get("/me", response_model=ClientProfileOut, summary="Pobierz profil zalogowanego użytkownika")
def get_profile(current_client: Client = Depends(get_current_client)):
    return current_client


# ══════════════════════════════════════════════════════════════════════════════
# RESET HASŁA
# ══════════════════════════════════════════════════════════════════════════════

@router.post("/password-reset/request", response_model=MessageOut,
             summary="Reset hasła — wyślij kod na email (odpowiedź zawsze taka sama)")
def password_reset_request(payload: EmailIn, background_tasks: BackgroundTasks, request: Request, db: Session = Depends(get_db)):
    check_limit(db, request, "reset", payload.email, mail=True)
    client = db.query(Client).filter(func.lower(Client.email) == payload.email.lower()).first()
    if client:
        try:
            code = ec.issue(db, ec.RESET_CLIENT, payload.email)
        except HTTPException:
            code = None
        if code:
            background_tasks.add_task(
                send_password_reset_email, payload.email, code, ec.CODE_TTL_MINUTES,
                email_lang_for_phone(client.phone))
    return MessageOut(message=RESET_GENERIC)


@router.post("/password-reset/confirm", response_model=MessageOut,
             summary="Reset hasła — podaj kod i nowe hasło")
def password_reset_confirm(payload: PasswordResetConfirmIn, request: Request, db: Session = Depends(get_db)):
    check_limit(db, request, "code_verify", payload.email)
    row = ec.check(db, ec.RESET_CLIENT, payload.email, payload.code)
    client = db.query(Client).filter(func.lower(Client.email) == payload.email).first()
    if not client:
        db.delete(row)
        db.commit()
        raise HTTPException(400, detail=ec.INVALID_CODE)
    client.password_hash = hash_password(payload.new_password)
    db.delete(row)
    db.commit()
    return MessageOut(message="Hasło zostało zmienione. Możesz się zalogować.")
