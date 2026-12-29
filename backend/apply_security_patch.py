"""Uruchom z katalogu backend/:  python apply_security_patch.py
Najpierw sprawdza WSZYSTKIE miejsca; gdy któregoś brakuje, niczego nie zapisuje.
Zmienione pliki dostają kopię *.bak-sec. Ponowne uruchomienie jest bezpieczne."""
from pathlib import Path

ROOT = Path(__file__).parent
files, errors = {}, []

def load(f):
    if f not in files:
        files[f] = (ROOT / f).read_text(encoding="utf-8")
    return files[f]

def patch(f, old, new, count=1):
    s = load(f)
    if new in s: return
    if s.count(old) < 1: errors.append(f"{f}: brak {old!r}"); return
    files[f] = s.replace(old, new, count)

# ── 1. Tokeny: unieważnianie po zmianie hasła / ponownym zaproszeniu, limit sesji ──
SECURITY = '''import hashlib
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


DUMMY_HASH = hash_password("dummy-password-for-timing")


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
'''
load("app/core/security.py")
files["app/core/security.py"] = SECURITY

CFG = "app/core/config.py"
patch(CFG, "EMPLOYEE_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 3650", "EMPLOYEE_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 30")
patch(CFG, "    CORS_ORIGINS: str = \"\"\n", "    CORS_ORIGINS: str = \"\"\n    ALLOW_SIMULATED_PAYMENTS: bool = False\n    CONTACT_RECIPIENT: str = \"\"\n")
patch(CFG, "            urls = [\n", """            if self.EMAIL_BACKEND != "smtp":
                problems.append("EMAIL_BACKEND=console zapisuje kody e-mail w logach - ustaw smtp.")
            if "*" in self.CORS_ORIGINS:
                problems.append("CORS_ORIGINS nie moze zawierac '*'.")

            urls = [
""")

# refresh nie przedłuża sesji w nieskończoność
A = "app/routers/auth.py"
patch(A, "def refresh(response: Response, current_cafe", "def refresh(request: Request, response: Response, current_cafe")
patch(A, 'token = create_access_token(data={"sub": current_cafe.id, "email": current_cafe.email})',
      'token = create_access_token(data={"sub": current_cafe.id,\n                                     "sst": session_start(request.headers.get("authorization"))})')
patch(A, 'data={"sub": cafe.id, "email": cafe.email}', 'data={"sub": cafe.id}')
patch(A, "create_access_token, hash_password, verify_password", "create_access_token, hash_password, verify_password, session_start, DUMMY_HASH")
C = "app/routers/client_auth.py"
patch(C, 'data={"sub": current_client.id, "email": current_client.email, "role": "client"}',
      'data={"sub": current_client.id, "role": "client",\n              "sst": session_start(request.headers.get("authorization"))}')
patch(C, 'data={"sub": client.id, "email": client.email, "role": "client"}', 'data={"sub": client.id, "role": "client"}')
patch(C, "hash_password, verify_password\n", "hash_password, verify_password, session_start, DUMMY_HASH\n")

# ── 2. Brute force: 10 prób / 15 min na e-mail+IP, reset po udanym logowaniu ──
R = "app/core/auth_rate.py"
patch(R, "    limits = [(_key(action + \":ip\", ip), ip_policy),\n              (_key(action + \":account\", account), account_policy)]\n",
"""    limits = [(_key(action + ":ip", ip), ip_policy)]
    if action in ("owner_login", "client_login"):
        # Cudze próby z innego IP nie blokują właściciela konta; drugi limit łapie ataki rozproszone.
        limits += [(_key(action + ":account", f"{account}|{ip}"), account_policy),
                   (_key(action + ":global", account), (50, 900))]
    else:
        limits.append((_key(action + ":account", account), account_policy))
""")
if "def clear_login" not in load(R):
    files[R] += '''

def clear_login(db: Session, request: Request, action: str, account: str) -> None:
    key = _key(action + ":account", f"{account}|{client_ip(request)}")
    db.execute(delete(AuthRateLimit).where(AuthRateLimit.key == key))
    db.commit()
'''
for f, var, action in ((A, "cafe", "owner_login"), (C, "client", "client_login")):
    patch(f, "from app.core.auth_rate import check_limit", "from app.core.auth_rate import check_limit, clear_login")
    patch(f, f"if not {var} or not verify_password(payload.password, {var}.password_hash):",
          f"if not verify_password(payload.password, {var}.password_hash if {var} else DUMMY_HASH) or not {var}:")
