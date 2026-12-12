from __future__ import annotations

from typing import Optional

from fastapi import APIRouter, Depends, HTTPException, Query, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.orm import Session
from sqlalchemy import func
from sqlalchemy.exc import IntegrityError

from app.core.database import get_db
from app.core.review_stats import refresh_review_stats
from app.core.security import decode_access_token
from app.core.time import utcnow
from app.core.visited import get_client_visited_cafe_ids, get_verified_visitor_ids
from app.models.cafe import Cafe
from app.models.client import Client
from app.models.review import Review
from app.routers.client_auth import get_current_client
from app.schemas.review import (
    ReviewOut, ReviewListOut, ReviewSummaryOut, ClientReviewIn, ReviewUpdateIn,
    ReviewReplyIn, ClientReviewOut, ClientReviewListOut,
)
router = APIRouter(prefix="/reviews", tags=["reviews"])
bearer_scheme = HTTPBearer()


def get_current_cafe(
    credentials: HTTPAuthorizationCredentials = Depends(bearer_scheme),
    db: Session = Depends(get_db),
) -> Cafe:
    payload = decode_access_token(credentials.credentials)
    if not payload:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Nieprawidłowy lub wygasły token.",
            headers={"WWW-Authenticate": "Bearer"},
        )
    cafe = db.query(Cafe).filter(Cafe.id == payload.get("sub")).first()
    if not cafe:
        raise HTTPException(status_code=404, detail="Kawiarnia nie znaleziona.")
    return cafe


def _aggregate(cafe_id: str, db: Session) -> tuple[float, int]:
    avg, count = (
        db.query(func.avg(Review.rating), func.count(Review.id))
        .filter(Review.cafe_id == cafe_id)
        .first()
    )
    return (round(float(avg), 2) if avg is not None else 0.0, count or 0)


def _to_review_out(review: Review, verified_ids: set[str]) -> ReviewOut:
    return ReviewOut(
        id=review.id,
        nick=review.nick,
        rating=review.rating,
        comment=review.comment,
        verified_visit=bool(review.client_id and review.client_id in verified_ids),
        owner_reply=review.owner_reply,
        owner_reply_at=review.owner_reply_at,
        created_at=review.created_at,
    )


def _serialize_reviews(db: Session, cafe_id: str, rows: list[Review]) -> list[ReviewOut]:
    verified_ids = get_verified_visitor_ids(db, cafe_id, [r.client_id for r in rows])
    return [_to_review_out(r, verified_ids) for r in rows]



# ══════════════════════════════════════════════════════════════════════════════
# OPINIA OD ZALOGOWANEGO KLIENTA — wygenerowana strona kawiarni
# ══════════════════════════════════════════════════════════════════════════════

@router.post(
    "/client/{cafe_id}",
    response_model=ReviewOut,
    status_code=status.HTTP_201_CREATED,
    summary="Dodaj opinię jako zalogowany klient",
)
def create_review_as_client(
    cafe_id: str,
    payload: ClientReviewIn,
    current_client: Client  = Depends(get_current_client),
    db:             Session = Depends(get_db),
):
    cafe = db.query(Cafe).filter(Cafe.id == cafe_id).first()
    if not cafe:
        raise HTTPException(404, detail="Kawiarnia nie istnieje.")

    existing = (
        db.query(Review)
        .filter(Review.cafe_id == cafe_id, Review.client_id == current_client.id)
        .first()
    )
    if existing:
        raise HTTPException(status.HTTP_409_CONFLICT, detail="Dodałeś już opinię o tej kawiarni.")

    review = Review(
        cafe_id   = cafe_id,
        nick      = current_client.nick,
        rating    = payload.rating,
        comment   = payload.comment,
        client_id = current_client.id,
    )
    db.add(review)
    try:
        refresh_review_stats(db, cafe_id)   # flush + przeliczenie w tej samej transakcji
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status.HTTP_409_CONFLICT, detail="Dodałeś już opinię o tej kawiarni.")
    db.refresh(review)
    verified_ids = get_verified_visitor_ids(db, cafe_id, [review.client_id])
    return _to_review_out(review, verified_ids)

