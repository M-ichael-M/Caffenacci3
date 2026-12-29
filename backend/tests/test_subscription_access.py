from datetime import timedelta
from types import SimpleNamespace

import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.core import access, page_cache, subscription_reminders
from app.core.time import utcnow
from app.models.billing import Subscription
from app.models.cafe import Cafe
from app.models.moderation import Block
from app.models.site import CafeSite
from app.routers import billing, seo


@pytest.fixture
def session_factory(monkeypatch):
    engine = create_engine("sqlite://")
    monkeypatch.setattr(page_cache, "engine", engine)
    for model in (Cafe, Subscription, CafeSite, Block):
        model.__table__.create(engine)
    yield sessionmaker(bind=engine, autoflush=False)
    engine.dispose()


def add_cafe(db, end, kind="promo", cancelled=False):
    cafe = Cafe(owner_name="Owner", email="owner@example.test", password_hash="x", slug="current",
                phone="1", cafe_name="Cafe", country="Polska", city="Warszawa",
                street="X", building_number="1")
    db.add(cafe)
    db.flush()
    sub = Subscription(cafe_id=cafe.id, kind=kind, period_start=end - timedelta(days=30),
                       period_end=end, cancel_at_period_end=cancelled)
    db.add_all([sub, CafeSite(cafe_id=cafe.id, is_published=True)])
    db.commit()
    return cafe, sub


def test_access_lapse_and_block(session_factory):
    now = utcnow()
    with session_factory() as db:
        cafe, sub = add_cafe(db, now + timedelta(days=1))
        assert access.is_site_live(cafe.id, db)
        sub.period_end = now - timedelta(days=1)
        db.commit()
        assert not access.is_site_live(cafe.id, db)
        assert access.is_site_lapsed(cafe.id, db)
        db.add(Block(kind="publish", target_id=cafe.id, reason="test"))
        db.commit()
        assert not access.is_site_lapsed(cafe.id, db)
        db.delete(db.get(Block, ("publish", cafe.id)))
        sub.period_end = now - timedelta(days=31)
        db.commit()
        assert not access.is_site_lapsed(cafe.id, db)
        sub.kind = "subscription"
        sub.price_minor = 2000
        db.commit()
        assert access.is_site_live(cafe.id, db)
        assert not access.is_site_lapsed(cafe.id, db)
        sub.cancel_at_period_end = True
        sub.period_end = now - timedelta(days=1)
        db.commit()
        assert access.is_site_lapsed(cafe.id, db)


def test_subscribe_preserves_promo_days(session_factory):
    with session_factory() as db:
        cafe, sub = add_cafe(db, utcnow() + timedelta(days=10))
        sub.promo_code = "CAFE30"
        db.commit()
        promo_end = sub.period_end
        result = billing.subscribe(cafe, db)
        assert sub.kind == "subscription"
        assert sub.period_start == promo_end
        assert sub.period_end == promo_end + timedelta(days=billing.SUBSCRIPTION_PERIOD_DAYS)
        assert result.status == "scheduled"
        assert result.promo_code == "CAFE30"
        assert access.is_site_live(cafe.id, db)
        assert billing.get_status(cafe, db).status == "scheduled"
        with pytest.raises(billing.HTTPException):
            billing.subscribe(cafe, db)


def test_scheduled_subscription_starts_at_promo_end(session_factory, monkeypatch):
    now = utcnow()
    promo_end = now + timedelta(days=3)
    monkeypatch.setattr(billing, "utcnow", lambda: now)
    with session_factory() as db:
        cafe, sub = add_cafe(db, promo_end)
        sub.promo_code = "CAFE30"
        db.commit()
        billing.subscribe(cafe, db)
        assert billing.get_status(cafe, db).status == "scheduled"
        now = promo_end
        result = billing.get_status(cafe, db)
        assert result.status == "active"
        assert result.promo_code is None
        assert result.period_start == promo_end
        billing._get_effective_subscription(cafe.id, db, sync=True)
        assert sub.promo_code is None
        now = promo_end + timedelta(days=billing.SUBSCRIPTION_PERIOD_DAYS)
        result = billing.get_status(cafe, db)
        assert result.status == "active"
        assert result.period_start == now


