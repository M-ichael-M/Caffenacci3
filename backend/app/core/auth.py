from fastapi import Request, Depends, HTTPException, Response, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.orm import Session

from app.core.config import settings
from app.core.database import get_db
from app.core.security import ACCESS_MAX_MINUTES, create_access_token, decode_access_token, request_token_payload
from app.models.cafe import Cafe

bearer_scheme = HTTPBearer()


def get_current_cafe(
    request: Request,
    credentials: HTTPAuthorizationCredentials = Depends(bearer_scheme),
    db: Session = Depends(get_db),
) -> Cafe:
    payload = request_token_payload(request, credentials.credentials, db)
    if not payload or payload.get("role") is not None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Nieprawidłowy lub wygasły token.",
            headers={"WWW-Authenticate": "Bearer"},
        )
    cafe = db.query(Cafe).filter(Cafe.id == payload.get("sub")).first()
    if not cafe:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Kawiarnia nie znaleziona.",
        )
    return cafe


def is_valid_preview_token(token: str | None, cafe_id: str, db=None) -> bool:
    if not token:
        return False
    payload = decode_access_token(token, db)
    return bool(
        payload
        and payload.get("role") == "preview"
        and payload.get("sub") == cafe_id
    )


def set_preview_cookie(response: Response, cafe_id: str, owner_token: str, db: Session) -> None:
    owner = decode_access_token(owner_token, db)
    if not owner or owner.get("role") is not None or owner["sub"] != cafe_id:
        raise HTTPException(401, detail="Nieprawidłowa sesja.")
    token = create_access_token(
        data={"sub": cafe_id, "role": "preview", "sid": owner["sid"], "sst": owner["sst"]},
        expires_minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES,
        db=db,
    )
    response.set_cookie(
        key=settings.PREVIEW_COOKIE_NAME,
        value=token,
        max_age=min(settings.ACCESS_TOKEN_EXPIRE_MINUTES, ACCESS_MAX_MINUTES) * 60,
        httponly=True,
        secure=settings.preview_cookie_secure,
        samesite=settings.PREVIEW_COOKIE_SAMESITE,
        domain=settings.preview_cookie_domain,
        path="/",
    )


def clear_preview_cookie(response: Response) -> None:
    response.delete_cookie(
        key=settings.PREVIEW_COOKIE_NAME,
        httponly=True,
        secure=settings.preview_cookie_secure,
        samesite=settings.PREVIEW_COOKIE_SAMESITE,
        domain=settings.preview_cookie_domain,
        path="/",
    )
