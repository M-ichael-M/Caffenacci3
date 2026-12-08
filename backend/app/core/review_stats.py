"""Denormalizowane statystyki opinii na `cafes` (review_count, review_sum, avg_rating)."""
from __future__ import annotations

from sqlalchemy import func, update
from sqlalchemy.orm import Session

from app.models.cafe import Cafe
from app.models.review import Review


def refresh_review_stats(db: Session, cafe_id: str) -> None:
    """Przelicza statystyki jednej kawiarni. Wołać w TEJ SAMEJ transakcji co zmiana opinii,
    przed commitem. Blokada wiersza kawiarni serializuje równoległe zapisy, a agregat po
    uzyskaniu blokady widzi już zatwierdzone opinie z innych transakcji."""
    db.flush()  # sesja ma autoflush=False — agregat musi widzieć własną zmianę
    db.query(Cafe.id).filter(Cafe.id == cafe_id).with_for_update().first()
    total, count = (
        db.query(func.coalesce(func.sum(Review.rating), 0), func.count(Review.id))
        .filter(Review.cafe_id == cafe_id)
        .one()
    )
    total, count = int(total), int(count)
    # Core UPDATE (nie ORM) — nie wyzwala dodatkowo siatki bezpieczeństwa page_cache;
    # sama zmiana Review ją i tak wyzwala.
    db.execute(
        update(Cafe)
        .where(Cafe.id == cafe_id)
        .values(review_count=count, review_sum=total, avg_rating=(total / count if count else None))
        .execution_options(synchronize_session=False)
    )