patch(A, "    token = create_access_token(data={\"sub\": cafe.id})", "    clear_login(db, request, \"owner_login\", payload.email)\n    token = create_access_token(data={\"sub\": cafe.id})")
patch(C, "    remember_country(client, request, db)\n    token", "    clear_login(db, request, \"client_login\", payload.email)\n    remember_country(client, request, db)\n    token")
E = "app/routers/employee_auth.py"
patch(E, "Nieprawidłowy kod kawiarni.", "Nieprawidłowy kod kawiarni lub pracownika.")
patch(E, "Nieprawidłowy kod pracownika.", "Nieprawidłowy kod kawiarni lub pracownika.")

# ── 3. Wycieki danych: nieopublikowane kawiarnie, IP, port bazy, prywatny e-mail ──
GUARD = """    if not is_site_live(cafe_id, db) and not is_valid_preview_token(
            request.cookies.get({s}.PREVIEW_COOKIE_NAME), cafe_id):
        raise HTTPException(404, detail="Kawiarnia nie istnieje.")
"""
P = "app/routers/cafe_profile.py"
patch(P, "def get_public_profile(cafe_id: str, db", "def get_public_profile(cafe_id: str, request: Request, db")
patch(P, "    cafe = db.query(Cafe).filter(Cafe.id == cafe_id).first()\n", GUARD.format(s="app_settings") + "    cafe = db.query(Cafe).filter(Cafe.id == cafe_id).first()\n")
patch(P, "from app.core.auth import get_current_cafe\n", "from app.core.auth import get_current_cafe, is_valid_preview_token\nfrom app.core.access import is_site_live\n")
M = "app/routers/menu.py"
patch(M, "from fastapi import APIRouter, Depends, HTTPException, status\n", "from fastapi import APIRouter, Depends, HTTPException, Request, status\n")
patch(M, "from app.core.auth import get_current_cafe\n", "from app.core.auth import get_current_cafe, is_valid_preview_token\nfrom app.core.access import is_site_live\n")
patch(M, "def get_public_menu(cafe_id: str, db: Session = Depends(get_db)):\n",
      "def get_public_menu(cafe_id: str, request: Request, db: Session = Depends(get_db)):\n" + GUARD.format(s="settings"))

AN = "app/routers/analytics.py"
patch(AN, "from app.core import analytics as svc\n", "from app.core import analytics as svc\nfrom app.core.auth_rate import client_ip\n")
patch(AN, "payload, _client_ip(request),", "payload, client_ip(request),")
patch("app/routers/contact.py", 'RECIPIENT = "michalmaleczek@gmail.com"', "RECIPIENT = settings.CONTACT_RECIPIENT")
patch("docker-compose.dev.yml", '"5432:5432"', '"127.0.0.1:5432:5432"')

# ── 4. Nadużycia: darmowa „płatność”, zgadywanie promo, gigantyczne listy ──
B = "app/routers/billing.py"
patch(B, "    existing = _get_effective_subscription(current_cafe.id, db, sync=True)\n    now = utcnow()\n    if existing and now < existing.period_end and not _is_promo(existing):",
"""    if app_settings.is_production and not app_settings.ALLOW_SIMULATED_PAYMENTS:
        raise HTTPException(503, detail="Płatności nie są jeszcze dostępne.")
    existing = _get_effective_subscription(current_cafe.id, db, sync=True)
    now = utcnow()
    if existing and now < existing.period_end and not _is_promo(existing):""")
patch(B, "from app.core.database import get_db\n", "from app.core.database import get_db\nfrom app.core.config import settings as app_settings\nfrom app.core.auth_rate import check_limit\n")
patch(B, "    payload:      PromoRedeemIn,\n", "    payload:      PromoRedeemIn,\n    request:      Request,\n")
patch(B, "    code = payload.code.strip().upper()\n", "    check_limit(db, request, \"account_password\", f\"promo:{current_cafe.id}\")\n    code = payload.code.strip().upper()\n")
patch(B, "APIRouter, Depends, HTTPException, status", "APIRouter, Depends, HTTPException, Request, status")

for f, old, n in (
    ("app/schemas/menu.py", "items: List[MenuItemIn] = []", 200),
    ("app/schemas/menu.py", "sections: List[MenuSectionIn]\n", 50),
    ("app/schemas/cafe_profile.py", "social_links: List[SocialLinkIn] = []", 20),
    ("app/schemas/cafe_profile.py", "employees:    List[EmployeeIn]   = []", 100),
    ("app/schemas/cafe_profile.py", "badges: List[BadgeIn] = []", 30),
    ("app/schemas/reservation.py", "tables:                List[CafeTableIn]  = []", 100),
    ("app/schemas/reservation.py", "hours:                 List[DayHoursIn]   = []", 7),
    ("app/schemas/loyalty.py", "rewards:            List[LoyaltyRewardIn] = []", 50),
):
    base = old.rstrip("\n")
    new = base.replace(" = []", f" = Field([], max_length={n})") if " = []" in base else base + f" = Field(..., max_length={n})"
    patch(f, old, new + ("\n" if old.endswith("\n") else ""))

