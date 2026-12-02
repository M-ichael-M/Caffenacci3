"""Przypomnienia mailowe: zamówienia (15 min przed odbiorem) i rezerwacje (1 h przed terminem)."""
from __future__ import annotations

import logging
from datetime import datetime, timedelta, timezone

from sqlalchemy import update
from sqlalchemy.orm import Session, selectinload

from app.core import customer_mail as cm
from app.core.cafe_time import cafe_datetime, cafe_tz_names, zone
from app.core.database import SessionLocal
from app.core.time import utcnow
from app.models.cafe import Cafe
from app.models.client import Client
from app.models.order import Order, OrderStatus
from app.models.reservation import Reservation, ReservationStatus

log = logging.getLogger(__name__)

ORDER_LEAD, ORDER_MIN_NOTICE = timedelta(minutes=15), timedelta(minutes=30)
RES_LEAD, RES_MIN_NOTICE = timedelta(hours=1), timedelta(hours=1)


def _date_range(now: datetime) -> tuple[str, str]:
    # strefy kawiarni: UTC-12..UTC+14 → lokalna data mieści się w [wczoraj, jutro] UTC
    return ((now.date() - timedelta(days=1)).isoformat(), (now.date() + timedelta(days=1)).isoformat())


def _cafes(db: Session, ids) -> dict[str, Cafe]:
    return {c.id: c for c in db.query(Cafe).filter(Cafe.id.in_(list(ids))).all()} if ids else {}


def _due_orders(db: Session, now: datetime):
    lo, hi = _date_range(now)
    rows = (
        db.query(Order).options(selectinload(Order.items))
        .filter(Order.status == OrderStatus.pending, Order.reminder_sent_at.is_(None),
                Order.client_id.isnot(None), Order.date >= lo, Order.date <= hi)
        .all()
    )
    if not rows:
        return []
    tzs = cafe_tz_names({o.cafe_id for o in rows}, db)
    cafes = _cafes(db, {o.cafe_id for o in rows})
    cids = {o.client_id for o in rows}
    emails = dict(db.query(Client.id, Client.email).filter(Client.id.in_(cids)).all())

    out = []
    for o in rows:
        start = cafe_datetime(o.date, o.start_time, zone(tzs[o.cafe_id]))
        if not (start - ORDER_LEAD <= now < start):
            continue
        created = o.created_at.replace(tzinfo=timezone.utc)
        mail = None
        # zamówienie złożone mniej niż 30 min przed odbiorem: bez przypomnienia
        if start - created >= ORDER_MIN_NOTICE and emails.get(o.client_id) and cafes.get(o.cafe_id):
            mail = cm.order_reminder(o, cafes[o.cafe_id], emails[o.client_id])
        out.append((Order, o.id, mail))
    return out


def _due_reservations(db: Session, now: datetime):
    lo, hi = _date_range(now)
    rows = (
        db.query(Reservation).options(selectinload(Reservation.table))
        .filter(Reservation.status == ReservationStatus.confirmed, Reservation.reminder_sent_at.is_(None),
                Reservation.client_id.isnot(None), Reservation.date >= lo, Reservation.date <= hi)
        .all()
    )
    if not rows:
        return []
    tzs = cafe_tz_names({r.cafe_id for r in rows}, db)
    cafes = _cafes(db, {r.cafe_id for r in rows})

    out = []
    for r in rows:
        start = cafe_datetime(r.date, r.start_time, zone(tzs[r.cafe_id]))
        if not (start - RES_LEAD <= now < start):
            continue
        created = r.created_at.replace(tzinfo=timezone.utc)
        mail = None
        if start - created >= RES_MIN_NOTICE and r.guest_email and cafes.get(r.cafe_id):
            mail = cm.reservation_reminder(r, cafes[r.cafe_id], r.guest_email)
        out.append((Reservation, r.id, mail))
    return out


def _claim(db: Session, model, row_id: str) -> bool:
    """Atomowo oznacza wiersz jako obsłużony — tylko jeden worker wygra."""
    res = db.execute(
        update(model).where(model.id == row_id, model.reminder_sent_at.is_(None))
        .values(reminder_sent_at=utcnow()).execution_options(synchronize_session=False)
    )
    db.commit()
    return res.rowcount == 1


def run_reminder_job() -> int:
    db = SessionLocal()
    sent = 0
    try:
        now = datetime.now(timezone.utc)
        # Najpierw budujemy wszystkie maile (przed pierwszym commitem), potem claim + wysyłka.
        jobs = _due_orders(db, now) + _due_reservations(db, now)
        for model, row_id, mail in jobs:
            if _claim(db, model, row_id) and mail:
                cm.send(mail)
                sent += 1
    except Exception:
        log.exception("Reminder job failed")
        db.rollback()
    finally:
        db.close()
    return sent