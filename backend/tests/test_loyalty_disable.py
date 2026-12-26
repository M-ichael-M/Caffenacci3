from types import SimpleNamespace

import pytest
from fastapi import HTTPException
from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from app.models.loyalty import ClientLoyalty, LoyaltyReward, LoyaltySettings
from app.routers import loyalty
from app.schemas.loyalty import LoyaltySettingsIn


@pytest.fixture
def db(monkeypatch):
    engine = create_engine('sqlite://')
    for model in (LoyaltySettings, LoyaltyReward, ClientLoyalty):
        model.__table__.create(engine)
    monkeypatch.setattr(loyalty, 'invalidate_cafe', lambda *args, **kwargs: None)
    monkeypatch.setattr(loyalty, 'purge_urls', lambda *args, **kwargs: None)
    with Session(engine) as session:
        session.add_all([
            LoyaltySettings(cafe_id='a', enabled=True, mode='points'),
            LoyaltySettings(cafe_id='b', enabled=True, mode='points'),
            ClientLoyalty(cafe_id='a', client_id='one', points=50, stamps=2),
            ClientLoyalty(cafe_id='b', client_id='one', points=80, stamps=3),
        ])
        session.commit()
        yield session
    engine.dispose()


def test_disable_requires_confirmation_and_only_resets_own_cafe(db):
    cafe = SimpleNamespace(id='a', slug='a')
    payload = LoyaltySettingsIn(enabled=False)
    impact = loyalty.settings_impact(payload, cafe, db)
    assert (impact.clients, impact.total) == (1, 50)
    with pytest.raises(HTTPException) as exc:
        loyalty.save_settings(payload, cafe, db)
    assert exc.value.status_code == 409
    assert db.query(ClientLoyalty).filter_by(cafe_id='a').one().points == 50

    loyalty.save_settings(LoyaltySettingsIn(enabled=False, confirm_disable=True), cafe, db)
    a = db.query(ClientLoyalty).filter_by(cafe_id='a').one()
    b = db.query(ClientLoyalty).filter_by(cafe_id='b').one()
    assert (a.points, a.stamps) == (0, 0)
    assert (b.points, b.stamps) == (80, 3)
    assert not db.query(LoyaltySettings).filter_by(cafe_id='a').one().enabled
