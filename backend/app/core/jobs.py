from __future__ import annotations

import logging
from datetime import timedelta, timezone

from sqlalchemy import text
from sqlalchemy.orm import Session

from app.core import analytics as analytics_svc
from app.core import customer_mail as cm
from app.core import email_challenges
from app.core.slugs import purge_expired_slugs
from app.core.cafe_time import cafe_datetime, cafe_now, cafe_tz_names, zone
from app.core.database import SessionLocal, engine
from app.core.time import utcnow
from app.models.cafe import Cafe
from app.models.client import Client
from app.models.order import Order, OrderStatus
from app.models.reservation import Reservation, ReservationStatus

log = logging.getLogger(__name__)
_LOCK_ID = 742193610
ORDER_EXPIRATION_DELAY = timedelta(hours=3)


def expire_stale_entries(db: Session) -> tuple[int, int]:
    now = utcnow()
    now_utc = now.replace(tzinfo=timezone.utc)
    # UTC+14 is the maximum, so candidates are dated no later than tomorrow UTC.
    horizon = (now_utc.date() + timedelta(days=1)).isoformat()

    orders = db.query(Order).filter(
        Order.status == OrderStatus.pending,
        Order.date <= horizon
    ).all()

    reservations = db.query(Reservation).filter(
        Reservation.status == ReservationStatus.pending,
        Reservation.date <= horizon
    ).all()

    tzs = cafe_tz_names({x.cafe_id for x in [*orders, *reservations]}, db)

    cafes = {c.id: c for c in db.query(Cafe).filter(Cafe.id.in_(list(tzs))).all()} if tzs else {}
    client_ids = {o.client_id for o in orders if o.client_id}
    emails = (dict(db.query(Client.id, Client.email).filter(Client.id.in_(client_ids)).all())
              if client_ids else {})

    n_orders = n_res = 0
    mails: list[cm.Mail] = []

    for order in orders:
        pickup = cafe_datetime(order.date, order.start_time, zone(tzs[order.cafe_id]))
        if pickup.astimezone(timezone.utc) + ORDER_EXPIRATION_DELAY <= now_utc:
            changed = db.query(Order).filter(
                Order.id == order.id, Order.status == OrderStatus.pending,
            ).update({Order.status: OrderStatus.cancelled, Order.cancelled_by: "system",
                      Order.updated_at: now}, synchronize_session=False)
            if changed != 1:
                continue
            db.refresh(order)
            n_orders += 1
            cafe, to = cafes.get(order.cafe_id), emails.get(order.client_id)
            if cafe and to:
                mails.append(cm.order_cancelled(order, cafe, to, "system"))

    for reservation in reservations:
        tz = zone(tzs[reservation.cafe_id])
        if cafe_datetime(reservation.date, reservation.start_time, tz) <= cafe_now(tz):
            changed = db.query(Reservation).filter(
                Reservation.id == reservation.id, Reservation.status == ReservationStatus.pending,
            ).update({Reservation.status: ReservationStatus.cancelled,
                      Reservation.cancelled_by: "system", Reservation.updated_at: now},
                     synchronize_session=False)
            if changed != 1:
                continue
            db.refresh(reservation)
            n_res += 1
            cafe = cafes.get(reservation.cafe_id)
            if cafe and reservation.client_id and reservation.guest_email:
                mails.append(cm.reservation_cancelled(reservation, cafe, reservation.guest_email, "system"))

    if n_orders or n_res:
        db.commit()
        for m in mails:
            cm.send(m)
    else:
        db.rollback()

    return n_orders, n_res


def run_expiration_job() -> tuple[int, int] | None:
    db = SessionLocal()

    try:
        if engine.dialect.name == "postgresql":
            if not db.execute(
                text("SELECT pg_try_advisory_xact_lock(:id)"),
                {"id": _LOCK_ID}
            ).scalar():
                db.rollback()
                log.info(
                    "Expiration job skipped: advisory lock held by another process"
                )
                return None

        counts = expire_stale_entries(db)

        analytics_svc.purge(db)
        email_challenges.purge_expired(db)
        purge_expired_slugs(db)

        log.info(
            "Expiration job completed: orders=%s reservations=%s",
            *counts
        )

        return counts

    finally:
        db.close()
