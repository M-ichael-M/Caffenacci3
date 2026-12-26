from fastapi import Depends, HTTPException, Response, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.orm import Session

from app.core.config import settings
from app.core.database import get_db
from app.core.security import create_access_token, decode_access_token
from app.models.cafe import Cafe

bearer_scheme = HTTPBearer()


def get_current_cafe(
    credentials: HTTPAuthorizationCredentials = Depends(bearer_scheme),
    db: Session = Depends(get_db),
) -> Cafe:
    payload = decode_access_token(credentials.credentials)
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


def is_valid_preview_token(token: str | None, cafe_id: str) -> bool:
    if not token:
        return False
    payload = decode_access_token(token)
    return bool(
        payload
        and payload.get("role") == "preview"
        and payload.get("sub") == cafe_id
    )


def set_preview_cookie(response: Response, cafe_id: str) -> None:
    token = create_access_token(
        data={"sub": cafe_id, "role": "preview"},
        expires_minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES,
    )
    response.set_cookie(
        key=settings.PREVIEW_COOKIE_NAME,
        value=token,
        max_age=settings.ACCESS_TOKEN_EXPIRE_MINUTES * 60,
        httponly=True,
        secure=settings.is_production or settings.PREVIEW_COOKIE_SAMESITE == "none",
        samesite=settings.PREVIEW_COOKIE_SAMESITE,
        domain=settings.preview_cookie_domain,
        path="/",
    )


def clear_preview_cookie(response: Response) -> None:
    response.delete_cookie(
        key=settings.PREVIEW_COOKIE_NAME,
        httponly=True,
        secure=settings.is_production or settings.PREVIEW_COOKIE_SAMESITE == "none",
        samesite=settings.PREVIEW_COOKIE_SAMESITE,
        domain=settings.preview_cookie_domain,
        path="/",
    )
