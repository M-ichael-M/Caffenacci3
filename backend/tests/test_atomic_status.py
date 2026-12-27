from concurrent.futures import ThreadPoolExecutor
from threading import Barrier

import pytest
from fastapi import BackgroundTasks, HTTPException
from sqlalchemy import create_engine, event
from sqlalchemy.orm import Session

import app.models  # register model mappings
from app.core.database import Base
from app.models.client import Client
from app.models.loyalty import ClientLoyalty, LoyaltySettings, LoyaltyTransaction
from app.models.order import Order, OrderStatus
from app.models.reservation import Reservation, ReservationStatus
from app.routers import order, reservation
from app.schemas.order import OrderStatusUpdate
from app.schemas.reservation import ReservationStatusUpdate


@pytest.fixture
def engine(tmp_path):
    db_engine = create_engine(f"sqlite:///{tmp_path / 'race.db'}", connect_args={"timeout": 15})
    Base.metadata.create_all(db_engine)
    yield db_engine
    db_engine.dispose()


def race(engine, table, action):
    barrier = Barrier(2, timeout=10)

    def before_update(conn, cursor, statement, parameters, context, executemany):
        if statement.startswith(f"UPDATE {table} SET"):
            barrier.wait()

    def run():
        with Session(engine) as db:
            try:
                action(db)
                return 200
            except HTTPException as exc:
                return exc.status_code

    event.listen(engine, "before_cursor_execute", before_update)
    try:
        with ThreadPoolExecutor(max_workers=2) as pool:
            return sorted(pool.map(lambda _: run(), range(2)))
    finally:
        event.remove(engine, "before_cursor_execute", before_update)


def test_order_awards_points_once(engine, monkeypatch):
    monkeypatch.setattr(order, "cafe_currency", lambda *args: "PLN")
    with Session(engine) as db:
        db.add(Client(id="client", full_name="Client", nick="client", email="client@example.com",
                      password_hash="hash", loyalty_code="ABCDEFGH"))
        db.add(LoyaltySettings(cafe_id="cafe", enabled=True, mode="points",
                               points_per_amount=2, points_amount_unit=1))
        db.add(Order(id="order", cafe_id="cafe", client_id="client", client_nick="client",
                     date="2030-01-01", start_time="12:00", total_value=10, currency="PLN"))
        db.commit()

    def complete(db):
        order.update_order_status("order", OrderStatusUpdate(status="completed", loyalty_code="ABCDEFGH",
                                                               award_points=True), BackgroundTasks(), "cafe", db)

    assert race(engine, "orders", complete) == [200, 400]
    with Session(engine) as db:
        assert db.get(Order, "order").status == OrderStatus.completed
        assert db.query(ClientLoyalty).one().points == 20
        assert db.query(LoyaltyTransaction).count() == 1


def test_reservation_accept_and_cancel_cannot_both_win(engine):
    with Session(engine) as db:
        db.add(Reservation(id="reservation", cafe_id="cafe", date="2030-01-01", start_time="12:00",
                           guests=2, guest_name="Guest"))
        db.commit()

    def decide(db):
        from threading import current_thread
        status = "confirmed" if current_thread().name.endswith("_0") else "cancelled"
        reservation.update_reservation_status("reservation", ReservationStatusUpdate(status=status),
                                              BackgroundTasks(), "cafe", db)

    assert race(engine, "reservations", decide) == [200, 400]
    with Session(engine) as db:
        assert db.get(Reservation, "reservation").status in (ReservationStatus.confirmed, ReservationStatus.cancelled)


def test_failed_points_award_rolls_back_order_and_new_balance(engine, monkeypatch):
    monkeypatch.setattr(order, "cafe_currency", lambda *args: "PLN")
    monkeypatch.setattr(order, "_apply", lambda *args, **kwargs: False)
    with Session(engine) as db:
        db.add(Client(id="client", full_name="Client", nick="client", email="client@example.com",
                      password_hash="hash", loyalty_code="ABCDEFGH"))
        db.add(LoyaltySettings(cafe_id="cafe", enabled=True, mode="points",
                               points_per_amount=2, points_amount_unit=1))
        db.add(Order(id="order", cafe_id="cafe", client_id="client", client_nick="client",
                     date="2030-01-01", start_time="12:00", total_value=10, currency="PLN"))
        db.commit()
        with pytest.raises(HTTPException):
            order.update_order_status("order", OrderStatusUpdate(status="completed", loyalty_code="ABCDEFGH",
                                                                   award_points=True), BackgroundTasks(), "cafe", db)
        assert db.get(Order, "order").status == OrderStatus.pending
        assert db.query(ClientLoyalty).count() == 0
        assert db.query(LoyaltyTransaction).count() == 0
