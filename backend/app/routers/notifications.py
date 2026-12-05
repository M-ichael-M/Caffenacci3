from __future__ import annotations

from datetime import timedelta

from fastapi import APIRouter, Depends
from sqlalchemy import func
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.employee_access import get_current_cafe_id
from app.core.time import utcnow
from app.models.order import Order, OrderStatus
from app.models.reservation import Reservation, ReservationStatus

router = APIRouter(prefix="/notifications", tags=["notifications"])

RECENT = timedelta(hours=24)
LIMIT = 50


@router.get("/poll", summary="Nowe zamówienia i rezerwacje (polling panelu; właściciel/pracownik)")
def poll(cafe_id: str = Depends(get_current_cafe_id), db: Session = Depends(get_db)):
    orders = (
        db.query(Order.id, Order.client_nick)
        .filter(Order.cafe_id == cafe_id, Order.status == OrderStatus.pending)
        .order_by(Order.created_at.desc()).limit(LIMIT).all()
    )
    pending_res = db.query(func.count(Reservation.id)).filter(
        Reservation.cafe_id == cafe_id, Reservation.status == ReservationStatus.pending).scalar() or 0
    recent_res = (
        db.query(Reservation.id, Reservation.guest_name)
        .filter(
            Reservation.cafe_id == cafe_id, Reservation.created_by_owner.is_(False),
            Reservation.status != ReservationStatus.cancelled,
            Reservation.created_at >= utcnow() - RECENT,
        )
        .order_by(Reservation.created_at.desc()).limit(LIMIT).all()
    )
    pending_orders = db.query(func.count(Order.id)).filter(
        Order.cafe_id == cafe_id, Order.status == OrderStatus.pending).scalar() or 0
    return {
        "pending_orders": pending_orders,
        "pending_reservations": pending_res,
        "items": (
            [{"kind": "order", "id": i, "title": n} for i, n in orders]
            + [{"kind": "reservation", "id": i, "title": n} for i, n in recent_res]
        ),
    }