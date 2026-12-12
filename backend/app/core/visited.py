from __future__ import annotations

from typing import Iterable

from sqlalchemy import and_, or_, select, union
from sqlalchemy.orm import Session

from app.core.cafe_time import cafe_now, zone
from app.core.languages import DEFAULT_TIME_ZONE
from app.models.loyalty import LoyaltyTransaction
from app.models.order import Order, OrderStatus
from app.models.reservation import Reservation, ReservationStatus
from app.models.translation import CafeLanguageSettings

ELIGIBLE_LOYALTY_KINDS = ("earn_points", "redeem_points", "add_stamp")


def _cafe_today_iso(db: Session, cafe_id: str) -> str:
    row = (
        db.query(CafeLanguageSettings.time_zone)
        .filter(CafeLanguageSettings.cafe_id == cafe_id)
        .first()
    )
    tz_name = (row[0] if row and row[0] else None) or DEFAULT_TIME_ZONE
    return cafe_now(zone(tz_name)).date().isoformat()


def get_verified_visitor_ids(
    db: Session,
    cafe_id: str,
    client_ids: Iterable[str | None],
) -> set[str]:
    """Return the subset of `client_ids` who have an eligible completed visit at `cafe_id`."""
    ids = {cid for cid in client_ids if cid}
    if not ids:
        return set()

    today_str = _cafe_today_iso(db, cafe_id)
    q = union(
        select(Order.client_id.label("client_id")).where(
            Order.cafe_id == cafe_id,
            Order.client_id.in_(ids),
            Order.status == OrderStatus.completed,
        ),
        select(Reservation.client_id.label("client_id")).where(
            Reservation.cafe_id == cafe_id,
            Reservation.client_id.in_(ids),
            Reservation.status == ReservationStatus.confirmed,
            Reservation.date < today_str,
        ),
        select(LoyaltyTransaction.client_id.label("client_id")).where(
            LoyaltyTransaction.cafe_id == cafe_id,
            LoyaltyTransaction.client_id.in_(ids),
            LoyaltyTransaction.kind.in_(ELIGIBLE_LOYALTY_KINDS),
        ),
    )
    return {row[0] for row in db.execute(q).all() if row[0]}


def get_client_visited_cafe_ids(
    db: Session,
    client_id: str,
    cafe_ids: Iterable[str | None],
) -> set[str]:
    """Return the subset of `cafe_ids` where `client_id` has an eligible completed visit."""
    ids = {cid for cid in cafe_ids if cid}
    if not ids:
        return set()

    tz_rows = (
        db.query(CafeLanguageSettings.cafe_id, CafeLanguageSettings.time_zone)
        .filter(CafeLanguageSettings.cafe_id.in_(ids))
        .all()
    )
    tz_by_cafe = {cid: (tz or DEFAULT_TIME_ZONE) for cid, tz in tz_rows}
    cafes_by_tz: dict[str, list[str]] = {}
    for cid in ids:
        cafes_by_tz.setdefault(tz_by_cafe.get(cid, DEFAULT_TIME_ZONE), []).append(cid)

    reservation_cutoffs = [
        and_(
            Reservation.cafe_id.in_(cids),
            Reservation.date < cafe_now(zone(tz_name)).date().isoformat(),
        )
        for tz_name, cids in cafes_by_tz.items()
    ]

    q = union(
        select(Order.cafe_id.label("cafe_id")).where(
            Order.client_id == client_id,
            Order.cafe_id.in_(ids),
            Order.status == OrderStatus.completed,
        ),
        select(Reservation.cafe_id.label("cafe_id")).where(
            Reservation.client_id == client_id,
            Reservation.status == ReservationStatus.confirmed,
            or_(*reservation_cutoffs) if reservation_cutoffs else False,
        ),
        select(LoyaltyTransaction.cafe_id.label("cafe_id")).where(
            LoyaltyTransaction.client_id == client_id,
            LoyaltyTransaction.cafe_id.in_(ids),
            LoyaltyTransaction.kind.in_(ELIGIBLE_LOYALTY_KINDS),
        ),
    )
    return {row[0] for row in db.execute(q).all() if row[0]}