# ══════════════════════════════════════════════════════════════════════════════
# WŁASNA OPINIA — sprawdzenie / edycja / usunięcie przez zalogowanego klienta
# ══════════════════════════════════════════════════════════════════════════════

@router.get(
    "/client/{cafe_id}/mine",
    response_model=Optional[ReviewOut],
    summary="Pobierz własną opinię o kawiarni, jeśli istnieje",
)
def get_my_review(
    cafe_id: str,
    current_client: Client  = Depends(get_current_client),
    db:             Session = Depends(get_db),
):
    review = (
        db.query(Review)
        .filter(Review.cafe_id == cafe_id, Review.client_id == current_client.id)
        .first()
    )
    if not review:
        return None
    verified_ids = get_verified_visitor_ids(db, cafe_id, [review.client_id])
    return _to_review_out(review, verified_ids)


@router.patch(
    "/client/{review_id}",
    response_model=ReviewOut,
    summary="Edytuj własną opinię",
)
def update_my_review(
    review_id: str,
    payload:   ReviewUpdateIn,
    current_client: Client  = Depends(get_current_client),
    db:             Session = Depends(get_db),
):
    review = db.query(Review).filter(Review.id == review_id).first()
    if not review:
        raise HTTPException(404, detail="Opinia nie istnieje.")
    if review.client_id != current_client.id:
        raise HTTPException(403, detail="Nie możesz edytować tej opinii.")

    review.rating  = payload.rating
    review.comment = payload.comment
    refresh_review_stats(db, review.cafe_id)
    db.commit()
    db.refresh(review)
    verified_ids = get_verified_visitor_ids(db, review.cafe_id, [review.client_id])
    return _to_review_out(review, verified_ids)


@router.delete(
    "/client/{review_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Usuń własną opinię",
)
def delete_my_review(
    review_id: str,
    current_client: Client  = Depends(get_current_client),
    db:             Session = Depends(get_db),
):
    review = db.query(Review).filter(Review.id == review_id).first()
    if not review:
        raise HTTPException(404, detail="Opinia nie istnieje.")
    if review.client_id != current_client.id:
        raise HTTPException(403, detail="Nie możesz usunąć tej opinii.")
    cafe_id = review.cafe_id
    db.delete(review)
    refresh_review_stats(db, cafe_id)
    db.commit()

# ══════════════════════════════════════════════════════════════════════════════
# PUBLICZNA LISTA OPINII — bez logowania, do wygenerowanej strony kawiarni
# ══════════════════════════════════════════════════════════════════════════════

@router.get("/public/{cafe_id}", response_model=ReviewListOut,
            summary="Pobierz opinie o kawiarni (publiczne, stronicowane)")
def list_reviews_public(
    cafe_id: str,
    offset: int = Query(0, ge=0),
    limit:  int = Query(10, ge=1, le=50),
    db: Session = Depends(get_db),
):
    cafe = db.query(Cafe).filter(Cafe.id == cafe_id).first()
    if not cafe:
        raise HTTPException(404, detail="Kawiarnia nie istnieje.")

    rows = (
        db.query(Review)
        .filter(Review.cafe_id == cafe_id)
        .order_by(Review.created_at.desc(), Review.id.desc())
        .offset(offset)
        .limit(limit)
        .all()
    )
    avg, count = _aggregate(cafe_id, db)
    return ReviewListOut(
        reviews=_serialize_reviews(db, cafe_id, rows),
        average_rating=avg,
        count=count,
    )


# ══════════════════════════════════════════════════════════════════════════════
# LISTA OPINII (właściciel)
# ══════════════════════════════════════════════════════════════════════════════

@router.get("", response_model=ReviewListOut, summary="Pobierz opinie o własnej kawiarni (stronicowane)")
def list_reviews(
    offset: int = Query(0, ge=0),
    limit:  int = Query(20, ge=1, le=100),
    current_cafe: Cafe = Depends(get_current_cafe),
    db: Session = Depends(get_db),
):
    rows = (
        db.query(Review).filter(Review.cafe_id == current_cafe.id)
        .order_by(Review.created_at.desc(), Review.id.desc())
        .offset(offset).limit(limit).all()
    )
    avg, count = _aggregate(current_cafe.id, db)
    return ReviewListOut(
        reviews=_serialize_reviews(db, current_cafe.id, rows),
        average_rating=avg,
        count=count,
    )