# ── 5. Middleware ochronne ──
patch("main.py", "app.add_middleware(\n    CORSMiddleware,", "from app.core.hardening import HardeningMiddleware\napp.add_middleware(HardeningMiddleware)\n\napp.add_middleware(\n    CORSMiddleware,")

HARDENING = r'''"""Limit rozmiaru żądań, limit zapytań na IP (pamięć procesu) i nagłówki bezpieczeństwa."""
import time

from starlette.datastructures import MutableHeaders
from starlette.requests import Request
from starlette.responses import JSONResponse

from app.core.auth_rate import client_ip
from app.core.config import settings

MB = 1024 * 1024
UPLOAD_PATHS = ("/profile/logo", "/profile/gallery", "/news", "/i18n/upload")
READ_PER_MIN, WRITE_PER_MIN = 600, 90
_hits: dict[tuple[str, bool], int] = {}
_window = 0


def _limited(ip: str, write: bool) -> bool:
    global _window
    window = int(time.time() // 60)
    if window != _window:
        _hits.clear()
        _window = window
    key = (ip, write)
    _hits[key] = _hits.get(key, 0) + 1
    return _hits[key] > (WRITE_PER_MIN if write else READ_PER_MIN)


class _TooLarge(Exception):
    pass


class HardeningMiddleware:
    def __init__(self, app):
        self.app = app

    async def __call__(self, scope, receive, send):
        if scope["type"] != "http":
            return await self.app(scope, receive, send)
        request = Request(scope)
        path, method = scope["path"], scope["method"]
        write = method not in ("GET", "HEAD", "OPTIONS")
        if method != "OPTIONS" and _limited(client_ip(request), write):
            return await JSONResponse({"detail": "Zbyt wiele żądań."}, 429,
                                      {"Retry-After": "60"})(scope, receive, send)

        limit = 12 * MB if path.rstrip("/") in UPLOAD_PATHS else 1 * MB
        length = request.headers.get("content-length", "")
        too_large = JSONResponse({"detail": "Żądanie jest zbyt duże."}, 413)
        if length.isdigit() and int(length) > limit:
            return await too_large(scope, receive, send)

        # Treść czytamy tutaj, żeby limit działał też bez Content-Length (chunked).
        chunks, size, more = [], 0, write
        while more:
            message = await receive()
            if message["type"] != "http.request":
                return
            size += len(message.get("body", b""))
            if size > limit:
                return await too_large(scope, receive, send)
            chunks.append(message.get("body", b""))
            more = message.get("more_body", False)
        sent = False

        async def replay():
            nonlocal sent
            if write and not sent:
                sent = True
                return {"type": "http.request", "body": b"".join(chunks), "more_body": False}
            return await receive()

        async def secure_send(message):
            if message["type"] == "http.response.start":
                h = MutableHeaders(scope=message)
                h["X-Content-Type-Options"] = "nosniff"
                h["Referrer-Policy"] = "strict-origin-when-cross-origin"
                if settings.is_production:
                    h["Strict-Transport-Security"] = "max-age=31536000; includeSubDomains"
                kind = h.get("content-type", "")
                if "application/json" in kind:
                    h["Content-Security-Policy"] = "default-src 'none'; frame-ancestors 'none'"
                elif "text/html" in kind and not path.startswith(("/docs", "/redoc")):
                    # panel firmy osadza podgląd w iframe, stąd COMPANY_APP_URL
                    h["Content-Security-Policy"] = (
                        f"frame-ancestors 'self' {settings.COMPANY_APP_URL.rstrip('/')}; "
                        "object-src 'none'; base-uri 'self'")
            await send(message)

        await self.app(scope, replay, secure_send)
'''

if errors:
    raise SystemExit("NIC NIE ZAPISANO:\n" + "\n".join(errors))
for f, s in files.items():
    p = ROOT / f
    old = p.read_text(encoding="utf-8")
    if old != s:
        bak = p.with_name(p.name + ".bak-sec")
        if not bak.exists(): bak.write_text(old, encoding="utf-8")
        p.write_text(s, encoding="utf-8"); print("OK", f)
(ROOT / "app/core/hardening.py").write_text(HARDENING, encoding="utf-8")
print("OK app/core/hardening.py")
