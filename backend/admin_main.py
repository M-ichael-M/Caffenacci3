"""Lokalne API admina. NIGDY nie wdrażać; uruchamiać tylko na 127.0.0.1."""
import hashlib, json, logging, secrets, threading, time
from typing import Literal
from fastapi import FastAPI, Depends, Header, HTTPException, Query, Request
from pydantic import BaseModel, Field
from pydantic_settings import BaseSettings, SettingsConfigDict
from sqlalchemy import or_
from sqlalchemy.orm import Session
from starlette.datastructures import MutableHeaders
from starlette.middleware.trustedhost import TrustedHostMiddleware
from starlette.responses import JSONResponse
from app.core.database import get_db
from app.core.emailer import _send_safely
from app.core.hardening import HardeningMiddleware
from app.core.review_stats import refresh_review_stats
from app.core.page_cache import invalidate_cafe
from app.core.time import utcnow
from app.models import Cafe, Client, Review, CafeSite, PromoCode
from app.models.moderation import Block, Report, AdminLog
from app.routers import cafe_account as ca, client_account as cl

log = logging.getLogger("caffenacci.admin")

class S(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")
    ADMIN_TOKEN: str = ""
TOKEN = S().ADMIN_TOKEN
if len(TOKEN) < 32 or len(set(TOKEN)) < 10:
    raise SystemExit('Ustaw losowy ADMIN_TOKEN w backend/.env: python -c "import secrets; print(secrets.token_urlsafe(48))"')

# ── Sesje i ochrona przed zgadywaniem tokenu (pamięć procesu; restart = wylogowanie) ──

IDLE_SECONDS = 15 * 60          # bezczynność
MAX_SECONDS = 8 * 3600          # twardy limit od zalogowania
MAX_FAILURES = 10
COOLDOWN_SECONDS = 5 * 60
_sessions: dict[str, tuple[float, float]] = {}   # sha256(sesja) -> (start, ostatnie użycie)
_failures, _locked_until = 0, 0.0
_lock = threading.Lock()

def _digest(value: str) -> str:
    return hashlib.sha256(value.encode()).hexdigest()

def _expired(started: float, seen: float, now: float) -> bool:
    return now - seen > IDLE_SECONDS or now - started > MAX_SECONDS

def auth(request: Request, x_admin_session: str = Header("")):
    """Globalna: każda nowa trasa jest domyślnie chroniona. Wyjątek: logowanie."""
    if request.url.path == "/login":
        return
    key, now = _digest(x_admin_session), time.monotonic()
    with _lock:
        item = _sessions.get(key)
        if not item or _expired(*item, now):
            _sessions.pop(key, None)
            raise HTTPException(401, "Sesja wygasła. Zaloguj się ponownie.")
        _sessions[key] = (item[0], now)

# ── Strażnik żądań ─────────────────────────────────────────────────────────

ORIGINS = {"http://127.0.0.1:5180", "http://localhost:5180"}
# Ich obecność oznacza, że żądanie przeszło przez tunel lub reverse proxy.
PROXY_HEADERS = ("cf-connecting-ip", "cf-ray", "x-forwarded-for", "x-forwarded-host", "forwarded", "x-real-ip")

class LocalOnlyMiddleware:
    def __init__(self, app):
        self.app = app

    async def __call__(self, scope, receive, send):
        if scope["type"] == "lifespan":
            return await self.app(scope, receive, send)
        if scope["type"] != "http":
            return
        request = Request(scope)
        h = request.headers
        peer = request.client.host if request.client else ""
        if (peer not in ("127.0.0.1", "::1")
                or any(name in h for name in PROXY_HEADERS)
                or h.get("origin", "http://127.0.0.1:5180") not in ORIGINS
                or h.get("sec-fetch-site", "same-origin") not in ("same-origin", "none")):
            log.warning("Odrzucone żądanie: %s %s", peer, scope["path"])
            return await JSONResponse({"detail": "Forbidden"}, 403)(scope, receive, send)

        async def no_store(message):
            if message["type"] == "http.response.start":
                MutableHeaders(scope=message)["Cache-Control"] = "no-store"
            await send(message)

        await self.app(scope, receive, no_store)

app = FastAPI(dependencies=[Depends(auth)], docs_url=None, redoc_url=None, openapi_url=None)
# Ostatnio dodane działa jako pierwsze.
app.add_middleware(HardeningMiddleware)   # limit 1 MB, limit zapytań, nagłówki bezpieczeństwa
app.add_middleware(TrustedHostMiddleware, allowed_hosts=["127.0.0.1", "localhost"])
app.add_middleware(LocalOnlyMiddleware)

class Login(BaseModel):
    token: str = Field(..., max_length=256)

@app.post("/login")
def login(p: Login):
    global _failures, _locked_until
    with _lock:
        now = time.monotonic()
        wait = int(_locked_until - now) + 1
        if _locked_until > now:
            raise HTTPException(429, f"Zbyt wiele nieudanych prób. Odczekaj {wait} s.",
                                headers={"Retry-After": str(wait)})
        if not secrets.compare_digest(p.token.encode(), TOKEN.encode()):
            _failures += 1
            log.warning("Nieudane logowanie (%d/%d)", _failures, MAX_FAILURES)
            if _failures >= MAX_FAILURES:
                _failures, _locked_until = 0, now + COOLDOWN_SECONDS
            raise HTTPException(401, "Nieprawidłowy token.")
        _failures = 0
        for key in [k for k, v in _sessions.items() if _expired(*v, now)]:
            del _sessions[key]
        session = secrets.token_urlsafe(32)
        _sessions[_digest(session)] = (now, now)
    return {"session": session}

@app.post("/logout")
def logout(x_admin_session: str = Header("")):
    with _lock:
        _sessions.pop(_digest(x_admin_session), None)
    return {"ok": True}

MODELS = {"cafes": Cafe, "clients": Client, "reviews": Review, "reports": Report, "audit": AdminLog, "promos": PromoCode}
FIELDS = {"cafes": "id cafe_name city email owner_name review_count", "clients": "id nick full_name email phone created_at",
          "reviews": "id cafe_id nick rating comment owner_reply created_at",
          "reports": "id status category target_kind target_id reporter_kind reporter_id description snapshot decision created_at",
          "audit": "created_at action target reason", "promos": "id code days uses_count max_uses is_active"}
SEARCH = {"cafes": ("cafe_name", "email", "city"), "clients": ("nick", "email", "full_name"), "reviews": ("nick", "comment", "owner_reply")}

def row(o, f): return {k: getattr(o, k) for k in f.split()}

def audit(db: Session, action: str, target: str, reason: str):
    db.add(AdminLog(action=action, target=target[:80], reason=reason))

@app.get("/list/{what}")
def listing(what: str, q: str = Query("", max_length=100), offset: int = Query(0, ge=0, le=1_000_000),
            db: Session = Depends(get_db)):
    M = MODELS.get(what)
    if not M: raise HTTPException(404)
    query = db.query(M)
    if q and what in SEARCH:
        term = q.replace("\\", "\\\\").replace("%", "\\%").replace("_", "\\_")
        query = query.filter(or_(*[getattr(M, c).ilike(f"%{term}%", escape="\\") for c in SEARCH[what]]))
    if hasattr(M, "created_at"): query = query.order_by(M.created_at.desc())
    out = [row(o, FIELDS[what]) for o in query.offset(offset).limit(100)]
    if what in ("cafes", "clients"):
        blocks = {(b.kind, b.target_id) for b in db.query(Block)}
        for r in out:
            r["blocked"] = (what[:-1], r["id"]) in blocks
            if what == "cafes": r["publish_blocked"] = ("publish", r["id"]) in blocks
    return out

def _export(db: Session, kind: str, model, oid: str, export):
    o = db.get(model, oid)
    if not o: raise HTTPException(404)
    data = json.loads(export(o).body)
    audit(db, "view", f"{kind}:{oid}", "Podgląd danych osobowych")   # rozliczalność (RODO)
    db.commit()
    return data

@app.get("/clients/{cid}")
def client_detail(cid: str, db: Session = Depends(get_db)):
    return _export(db, "clients", Client, cid, lambda c: cl.export_data(client=c, db=db))

@app.get("/cafes/{cid}")
def cafe_detail(cid: str, db: Session = Depends(get_db)):
    return _export(db, "cafes", Cafe, cid, lambda c: ca.export_data(cafe=c, db=db))

class Act(BaseModel):
    action: Literal["block", "unblock", "block_publish", "unblock_publish", "delete", "delete_reply", "resolve", "reject", "toggle"]
    kind: Literal["cafes", "clients", "reviews", "reports", "promos"]
    id: str = Field(..., max_length=36)
    reason: str = Field(..., min_length=5, max_length=1000)

def notify(to, what, reason):
    if to:
        _send_safely(to, "Caffenacci: decyzja moderacyjna",
                     f"{what}\n\nUzasadnienie: {reason}\n\nDecyzję podjął człowiek. Możesz się od niej odwołać, odpisując na adres kontaktowy Caffenacci.")

@app.post("/action")
def action(p: Act, db: Session = Depends(get_db)):
    o = db.get(MODELS[p.kind], p.id)
    if not o: raise HTTPException(404)
    a, mail, after = p.action, None, []
    blocking = a in ("block", "unblock") and p.kind in ("cafes", "clients")
    publishing = a in ("block_publish", "unblock_publish") and p.kind == "cafes"
    if blocking or publishing:
        kind = "publish" if publishing else p.kind[:-1]
        b = db.get(Block, (kind, p.id))
        if a.startswith("un"):
            if b: db.delete(b)
        elif not b:
            db.add(Block(kind=kind, target_id=p.id, reason=p.reason))
            if p.kind == "cafes":
                db.query(CafeSite).filter(CafeSite.cafe_id == p.id).update({"is_published": False})
        mail = (o.email, f"Zmiana statusu: {a}")
        after.append(lambda: invalidate_cafe(p.id))
    elif p.kind == "cafes" and a == "delete":
        mails, files = ca._build_client_cancellations(db, o), ca._collect_files(db, p.id)
        mail = (o.email, "Twoje konto kawiarni zostało usunięte.")
        ca._purge_cafe(db, o)
        db.query(Block).filter(Block.target_id == p.id).delete()
        after += [lambda: ca._delete_files(p.id, files), lambda: ca._send_all(mails)]
    elif p.kind == "clients" and a == "delete":
        mail = (o.email, "Twoje konto zostało usunięte.")
        db.query(Block).filter(Block.target_id == p.id).delete()
        after.append(lambda: cl.purge_client(db, o))
    elif p.kind == "reviews" and a in ("delete", "delete_reply"):
        cafe_id = o.cafe_id
        if a == "delete":
            author = db.get(Client, o.client_id) if o.client_id else None
            mail = (author and author.email, f"Usunęliśmy Twoją opinię: {o.comment or ''}")
            db.delete(o); refresh_review_stats(db, cafe_id)
        else:
            mail = (db.get(Cafe, cafe_id).email, f"Usunęliśmy odpowiedź na opinię: {o.owner_reply or ''}")
            o.owner_reply = o.owner_reply_at = None
        after.append(lambda: invalidate_cafe(cafe_id))
    elif p.kind == "reports" and a in ("resolve", "reject"):
        o.status, o.decision, o.resolved_at = ("resolved" if a == "resolve" else "rejected"), p.reason, utcnow()
        who = db.get(Client if o.reporter_kind == "client" else Cafe, o.reporter_id)
        mail = (who and who.email, "Rozpatrzyliśmy Twoje zgłoszenie.")
    elif p.kind == "promos" and a == "toggle":
        o.is_active = not o.is_active
    else:
        raise HTTPException(400, "Niedozwolona akcja")
    audit(db, a, f"{p.kind}:{p.id}", p.reason)
    db.commit()
    for f in after: f()
    if mail: notify(*mail, p.reason)
    return {"ok": True}

class Promo(BaseModel):
    code: str = Field(..., min_length=8, max_length=50, pattern=r"^[A-Za-z0-9_-]+$")
    days: int = Field(..., gt=0, le=730)
    max_uses: int | None = Field(1, gt=0, le=100_000)

@app.post("/promos")
def add_promo(p: Promo, db: Session = Depends(get_db)):
    code = p.code.upper()
    if db.query(PromoCode).filter_by(code=code).first(): raise HTTPException(409, "Kod istnieje")
    db.add(PromoCode(code=code, days=p.days, max_uses=p.max_uses))
    audit(db, "add_promo", f"promos:{code}", f"{p.days} dni, limit użyć: {p.max_uses or 'brak'}")
    db.commit()
    return {"ok": True}
