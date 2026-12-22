"""Lokalne API admina. NIGDY nie wdrażać; uruchamiać tylko na 127.0.0.1."""
import secrets, json
from typing import Literal
from fastapi import FastAPI, Depends, Header, HTTPException
from pydantic import BaseModel, Field
from pydantic_settings import BaseSettings, SettingsConfigDict
from sqlalchemy import or_
from sqlalchemy.orm import Session
from starlette.middleware.trustedhost import TrustedHostMiddleware
from app.core.database import get_db
from app.core.emailer import _send_safely
from app.core.review_stats import refresh_review_stats
from app.core.page_cache import invalidate_cafe
from app.core.time import utcnow
from app.models import Cafe, Client, Review, Order, Reservation, CafeSite, PromoCode
from app.models.moderation import Block, Report, AdminLog
from app.routers import cafe_account as ca, client_account as cl

class S(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")
    ADMIN_TOKEN: str = ""
TOKEN = S().ADMIN_TOKEN
if len(TOKEN) < 32:
    raise SystemExit("Ustaw ADMIN_TOKEN (min. 32 znaki) w backend/.env")

def auth(x_admin_token: str = Header("")):
    if not secrets.compare_digest(x_admin_token.encode(), TOKEN.encode()):
        raise HTTPException(401, "Zły token")

app = FastAPI(dependencies=[Depends(auth)], docs_url=None, redoc_url=None, openapi_url=None)
app.add_middleware(TrustedHostMiddleware, allowed_hosts=["127.0.0.1", "localhost"])
MODELS = {"cafes": Cafe, "clients": Client, "reviews": Review, "reports": Report, "audit": AdminLog, "promos": PromoCode}
FIELDS = {"cafes": "id cafe_name city email owner_name review_count", "clients": "id nick full_name email phone created_at",
          "reviews": "id cafe_id nick rating comment owner_reply created_at",
          "reports": "id status category target_kind target_id reporter_kind reporter_id description snapshot decision created_at",
          "audit": "created_at action target reason", "promos": "id code days uses_count max_uses is_active"}
SEARCH = {"cafes": ("cafe_name", "email", "city"), "clients": ("nick", "email", "full_name"), "reviews": ("nick", "comment", "owner_reply")}

def row(o, f): return {k: getattr(o, k) for k in f.split()}

@app.get("/list/{what}")
def listing(what: str, q: str = "", offset: int = 0, db: Session = Depends(get_db)):
    M = MODELS.get(what)
    if not M: raise HTTPException(404)
    query = db.query(M)
    if q and what in SEARCH:
        query = query.filter(or_(*[getattr(M, c).ilike(f"%{q}%") for c in SEARCH[what]]))
    if hasattr(M, "created_at"): query = query.order_by(M.created_at.desc())
    out = [row(o, FIELDS[what]) for o in query.offset(offset).limit(100)]
    if what in ("cafes", "clients"):
        blocks = {(b.kind, b.target_id) for b in db.query(Block)}
        for r in out:
            r["blocked"] = (what[:-1], r["id"]) in blocks
            if what == "cafes": r["publish_blocked"] = ("publish", r["id"]) in blocks
    return out

@app.get("/clients/{cid}")
def client_detail(cid: str, db: Session = Depends(get_db)):
    c = db.get(Client, cid)
    if not c: raise HTTPException(404)
    return json.loads(cl.export_data(client=c, db=db).body)

@app.get("/cafes/{cid}")
def cafe_detail(cid: str, db: Session = Depends(get_db)):
    c = db.get(Cafe, cid)
    if not c: raise HTTPException(404)
    return json.loads(ca.export_data(cafe=c, db=db).body)

class Act(BaseModel):
    action: Literal["block", "unblock", "block_publish", "unblock_publish", "delete", "delete_reply", "resolve", "reject", "toggle"]
    kind: Literal["cafes", "clients", "reviews", "reports", "promos"]
    id: str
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
    if p.kind in ("cafes", "clients") and "block" in a:
        kind = "publish" if a.endswith("publish") else p.kind[:-1]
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
    db.add(AdminLog(action=a, target=f"{p.kind}:{p.id}", reason=p.reason))
    db.commit()
    for f in after: f()
    if mail: notify(*mail, p.reason)
    return {"ok": True}

class Promo(BaseModel):
    code: str = Field(..., min_length=2, max_length=50)
    days: int = Field(..., gt=0)

@app.post("/promos")
def add_promo(p: Promo, db: Session = Depends(get_db)):
    code = p.code.strip().upper()
    if db.query(PromoCode).filter_by(code=code).first(): raise HTTPException(409, "Kod istnieje")
    db.add(PromoCode(code=code, days=p.days)); db.commit()
    return {"ok": True}
