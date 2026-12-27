"""Public contact form for the company landing page."""
import hashlib
import hmac
import logging
import random
import smtplib
import ssl
import time
import threading
from collections import deque
from email.message import EmailMessage

from fastapi import APIRouter, HTTPException, Request, Response
from pydantic import BaseModel, EmailStr, Field, field_validator
from sqlalchemy import case, delete, or_
from sqlalchemy.dialects.postgresql import insert as pg_insert
from sqlalchemy.dialects.sqlite import insert as sqlite_insert

from app.core.config import settings
from app.core.auth_rate import client_ip
from app.core.database import SessionLocal, engine
from app.models.contact_rate import ContactRateLimit

router = APIRouter(prefix="/public", tags=["contact"])
log = logging.getLogger(__name__)
RECIPIENT = "michalmaleczek@gmail.com"
WINDOW = 3600
_global_lock = threading.Lock()
_global_attempts: deque[float] = deque()


def allow_global() -> bool:
    now = time.monotonic()
    with _global_lock:
        while _global_attempts and _global_attempts[0] <= now - 600:
            _global_attempts.popleft()
        if len(_global_attempts) >= 100:
            return False
        _global_attempts.append(now)
        return True


class ContactIn(BaseModel):
    subject: str = Field(min_length=1, max_length=150)
    email: EmailStr
    phone: str | None = Field(default=None, max_length=30)
    message: str = Field(min_length=1, max_length=5000)
    website: str = Field(default="", max_length=200)

    @field_validator("subject", "message", "phone", mode="before")
    @classmethod
    def trim(cls, value):
        return value.strip() if isinstance(value, str) else value

    @field_validator("subject")
    @classmethod
    def single_line(cls, value: str) -> str:
        if "\r" in value or "\n" in value:
            raise ValueError("Invalid subject")
        return value


def allow_contact(ip: str) -> bool:
    # A keyed hash avoids storing the raw IP. The upsert reserves a slot atomically.
    key = hmac.new(settings.SECRET_KEY.encode(), f"contact:{ip}".encode(), hashlib.sha256).hexdigest()
    now = int(time.time())
    cutoff = now - WINDOW
    table = ContactRateLimit.__table__
    insert = sqlite_insert if engine.dialect.name == "sqlite" else pg_insert
    stmt = insert(table).values(key=key, oldest=now, newest=None)
    expired = table.c.oldest <= cutoff
    recent_newest = (table.c.newest.is_not(None)) & (table.c.newest > cutoff)
    stmt = stmt.on_conflict_do_update(
        index_elements=[table.c.key],
        set_={
            "oldest": case((expired, case((recent_newest, table.c.newest), else_=now)), else_=table.c.oldest),
            "newest": case((expired & ~recent_newest, None), else_=now),
        },
        where=or_(table.c.newest.is_(None), expired),
    ).returning(table.c.key)
    with SessionLocal.begin() as db:
        allowed = db.execute(stmt).first() is not None
        # Periodically remove inactive entries, including single-use entries.
        if random.randrange(100) == 0:
            db.execute(delete(table).where(table.c.oldest <= cutoff,
                or_(table.c.newest.is_(None), table.c.newest <= cutoff)))
    return allowed


def send_contact(payload: ContactIn) -> None:
    if settings.EMAIL_BACKEND != "smtp":
        raise RuntimeError("SMTP is not configured")
    msg = EmailMessage()
    msg["From"] = f"{settings.EMAIL_FROM_NAME} <{settings.EMAIL_FROM_ADDRESS}>"
    msg["To"] = RECIPIENT
    msg["Reply-To"] = str(payload.email)
    msg["Subject"] = f"[Caffenacci kontakt] {payload.subject}"
    msg.set_content(f"Email: {payload.email}\nTelefon: {payload.phone or '—'}\n\n{payload.message}")
    with smtplib.SMTP(settings.SMTP_HOST, settings.SMTP_PORT, timeout=20) as server:
        if settings.SMTP_STARTTLS:
            server.starttls(context=ssl.create_default_context())
        if settings.SMTP_USER:
            server.login(settings.SMTP_USER, settings.SMTP_PASSWORD or "")
        server.send_message(msg)


@router.post("/contact", status_code=204)
def contact(payload: ContactIn, request: Request) -> Response:
    if payload.website:
        return Response(status_code=204)
    ip = client_ip(request)
    if not allow_global() or not allow_contact(ip):
        raise HTTPException(429, "Too many requests", headers={"Retry-After": str(WINDOW)})
    try:
        send_contact(payload)
    except Exception:
        log.exception("Contact email delivery failed")
        raise HTTPException(503, "Email delivery unavailable") from None
    return Response(status_code=204)
