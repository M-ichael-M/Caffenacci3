from fastapi import Request
from fastapi.concurrency import run_in_threadpool
from fastapi.responses import JSONResponse
from app.core.config import settings
from app.core.database import SessionLocal
from app.core.security import request_token_payload
from app.models.cafe_profile import CafeProfile, ProfileEmployee
from app.models.moderation import Block

def _blocked(request: Request) -> bool:
    auth = request.headers.get("authorization", "")
    path = request.url.path
    if request.method == "POST" and path in ("/auth/logout", "/client-auth/logout", "/employee-auth/logout"):
        return False
    if auth.lower().startswith("bearer "):
        p = request_token_payload(request, auth[7:])
    elif path.startswith(("/preview/", "/site/preview/")):
        cookie = request.cookies.get(settings.PREVIEW_COOKIE_NAME)
        p = request_token_payload(request, cookie) if cookie else None
    else:
        p = None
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
    if await run_in_threadpool(_blocked, request):
        return JSONResponse({"detail": "Konto zostało zablokowane przez administratora.", "code": "blocked"}, 403)
    return await call_next(request)
