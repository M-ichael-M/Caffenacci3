"""Wspólne warunki dostępu do publicznej strony kawiarni."""
from __future__ import annotations

from datetime import timedelta

from sqlalchemy import and_, or_, select
from sqlalchemy.orm import Session

from app.core.time import utcnow
from app.models.billing import Subscription
from app.models.site import CafeSite
from app.models.moderation import Block

LAPSED_GRACE = timedelta(days=30)

# Dostęp, który skończy się sam (kod promo albo anulowana subskrypcja).
ACCESS_ENDS = or_(Subscription.kind != "subscription", Subscription.price_minor.is_(None),
                  Subscription.cancel_at_period_end.is_(True))


def blocked_cafe_ids():
    return select(Block.target_id).where(Block.kind.in_(("cafe", "publish")))


def live_cafe_ids():
    """Selectable identyfikatorów kawiarni z opublikowaną i dostępną stroną."""
    now = utcnow()
    has_access = or_(
        # Płatna subskrypcja odnawia się automatycznie, chyba że anulowano ją
        # na koniec okresu. Wtedy dostęp trwa do period_end.
        and_(Subscription.kind == "subscription", Subscription.price_minor.is_not(None),
             Subscription.cancel_at_period_end.is_(False)),
        Subscription.period_end > now,
    )
    return (
        select(CafeSite.cafe_id)
        .join(Subscription, Subscription.cafe_id == CafeSite.cafe_id)
        .where(CafeSite.is_published.is_(True), has_access,
               CafeSite.cafe_id.notin_(blocked_cafe_ids()))
    )


def is_site_live(cafe_id: str, db: Session) -> bool:
    """Czy strona jest opublikowana i kawiarnia ma aktualny dostęp."""
    return db.query(live_cafe_ids().where(CafeSite.cafe_id == cafe_id).exists()).scalar() is True


def is_site_lapsed(cafe_id: str, db: Session) -> bool:
    """Opublikowana strona, której dostęp wygasł mniej niż 30 dni temu."""
    now = utcnow()
    return db.query(CafeSite.cafe_id).join(
        Subscription, Subscription.cafe_id == CafeSite.cafe_id
    ).filter(
        CafeSite.cafe_id == cafe_id,
        CafeSite.is_published.is_(True),
        ACCESS_ENDS,
        Subscription.period_end <= now,
        Subscription.period_end > now - LAPSED_GRACE,
        CafeSite.cafe_id.notin_(blocked_cafe_ids()),
    ).first() is not None
