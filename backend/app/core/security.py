import hashlib
import hmac
import time
from datetime import datetime, timedelta, timezone

import jwt
from jwt.exceptions import PyJWTError

import bcrypt

from app.core.config import settings

# Maksymalna długość sesji liczona od logowania (odświeżanie jej nie wydłuża).
SESSION_MAX_SECONDS = {None: 24 * 3600, "preview": 24 * 3600, "client": 30 * 24 * 3600}


def hash_password(password: str) -> str:
    return bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()


DUMMY_HASH = "$2b$12$bbkY9pWBjI/FXI4eOcYUIuB3tqK//RhxM1uc0WJnOmDtruYU1dVWS"


def verify_password(plain_password: str, hashed_password: str) -> bool:
    encoded = plain_password.encode()
    if len(encoded) > 72:
        return False
    try:
        return bcrypt.checkpw(encoded, hashed_password.encode())
    except ValueError:
        return False


def _credential_version(sub: str, role: str | None) -> str | None:
    """Odcisk aktualnego stanu konta. Zmiana hasła (lub nowe logowanie pracownika) go zmienia."""
    from app.core.database import SessionLocal
    from app.models.cafe import Cafe
    from app.models.cafe_profile import ProfileEmployee
    from app.models.client import Client

    if role == "client":
        model, column = Client, Client.password_hash
    elif role == "employee":
        model, column = ProfileEmployee, ProfileEmployee.access_granted_at
    else:
        model, column = Cafe, Cafe.password_hash
    with SessionLocal() as db:
        value = db.query(column).filter(model.id == sub).scalar()
    if value is None:
        return None
    return hmac.new(settings.SECRET_KEY.encode(), f"cv:{value}".encode(), hashlib.sha256).hexdigest()[:16]


def create_access_token(data: dict, expires_minutes: int | None = None) -> str:
    to_encode = data.copy()
    role = to_encode.get("role")
    to_encode["cv"] = _credential_version(to_encode["sub"], role)
    to_encode.setdefault("sst", int(time.time()))
    to_encode["exp"] = datetime.now(timezone.utc) + timedelta(
        minutes=expires_minutes or settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    return jwt.encode(to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM)


def decode_access_token(token: str) -> dict | None:
    try:
        p = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM],
                       options={"require": ["exp", "sub", "sst", "cv"]})
    except PyJWTError:
        return None
    role = p.get("role")
    limit = SESSION_MAX_SECONDS.get(role)
    if limit and time.time() - p["sst"] > limit:
        return None
    current = _credential_version(p["sub"], role)
    if current is None or not hmac.compare_digest(str(p["cv"]), current):
        return None
    return p


def session_start(authorization: str | None) -> int:
    """sst z już zweryfikowanego nagłówka Bearer (do /refresh)."""
    p = decode_access_token((authorization or "").partition(" ")[2])
    return p["sst"] if p else 0


def request_token_payload(request, token: str) -> dict | None:
    """Reuse verification only within this HTTP request."""
    cache = request.scope.setdefault("state", {}).setdefault("_verified_tokens", {})
    if token not in cache:
        cache[token] = decode_access_token(token)
    return cache[token]
