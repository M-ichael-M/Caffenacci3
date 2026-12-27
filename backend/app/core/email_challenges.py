"""Jednorazowe kody emailowe: rejestracja (weryfikacja adresu) i reset hasła."""
from __future__ import annotations

import hashlib
import hmac
import json
import secrets
from datetime import timedelta

from fastapi import HTTPException
from sqlalchemy import delete
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.core.config import settings
from app.core.time import utcnow
from app.models.email_challenge import EmailChallenge
from app.schemas.email_verification import PendingVerificationOut

REGISTER_CAFE = "register_cafe"
REGISTER_CLIENT = "register_client"
RESET_CAFE = "reset_cafe"
RESET_CLIENT = "reset_client"
CHANGE_EMAIL_CLIENT = "change_email_client"
CHANGE_EMAIL_CAFE = "change_email_cafe"
DELETE_CAFE = "delete_cafe"

CODE_TTL_MINUTES = 15
RESEND_COOLDOWN_SECONDS = 60
MAX_ATTEMPTS = 5

INVALID_CODE = "Nieprawidłowy lub wygasły kod. Sprawdź go albo poproś o nowy."
TOO_MANY = "Zbyt wiele błędnych prób. Poproś o nowy kod."


def _norm(email: str) -> str:
    return email.strip().lower()


def _hash(purpose: str, email: str, code: str) -> str:
    return hmac.new(
        settings.SECRET_KEY.encode(), f"email-code:{purpose}:{email}:{code}".encode(), hashlib.sha256,
    ).hexdigest()


def _get(db: Session, purpose: str, email: str) -> EmailChallenge | None:
    return db.query(EmailChallenge).filter(
        EmailChallenge.purpose == purpose, EmailChallenge.email == email).first()


def _cooldown_guard(row: EmailChallenge | None) -> None:
    if row is None:
        return
    wait = RESEND_COOLDOWN_SECONDS - int((utcnow() - row.last_sent_at).total_seconds())
    if wait > 0:
        raise HTTPException(
            429, detail=f"Poczekaj {wait} s przed ponownym wysłaniem kodu.",
            headers={"Retry-After": str(wait)},
        )


def _refresh(row: EmailChallenge, purpose: str, email: str) -> str:
    code = f"{secrets.randbelow(10**6):06d}"
    now = utcnow()
    row.code_hash = _hash(purpose, email, code)
    row.attempts = 0
    row.last_sent_at = now
    row.expires_at = now + timedelta(minutes=CODE_TTL_MINUTES)
    return code


def issue(db: Session, purpose: str, email: str, payload: dict | None = None) -> str:
    """Tworzy (lub podmienia) kod i zwraca go jawnie — do wysłania emailem."""
    email = _norm(email)
    row = _get(db, purpose, email)
    _cooldown_guard(row)
    if row is None:
        row = EmailChallenge(purpose=purpose, email=email)
        db.add(row)
    row.payload = json.dumps(payload, ensure_ascii=False) if payload is not None else None
    code = _refresh(row, purpose, email)
    try:
        db.commit()
    except IntegrityError:        # dwa równoległe żądania
        db.rollback()
        raise HTTPException(429, detail="Kod został już wysłany. Poczekaj chwilę.")
    return code


def resend(db: Session, purpose: str, email: str) -> str:
    """Nowy kod do istniejącej, oczekującej rejestracji (dane z formularza zostają)."""
    email = _norm(email)
    row = _get(db, purpose, email)
    if row is None:
        raise HTTPException(404, detail="Brak oczekującej rejestracji dla tego adresu. Wypełnij formularz ponownie.")
    _cooldown_guard(row)
    code = _refresh(row, purpose, email)
    db.commit()
    return code


def check(db: Session, purpose: str, email: str, code: str) -> EmailChallenge:
    """Sprawdza kod. Zwraca wiersz (wołający usuwa go w tej samej transakcji
    co skutek — utworzenie konta / zmiana hasła)."""
    email = _norm(email)
    row = _get(db, purpose, email)
    if row is None:
        raise HTTPException(400, detail=INVALID_CODE)
    if row.expires_at <= utcnow():
        db.delete(row)
        db.commit()
        raise HTTPException(400, detail=INVALID_CODE)
    if not hmac.compare_digest(row.code_hash, _hash(purpose, email, code)):
        row.attempts += 1
        if row.attempts >= MAX_ATTEMPTS:
            db.delete(row)
            db.commit()
            raise HTTPException(400, detail=TOO_MANY)
        db.commit()
        raise HTTPException(400, detail=INVALID_CODE)
    return row


def load_payload(row: EmailChallenge) -> dict:
    return json.loads(row.payload or "{}")


def pending_response(email: str) -> PendingVerificationOut:
    return PendingVerificationOut(
        email=_norm(email),
        expires_in_seconds=CODE_TTL_MINUTES * 60,
        resend_after_seconds=RESEND_COOLDOWN_SECONDS,
    )


def purge_expired(db: Session) -> int:
    res = db.execute(delete(EmailChallenge).where(EmailChallenge.expires_at < utcnow()))
    db.commit()
    return res.rowcount or 0


def pending_payload(db: Session, purpose: str, email: str) -> dict:
    row = _get(db, purpose, _norm(email))
    return load_payload(row) if row else {}