@router.put(
    "/{review_id}/reply",
    response_model=ReviewOut,
    summary="Dodaj lub edytuj odpowiedź właściciela na opinię",
)
def reply_to_review(
    review_id: str,
    payload: ReviewReplyIn,
    current_cafe: Cafe = Depends(get_current_cafe),
    db: Session = Depends(get_db),
):
    reply_text = payload.reply.strip()
    if not reply_text:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="Treść odpowiedzi nie może być pusta.",
        )

    review = db.query(Review).filter(Review.id == review_id).first()
    if not review:
        raise HTTPException(status_code=404, detail="Opinia nie istnieje.")
    if review.cafe_id != current_cafe.id:
        raise HTTPException(status_code=403, detail="Nie możesz odpowiedzieć na tę opinię.")

    review.owner_reply = reply_text
    review.owner_reply_at = utcnow()
    db.commit()
    db.refresh(review)
    verified_ids = get_verified_visitor_ids(db, current_cafe.id, [review.client_id])
    return _to_review_out(review, verified_ids)


@router.delete(
    "/{review_id}/reply",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Usuń odpowiedź właściciela na opinię",
)
def delete_review_reply(
    review_id: str,
    current_cafe: Cafe = Depends(get_current_cafe),
    db: Session = Depends(get_db),
):
    review = db.query(Review).filter(Review.id == review_id).first()
    if not review:
        raise HTTPException(status_code=404, detail="Opinia nie istnieje.")
    if review.cafe_id != current_cafe.id:
        raise HTTPException(status_code=403, detail="Nie możesz usunąć odpowiedzi z tej opinii.")

    review.owner_reply = None
    review.owner_reply_at = None
    db.commit()


# ══════════════════════════════════════════════════════════════════════════════
# PODSUMOWANIE — lekki endpoint do zakładki „Przegląd”
# ══════════════════════════════════════════════════════════════════════════════

@router.get("/summary", response_model=ReviewSummaryOut, summary="Średnia ocena + liczba opinii")
def reviews_summary(
    current_cafe: Cafe    = Depends(get_current_cafe),
    db:           Session = Depends(get_db),
):
    avg, count = _aggregate(current_cafe.id, db)
    return ReviewSummaryOut(average_rating=avg, count=count)

# ══════════════════════════════════════════════════════════════════════════════
# MOJE OPINIE — połączony widok klienta, wszystkie kawiarnie naraz
# ══════════════════════════════════════════════════════════════════════════════

@router.get(
    "/client/mine",
    response_model=ClientReviewListOut,
    summary="Pobierz wszystkie opinie zalogowanego klienta (wszystkie kawiarnie)",
)
def list_my_reviews(
    limit:  int = Query(50, ge=1, le=200),
    offset: int = Query(0, ge=0),
    current_client: Client = Depends(get_current_client),
    db: Session = Depends(get_db),
):
    q = (db.query(Review).filter(Review.client_id == current_client.id)
         .order_by(Review.created_at.desc(), Review.id.desc()))
    rows = q.offset(offset).limit(limit + 1).all()
    has_more, rows = len(rows) > limit, rows[:limit]
    cafe_ids = {review.cafe_id for review in rows}
    cafes = (
        {cafe.id: cafe for cafe in db.query(Cafe).filter(Cafe.id.in_(cafe_ids)).all()}
        if cafe_ids else {}
    )
    visited_cafe_ids = get_client_visited_cafe_ids(db, current_client.id, cafe_ids)
    result = [
        ClientReviewOut(
            **_to_review_out(
                review,
                {current_client.id} if review.cafe_id in visited_cafe_ids else set(),
            ).model_dump(),
            cafe_id=review.cafe_id,
            cafe_name=(cafes[review.cafe_id].cafe_name
                       if review.cafe_id in cafes else "Nieznana kawiarnia"),
        )
        for review in rows
    ]
    return ClientReviewListOut(reviews=result, has_more=has_more)
