from concurrent.futures import ThreadPoolExecutor
from datetime import timedelta
from threading import Barrier

import pytest
from fastapi import BackgroundTasks, HTTPException
from sqlalchemy import create_engine
from sqlalchemy.orm import Session

import app.models
from app.core.database import Base
from app.core.time import utcnow
from app.models.billing import Subscription
from app.models.cafe import Cafe
from app.models.client import Client
from app.models.menu import MenuItem, MenuSection
from app.models.moderation import Block
from app.models.order import Order, OrderItem, OrderSettings, OrderStatus
from app.models.site import CafeSite
from app.routers import order as routes
from app.schemas.order import ClientOrderIn


@pytest.fixture
def setup_orders(tmp_path, monkeypatch):
    engine = create_engine(f"sqlite:///{tmp_path / 'limits.db'}", connect_args={"timeout": 15})
    Base.metadata.create_all(engine)
    monkeypatch.setattr(routes, "is_site_live", lambda *args: True)
    monkeypatch.setattr(routes, "cafe_tz", lambda *args: None)
    monkeypatch.setattr(routes, "cafe_currency", lambda *args: "PLN")
    monkeypatch.setattr(routes, "_validate_order_date", lambda *args: None)
    monkeypatch.setattr(routes, "_validate_order_time", lambda *args: None)
    monkeypatch.setattr(routes.cm, "order_pending", lambda *args: None)
    monkeypatch.setattr(routes.cn, "new_order_mail", lambda *args: None)
    with Session(engine) as db:
        cafe = Cafe(owner_name="Owner", email="cafe@example.com", password_hash="hash",
                    phone="123", cafe_name="Cafe", country="PL", city="Warszawa",
                    street="Street", building_number="1")
        client = Client(full_name="Client", nick="client", email="client@example.com",
                        password_hash="hash", loyalty_code="ABCDEFGH")
        db.add_all([cafe, client])
        db.flush()
        section = MenuSection(cafe_id=cafe.id, name="Coffee")
        db.add_all([section, OrderSettings(cafe_id=cafe.id, enabled=True)])
        db.flush()
        item = MenuItem(section_id=section.id, name="Espresso", price=10)
        db.add(item)
        db.commit()
        ids = cafe.id, client.id, item.id
    yield engine, ids
    engine.dispose()


def submit(engine, ids, quantities):
    cafe_id, client_id, item_id = ids
    payload = ClientOrderIn(date="2030-01-01", start_time="12:00", items=[
        {"menu_item_id": item_id, "name": "Espresso", "price": 10, "quantity": qty}
        for qty in quantities
    ])
    with Session(engine) as db:
        client = db.get(Client, client_id)
        try:
            routes.create_order_as_client(cafe_id, payload, BackgroundTasks(), client, db)
            return 201
        except HTTPException as exc:
            return exc.status_code


def test_total_units_and_active_limit(setup_orders):
    engine, ids = setup_orders
    assert submit(engine, ids, [10, 11]) == 400
    assert submit(engine, ids, [20]) == 201
    assert submit(engine, ids, [1]) == 201
    assert submit(engine, ids, [1]) == 201
    assert submit(engine, ids, [1]) == 409
    with Session(engine) as db:
        db.query(Order).filter(Order.client_id == ids[1]).update({Order.status: OrderStatus.cancelled})
        db.commit()
    assert submit(engine, ids, [1]) == 201


def test_concurrent_submissions_respect_limit(setup_orders):
    engine, ids = setup_orders
    assert submit(engine, ids, [1]) == 201
    assert submit(engine, ids, [1]) == 201
    barrier = Barrier(2, timeout=10)
    def run(_):
        barrier.wait()
        return submit(engine, ids, [1])
    with ThreadPoolExecutor(max_workers=2) as pool:
        assert sorted(pool.map(run, range(2))) == [201, 409]
    with Session(engine) as db:
        assert db.query(Order).filter(Order.client_id == ids[1], Order.status == OrderStatus.pending).count() == 3
