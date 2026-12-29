import hashlib
import hmac
import secrets
import time

import jwt
from jwt.exceptions import PyJWTError

import bcrypt

from app.core.config import settings

# Maksymalna długość sesji liczona od logowania (odświeżanie jej nie wydłuża).
SESSION_MAX_SECONDS = {
    None: 12 * 3600, "preview": 12 * 3600, "client": 30 * 24 * 3600,
    "employee": 8 * 3600,
}
ACCESS_MAX_MINUTES = 15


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


def _credential_version(sub: str, role: str | None, db=None) -> str | None:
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
    if db is None:
        with SessionLocal() as session:
            return _credential_version(sub, role, session)
    value = db.query(column).filter(model.id == sub).scalar()
    if value is None:
        return None
    return hmac.new(settings.SECRET_KEY.encode(), f"cv:{value}".encode(), hashlib.sha256).hexdigest()[:16]


def create_access_token(data: dict, expires_minutes: int | None = None, *, db=None) -> str:
    to_encode = data.copy()
    role = to_encode.get("role")
    to_encode["cv"] = _credential_version(to_encode["sub"], role, db)
    now = int(time.time())
    to_encode.setdefault("sst", now)
    to_encode.setdefault("sid", secrets.token_hex(32))
    minutes = min(expires_minutes or settings.ACCESS_TOKEN_EXPIRE_MINUTES, ACCESS_MAX_MINUTES)
    end = to_encode["sst"] + SESSION_MAX_SECONDS.get(role, 12 * 3600)
    to_encode["exp"] = min(now + minutes * 60, end)
    return jwt.encode(to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM)


def decode_access_token(token: str, db=None) -> dict | None:
    try:
        p = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM],
                       options={"require": ["exp", "sub", "sst", "cv", "sid"]})
    except PyJWTError:
        return None
    role = p.get("role")
    limit = SESSION_MAX_SECONDS.get(role, 12 * 3600)
    if (not isinstance(p["sst"], int) or p["sst"] > time.time()
            or time.time() >= p["sst"] + limit
            or not isinstance(p["sid"], str) or len(p["sid"]) != 64):
        return None
    if db is None:
        from app.core.database import SessionLocal
        with SessionLocal() as session:
            return _validate_session(p, session)
    return _validate_session(p, db)


def _validate_session(p, db):
    from app.models.revoked_session import RevokedSession
    if db.get(RevokedSession, p["sid"]) is not None:
        return None
    current = _credential_version(p["sub"], p.get("role"), db)
    if current is None or not hmac.compare_digest(str(p["cv"]), current):
        return None
    return p


def revoke_session(payload: dict, db) -> None:
    """Revoke all tokens derived from the same login, including preview cookies."""
    from sqlalchemy import delete
    from app.models.revoked_session import RevokedSession
    from sqlalchemy.dialects.sqlite import insert as sqlite_insert
    from sqlalchemy.dialects.postgresql import insert as pg_insert

    now = int(time.time())
    table = RevokedSession.__table__
    insert = sqlite_insert if db.get_bind().dialect.name == "sqlite" else pg_insert
    stmt = insert(table).values(session_id=payload["sid"], expires_at=payload["sst"] + 30 * 86400)
    db.execute(stmt.on_conflict_do_nothing(index_elements=[table.c.session_id]))
    db.execute(delete(table).where(table.c.expires_at <= now))
    db.commit()


def session_start(authorization: str | None) -> int:
    """sst z już zweryfikowanego nagłówka Bearer (do /refresh)."""
    p = decode_access_token((authorization or "").partition(" ")[2])
    return p["sst"] if p else 0


def request_token_payload(request, token: str, db=None) -> dict | None:
    """Reuse verification only within this HTTP request."""
    cache = request.scope.setdefault("state", {}).setdefault("_verified_tokens", {})
    if token not in cache:
        cache[token] = decode_access_token(token, db)
    return cache[token]