def test_scheduled_subscription_can_disable_and_restore_renewal(session_factory):
    with session_factory() as db:
        cafe, sub = add_cafe(db, utcnow() + timedelta(days=3))
        billing.subscribe(cafe, db)
        result = billing.cancel_subscription(cafe, db)
        assert result.status == "scheduled"
        assert result.cancel_at_period_end
        assert result.next_billing_date is None
        assert billing.resume_subscription(cafe, db).cancel_at_period_end is False


def test_subscribe_after_promo_expiry_starts_immediately(session_factory, monkeypatch):
    now = utcnow()
    monkeypatch.setattr(billing, "utcnow", lambda: now)
    with session_factory() as db:
        cafe, sub = add_cafe(db, now - timedelta(days=1))
        result = billing.subscribe(cafe, db)
        assert result.status == "active"
        assert sub.period_start == now
        assert sub.period_end == now + timedelta(days=billing.SUBSCRIPTION_PERIOD_DAYS)


def test_existing_subscription_uses_new_price_on_renewal(session_factory, monkeypatch):
    now = utcnow()
    monkeypatch.setattr(billing, "utcnow", lambda: now)
    with session_factory() as db:
        cafe, sub = add_cafe(db, now + timedelta(days=1), kind="subscription")
        sub.billing_currency = "EUR"
        sub.price_minor = 500
        db.commit()
        assert billing.get_status(cafe, db).price_minor == 500
        now = sub.period_end
        assert billing.get_status(cafe, db).price_minor == 1500
        assert sub.price_minor == 500
        billing._get_effective_subscription(cafe.id, db, sync=True)
        assert sub.price_minor == 1500


def test_unpriced_trial_can_purchase_without_losing_trial_days(session_factory, monkeypatch):
    now = utcnow()
    monkeypatch.setattr(billing, "utcnow", lambda: now)
    with session_factory() as db:
        cafe, sub = add_cafe(db, now + timedelta(days=5), kind="subscription")
        trial_end = sub.period_end
        assert billing.get_status(cafe, db).kind == "promo"
        assert billing.get_status(cafe, db).status == "active"
        result = billing.subscribe(cafe, db)
        assert result.status == "scheduled"
        assert sub.period_start == trial_end
        assert sub.price_minor is not None
        with pytest.raises(billing.HTTPException):
            billing.subscribe(cafe, db)


def test_unpriced_trial_expires_without_renewal(session_factory, monkeypatch):
    now = utcnow()
    monkeypatch.setattr(billing, "utcnow", lambda: now)
    with session_factory() as db:
        cafe, sub = add_cafe(db, now - timedelta(days=1), kind="subscription")
        assert not access.is_site_live(cafe.id, db)
        assert access.is_site_lapsed(cafe.id, db)
        assert billing.get_status(cafe, db).status == "expired"
        billing._get_effective_subscription(cafe.id, db, sync=True)
        assert sub.period_end < now


def test_reminders_are_sent_once_and_retried_on_failure(session_factory, monkeypatch):
    with session_factory() as db:
        cafe, sub = add_cafe(db, utcnow() + timedelta(days=5))
        sub_id = sub.id
    sent = []

    def send(*args):
        if not sent:
            sent.append("failed")
            raise RuntimeError("SMTP")
        sent.append(args)

    monkeypatch.setattr(subscription_reminders, "SessionLocal", session_factory)
    monkeypatch.setattr(subscription_reminders, "get_email_provider", lambda: SimpleNamespace(send=send))
    assert subscription_reminders.run_subscription_reminder_job() == 0
    assert subscription_reminders.run_subscription_reminder_job() == 1
    assert subscription_reminders.run_subscription_reminder_job() == 0
    with session_factory() as db:
        sub = db.get(Subscription, sub_id)
        sub.period_end = utcnow() + timedelta(hours=12)
        db.commit()
    assert subscription_reminders.run_subscription_reminder_job() == 1
    assert subscription_reminders.run_subscription_reminder_job() == 0


def test_lapsed_response_and_redirect(session_factory, monkeypatch):
    with session_factory() as db:
        cafe, _ = add_cafe(db, utcnow() - timedelta(days=1))
        monkeypatch.setattr(seo, "resolve_slug", lambda slug, session: (cafe, slug == "current"))
        response = seo._serve_cafe("current", None, SimpleNamespace(), db)
        assert response.status_code == 503
        assert response.headers["retry-after"] == "86400"
        assert response.headers["cache-control"] == "no-store"
        assert b"<script" not in response.body
        assert seo._serve_cafe("old", None, SimpleNamespace(), db).status_code == 301
