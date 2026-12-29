from datetime import timedelta
from typing import Literal
from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.security import decode_access_token
from app.core.time import utcnow
from app.models import Cafe, Client, Review, Order, Reservation
from app.models.moderation import Report

router = APIRouter(prefix="/reports", tags=["reports"])

class ReportIn(BaseModel):
    target: Literal["cafe", "review", "reply", "review_author", "order", "reservation"]
    id: str = Field(..., max_length=36)
    category: Literal["illegal", "abuse", "spam", "fake", "no_show", "privacy", "other"]
    description: str = Field(..., min_length=10, max_length=2000)

@router.post("", status_code=201)
def create(p: ReportIn, c: HTTPAuthorizationCredentials = Depends(HTTPBearer()), db: Session = Depends(get_db)):
    t = decode_access_token(c.credentials, db)
    if not t or t.get("role") not in (None, "client"):
        raise HTTPException(401, "Zaloguj się, aby zgłosić.")
    who = "client" if t.get("role") == "client" else "cafe"
    if not db.get(Client if who == "client" else Cafe, t["sub"]):
        raise HTTPException(401, "Konto nie istnieje.")
    kind, tid, snap = p.target, p.id, None
    model = {"cafe": Cafe, "review": Review, "reply": Review, "review_author": Review,
             "order": Order, "reservation": Reservation}[p.target]
    o = db.get(model, p.id)
    if not o:
        raise HTTPException(404, "Nie znaleziono.")
    if p.target in ("review_author", "order", "reservation"):
        if who != "cafe" or o.cafe_id != t["sub"] or not o.client_id:
            raise HTTPException(403, "Nie możesz zgłosić tego użytkownika.")
        kind, tid = "client", o.client_id
        snap = getattr(o, "comment", None)
    elif p.target == "cafe":
        if who != "client":
            raise HTTPException(403, "Niedozwolone.")
        snap = o.cafe_name
    else:
        if who == "cafe" and (p.target != "review" or o.cafe_id != t["sub"]):
            raise HTTPException(403, "Niedozwolone.")
        snap = o.comment if p.target == "review" else o.owner_reply
    mine = db.query(Report).filter(Report.reporter_id == t["sub"])
    if mine.filter(Report.target_id == tid, Report.target_kind == kind, Report.status == "open").first():
        raise HTTPException(409, "To zgłoszenie już czeka na rozpatrzenie.")
    if mine.filter(Report.created_at > utcnow() - timedelta(days=1)).count() >= 10:
        raise HTTPException(429, "Limit zgłoszeń na dobę.")
    r = Report(reporter_kind=who, reporter_id=t["sub"], target_kind=kind, target_id=tid,
               category=p.category, description=p.description, snapshot=snap)
    db.add(r); db.commit()
    return {"id": r.id, "message": "Przyjęliśmy zgłoszenie."}
