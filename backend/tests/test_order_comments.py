from types import SimpleNamespace
from datetime import timedelta

import pytest
from fastapi import BackgroundTasks
from pydantic import ValidationError
from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from app.core.database import Base
from app.core import page_cache
from app.models.cafe import Cafe
from app.models.billing import Subscription
from app.models.site import CafeSite
from app.core.time import utcnow
from app.models.moderation import Block
from app.models.client import Client
from app.models.menu import MenuItem, MenuSection
from app.models.order import Order, OrderItem, OrderSettings
from app.routers import order as routes
from app.schemas.order import ClientOrderIn, OrderOut


def test_order_comment_is_optional_and_limited():
    data = {"date": "2030-01-01", "start_time": "12:00",
            "items": [{"menu_item_id": "item", "name": "Coffee", "price": 10, "quantity": 1}]}
    assert ClientOrderIn(**data).comment is None
    assert ClientOrderIn(**data, comment="x" * 1000).comment == "x" * 1000
    with pytest.raises(ValidationError):
        ClientOrderIn(**data, comment="x" * 1001)


@pytest.mark.parametrize(("comment", "expected"), [("  Bez cukru  ", "Bez cukru"), ("   ", None), (None, None)])
def test_order_comment_persists(monkeypatch, comment, expected):
    engine = create_engine("sqlite://")
    monkeypatch.setattr(page_cache, "engine", engine)
    Base.metadata.create_all(engine, tables=[
        Cafe.__table__, Client.__table__, MenuSection.__table__, MenuItem.__table__,
        OrderSettings.__table__, Order.__table__, OrderItem.__table__,
        Subscription.__table__, CafeSite.__table__, Block.__table__,
    ])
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
        db.add_all([CafeSite(cafe_id=cafe.id, is_published=True),
                    Subscription(cafe_id=cafe.id, kind="promo", period_start=utcnow(),
                                 period_end=utcnow() + timedelta(days=1))])
        section = MenuSection(cafe_id=cafe.id, name="Coffee")
        db.add_all([section, OrderSettings(cafe_id=cafe.id, enabled=True)])
        db.flush()
        item = MenuItem(section_id=section.id, name="Espresso", price=10)
        db.add(item)
        db.commit()
        payload = ClientOrderIn(date="2030-01-01", start_time="12:00", comment=comment,
                                items=[{"menu_item_id": item.id, "name": item.name, "price": 10, "quantity": 1}])
        order = routes.create_order_as_client(cafe.id, payload, BackgroundTasks(), client, db)
        order_id = order.id
        db.expire_all()
        saved = db.get(Order, order_id)
        assert OrderOut.model_validate(saved).comment == expected
    engine.dispose()
