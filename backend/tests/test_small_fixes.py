from datetime import date
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from pydantic import ValidationError
from fastapi import HTTPException, Response
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.core import hour_exception_cleanup as cleanup
from app.core.analytics import classify_source
from app.core.security import hash_password, verify_password
from app.core.validators import validate_password
from app.schemas.cafe_profile import SocialLinkIn
from app.routers import auth, client_auth
from app.schemas.cafe import LoginIn
from app.schemas.client import ClientLoginIn
from app.core.database import Base
from app.models import (  # noqa: F401 - register related models
    analytics, billing, cafe, cafe_profile, client, email_challenge, gallery,
    loyalty, menu, news, order, promo, reservation, review, site, slug_history, translation,
)
from app.models.cafe_profile import CafeProfile, ProfileHourException


def test_bcrypt_uses_utf8_byte_limit():
    password = "ą" * 36
    hashed = hash_password(password)
    assert verify_password(password, hashed)
    assert not verify_password(password + "a", hashed)
    assert not verify_password("a" * 73, hashed)
    assert not verify_password("password", "invalid hash")
    assert validate_password(password) == password
    with pytest.raises(ValueError, match="72 bajty"):
        validate_password(password + "a")


def test_logins_reject_oversized_password_without_server_error(monkeypatch):
    monkeypatch.setattr(auth, "check_limit", lambda *args: None)
    monkeypatch.setattr(client_auth, "check_limit", lambda *args: None)
    db = MagicMock()
    db.query.return_value.filter.return_value.first.return_value = SimpleNamespace(
        password_hash=hash_password("Secret#123"),
    )
    body = {"email": "owner@example.com", "password": "ą" * 37}
    with pytest.raises(HTTPException) as owner_error:
        auth.login(LoginIn(**body), Response(), MagicMock(), db)
    with pytest.raises(HTTPException) as client_error:
        client_auth.login(ClientLoginIn(**body), MagicMock(), db)
    assert owner_error.value.status_code == client_error.value.status_code == 401


@pytest.mark.parametrize(("url", "category"), [
    ("https://microsoft.com", "other"),
    ("https://t.co/abc", "social"),
    ("https://www.facebook.com/profile", "social"),
    ("https://facebook.com.evil.example", "other"),
    ("https://notx.com", "other"),
    ("https://www.google.co.uk/search", "search"),
    ("https://google.com.evil.example", "other"),
    ("https://www.bing.com", "search"),
    ("https://[invalid", "other"),
])
def test_referrer_domain_boundaries(url, category):
    assert classify_source(None, url) == category


def test_social_link_normalization():
    assert SocialLinkIn(platform="instagram", url=" instagram.com/cafe ").url == "https://instagram.com/cafe"
    with pytest.raises(ValidationError):
        SocialLinkIn(platform="instagram", url="instagram.com.evil.example/cafe")


def test_exception_cleanup_uses_local_week(monkeypatch):
    assert cleanup.week_start(date(2026, 12, 27)) == date(2026, 12, 21)
    assert cleanup.week_start(date(2026, 12, 28)) == date(2026, 12, 28)
    old = SimpleNamespace(date="2026-12-27")
    current = SimpleNamespace(date="2026-12-28")
    db = MagicMock()
    db.query.return_value.join.return_value.filter.return_value.all.return_value = [
        (old, "warsaw"), (current, "warsaw"), (old, "other"),
    ]
    monkeypatch.setattr(cleanup, "SessionLocal", lambda: db)
    monkeypatch.setattr(cleanup, "cafe_tz_names", lambda ids, session: {"warsaw": "UTC", "other": "UTC"})
    monkeypatch.setattr(cleanup, "zone", lambda tz: tz)
    monkeypatch.setattr(cleanup, "cafe_today", lambda tz: date(2026, 12, 28))
    invalidate = MagicMock()
    monkeypatch.setattr("app.core.page_cache.invalidate_cafe", invalidate)
    cleanup.run_hour_exception_cleanup()
    assert db.delete.call_count == 2
    assert all(call.args[0] is old for call in db.delete.call_args_list)
    db.commit.assert_called_once()
    assert invalidate.call_count == 2
    db.close.assert_called_once()


def test_cleanup_removes_persisted_old_exceptions(monkeypatch):
    engine = create_engine("sqlite://")
    Base.metadata.create_all(engine)
    session = sessionmaker(bind=engine)
    with session() as db:
        profile = CafeProfile(cafe_id="test-cafe")
        db.add(profile)
        db.flush()
        db.add_all(ProfileHourException(profile_id=profile.id, date=day, is_closed=True)
                   for day in ("2026-12-27", "2026-12-28", "2027-01-03"))
        db.commit()
    monkeypatch.setattr(cleanup, "SessionLocal", session)
    monkeypatch.setattr(cleanup, "cafe_today", lambda tz: date(2026, 12, 28))
    monkeypatch.setattr("app.core.page_cache.invalidate_cafe", lambda *a, **kw: None)
    cleanup.run_hour_exception_cleanup()
    with session() as db:
        assert sorted(row.date for row in db.query(ProfileHourException)) == ["2026-12-28", "2027-01-03"]
    engine.dispose()
