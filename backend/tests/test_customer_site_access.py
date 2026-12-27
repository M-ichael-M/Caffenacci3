from datetime import timedelta

import pytest
from fastapi import BackgroundTasks, HTTPException
from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from app.core.database import Base
from app.core import page_cache
from app.core.time import utcnow
from app.models.billing import Subscription
from app.models.cafe import Cafe
from app.models.moderation import Block
from app.models.site import CafeSite
from app.routers import order, reservation


@pytest.mark.parametrize("create", [
    order.create_order_as_client,
    reservation.create_reservation_as_client,
    reservation.create_advanced_reservation_as_client,
])
@pytest.mark.parametrize("state", ["unpublished", "expired", "blocked", "live"])
def test_customer_creation_requires_live_site(create, state, monkeypatch):
    engine = create_engine("sqlite://")
    monkeypatch.setattr(page_cache, "engine", engine)
    Base.metadata.create_all(engine)
    with Session(engine) as db:
        cafe = Cafe(owner_name="Owner", email="owner@example.test", password_hash="hash",
                    phone="123", cafe_name="Cafe", country="PL", city="Warszawa",
                    street="Street", building_number="1", slug="test-cafe")
        db.add(cafe)
        db.flush()
        now = utcnow()
        db.add_all([
            CafeSite(cafe_id=cafe.id, is_published=state != "unpublished"),
            Subscription(cafe_id=cafe.id, kind="promo", period_start=now - timedelta(days=2),
                         period_end=now + timedelta(days=-1 if state == "expired" else 1)),
        ])
        if state == "blocked":
            db.add(Block(kind="publish", target_id=cafe.id, reason="test"))
        db.commit()

        # A live site reaches the existing settings validation, which rejects
        # these requests because no order or reservation settings are enabled.
        with pytest.raises(HTTPException) as exc:
            create(cafe.id, None, BackgroundTasks(), None, db)
        assert exc.value.status_code == (400 if state == "live" else 404)
    engine.dispose()
