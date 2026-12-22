from fastapi import Request
from fastapi.responses import JSONResponse
from app.core.database import SessionLocal
from app.core.security import decode_access_token
from app.models.cafe_profile import CafeProfile, ProfileEmployee
from app.models.moderation import Block

def _blocked(request: Request) -> bool:
    auth = request.headers.get("authorization", "")
    p = decode_access_token(auth[7:]) if auth.lower().startswith("bearer ") else None
    path = request.url.path
    ordering = request.method == "POST" and path.startswith(("/orders/client/", "/reservations/client/"))
    if not p and not ordering:
        return False
    with SessionLocal() as db:
        if ordering and db.query(Block).filter(Block.kind == "cafe", Block.target_id.in_(path.split("/"))).first():
            return True
        if not p:
            return False
        sub, role = p.get("sub"), p.get("role")
        if role == "employee":
            sub = db.query(CafeProfile.cafe_id).join(ProfileEmployee).filter(ProfileEmployee.id == sub).scalar()
        return db.get(Block, ("client" if role == "client" else "cafe", sub or "")) is not None

async def block_guard(request: Request, call_next):
    if _blocked(request):
        return JSONResponse({"detail": "Konto zostało zablokowane przez administratora.", "code": "blocked"}, 403)
    return await call_next(request)
