"""Jak często właściciel może zmienić adres strony (nazwę lub miasto).

- strona nigdy nieopublikowana: bez limitu, stary adres zwalniany od razu,
- po publikacji: jedna zmiana na 30 dni,
- w ciągu 24 h od zmiany: jedna darmowa poprawka (literówka), błędny adres nie jest rezerwowany.
"""
from __future__ import annotations

from datetime import datetime, timedelta

from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.core.slugs import apply_slug_change, slug_matches, was_ever_published
from app.core.time import utcnow

RENAME_COOLDOWN = timedelta(days=30)
CORRECTION_WINDOW = timedelta(hours=24)


def _correction_open(cafe, now: datetime) -> bool:
    return bool(cafe.slug_changed_at
                and not cafe.slug_correction_used
                and now - cafe.slug_changed_at <= CORRECTION_WINDOW)


def rename_locked_until(cafe) -> datetime | None:
    """None = zmianę można wykonać teraz."""
    now = utcnow()
    if not cafe.slug_changed_at or _correction_open(cafe, now):
        return None
    until = cafe.slug_changed_at + RENAME_COOLDOWN
    return until if until > now else None


def change_slug(cafe, db: Session) -> bool:
    """Wołać po ustawieniu nowych cafe_name/city, przed commitem."""
    # Zmiana wielkości liter, polskich znaków itp. nie rusza adresu i nie zużywa limitu.
    if slug_matches(cafe.slug, cafe.cafe_name, cafe.city):
        return False

    if not was_ever_published(cafe.id, db):
        return apply_slug_change(cafe, db, reserve_old=False)

    now = utcnow()
    if _correction_open(cafe, now):
        changed = apply_slug_change(cafe, db, reserve_old=False)
        if changed:
            cafe.slug_correction_used = True
        return changed

    until = rename_locked_until(cafe)
    if until:
        raise HTTPException(
            409, detail=f"Nazwę lub miasto można ponownie zmienić po {until:%d.%m.%Y %H:%M} UTC.")

    changed = apply_slug_change(cafe, db)
    if changed:
        cafe.slug_changed_at = now
        cafe.slug_correction_used = False
    return changed
