from __future__ import annotations

from datetime import datetime, timezone
import uuid

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.core.auth import get_current_cafe, is_valid_preview_token
from app.core.config import Settings, settings
from app.core.database import Base, get_db
from app.core.security import create_access_token, decode_access_token, hash_password
from app.models import (  # noqa: F401
    analytics, billing, cafe, cafe_profile, client, email_challenge, gallery,
    loyalty, menu, news, order, promo, reservation, review, site, slug_history,
    translation,
)
from app.models.cafe import Cafe
from app.models.cafe_profile import CafeProfile, ProfileEmployee
from app.routers import (
    analytics as analytics_router,
    auth as auth_router,
    billing as billing_router,
    cafe_account as cafe_account_router,
    cafe_profile as cafe_profile_router,
    employee_auth as employee_auth_router,
    loyalty as loyalty_router,
    me as me_router,
    menu as menu_router,
    news as news_router,
    order as order_router,
    reservation as reservation_router,
    review as review_router,
    site as site_router,
    translation as translation_router,
)


@pytest.fixture()
def auth_env(tmp_path, monkeypatch):
    engine = create_engine(
        f"sqlite:///{tmp_path / 'preview_auth_test.db'}",
        connect_args={"check_same_thread": False},
    )
    TestingSession = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    monkeypatch.setattr("app.core.database.SessionLocal", TestingSession)
    Base.metadata.create_all(bind=engine)

    app = FastAPI()
    for router_mod in (
        auth_router, me_router, site_router, translation_router,
        menu_router, loyalty_router, order_router, reservation_router,
        cafe_profile_router, billing_router, news_router, review_router,
        analytics_router, cafe_account_router, employee_auth_router,
    ):
        app.include_router(router_mod.router)

    def override_get_db():
        db = TestingSession()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db

    with TestingSession() as db:
        cafe_row = Cafe(
            id=str(uuid.uuid4()),
            owner_name="Owner",
            email="owner@example.com",
            password_hash=hash_password("Secret#123"),
            phone="+48500100200",
            cafe_name="Test Cafe",
            city="Warszawa",
            street="Mokotowska",
            building_number="1",
            postal_code="00-001",
            country="PL",
            slug="test-cafe-warszawa",
        )
        db.add(cafe_row)
        db.flush()

        profile = CafeProfile(id=str(uuid.uuid4()), cafe_id=cafe_row.id)
        db.add(profile)
        db.flush()

        emp = ProfileEmployee(
            id=str(uuid.uuid4()),
            profile_id=profile.id,
            full_name="Barista",
            role="Barista",
            access_enabled=True,
            access_granted_at=datetime.now(timezone.utc).replace(tzinfo=None),
        )
        db.add(emp)
        db.commit()

        cafe_id = cafe_row.id
        emp_id = emp.id

    with TestClient(app) as tc:
        yield tc, cafe_id, emp_id

    engine.dispose()


def test_login_refresh_logout_manage_preview_cookie(auth_env):
    tc, cafe_id, _ = auth_env
    # Login sets HttpOnly preview cookie with role=preview and no email
    res = tc.post("/auth/login", json={"email": "owner@example.com", "password": "Secret#123"})
    assert res.status_code == 200
    cookie_val = tc.cookies.get(settings.PREVIEW_COOKIE_NAME)
    assert cookie_val
    set_cookie_hdr = res.headers.get("set-cookie", "").lower()
    assert "httponly" in set_cookie_hdr

    payload = decode_access_token(cookie_val)
    assert payload is not None
    assert payload["sub"] == cafe_id
    assert payload["role"] == "preview"
    assert "email" not in payload
    remaining = payload["exp"] - datetime.now(timezone.utc).timestamp()
    assert 0 < remaining <= settings.ACCESS_TOKEN_EXPIRE_MINUTES * 60 + 5

    # Preview works while logged in (unpublished cafe)
    assert tc.get(f"/site/preview/{cafe_id}").status_code == 200

    # Refresh re-issues cookie
    owner_token = res.json()["access_token"]
    ref = tc.post("/auth/refresh", headers={"Authorization": f"Bearer {owner_token}"})
    assert ref.status_code == 200
    assert settings.PREVIEW_COOKIE_NAME in ref.headers.get("set-cookie", "")

    # Logout clears cookie and preview immediately returns 404
    out = tc.post("/auth/logout")
    assert out.status_code == 200
    assert tc.get(f"/site/preview/{cafe_id}").status_code == 404


def test_preview_session_endpoint_sets_cookie_without_returning_token(auth_env):
    tc, cafe_id, _ = auth_env
    owner_token = create_access_token({"sub": cafe_id, "email": "owner@example.com"})

    res = tc.post("/site/preview-session", headers={"Authorization": f"Bearer {owner_token}"})
    assert res.status_code == 200
    assert res.json() == {"ok": True}
    cookie_val = tc.cookies.get(settings.PREVIEW_COOKIE_NAME)
    assert is_valid_preview_token(cookie_val, cafe_id) is True
    assert tc.get(f"/site/preview/{cafe_id}").status_code == 200


def test_preview_token_rejected_by_owner_and_shared_endpoints(auth_env):
    tc, cafe_id, _ = auth_env
    preview_token = create_access_token({"sub": cafe_id, "role": "preview"}, expires_minutes=15)
    headers = {"Authorization": f"Bearer {preview_token}"}

    # Owner-only endpoints + refresh
    for method, path in (
        ("GET", "/me"),
        ("POST", "/auth/refresh"),
        ("GET", "/site/settings"),
        ("POST", "/site/preview-session"),
        ("GET", "/profile"),
        ("GET", "/billing/status"),
        ("GET", "/news/settings"),
        ("GET", "/reviews"),
        ("GET", "/analytics/summary"),
        ("GET", "/cafe-account/delete/info"),
        ("GET", "/i18n/settings"),
        # Shared owner/employee endpoints via get_current_cafe_id
        ("GET", "/menu"),
        ("GET", "/orders"),
        ("GET", "/reservations"),
        ("GET", "/loyalty/settings"),
    ):
        res = tc.request(method, path, headers=headers)
        assert res.status_code == 401, f"{method} {path} returned {res.status_code}"


def test_other_roles_rejected_by_owner_and_shared_endpoints(auth_env):
    tc, cafe_id, emp_id = auth_env
    for bad_token in (
        create_access_token({"sub": cafe_id, "role": "client"}),
        create_access_token({"sub": emp_id, "role": "employee"}),
        create_access_token({"sub": cafe_id, "role": "admin"}),
    ):
        headers = {"Authorization": f"Bearer {bad_token}"}
        assert tc.get("/me", headers=headers).status_code == 401
        assert tc.get("/analytics/summary", headers=headers).status_code == 401
        assert tc.get("/cafe-account/delete/info", headers=headers).status_code == 401
        assert tc.get("/i18n/settings", headers=headers).status_code == 401

    for bad_token in (
        create_access_token({"sub": cafe_id, "role": "client"}),
        create_access_token({"sub": cafe_id, "role": "preview"}),
    ):
        assert tc.get("/menu", headers={"Authorization": f"Bearer {bad_token}"}).status_code == 401

    emp_token = create_access_token({"sub": emp_id, "role": "employee"})
    assert tc.get("/menu", headers={"Authorization": f"Bearer {emp_token}"}).status_code == 200


def test_preview_endpoints_accept_only_preview_cookie_and_ignore_query_token(auth_env):
    tc, cafe_id, emp_id = auth_env
    preview_token = create_access_token({"sub": cafe_id, "role": "preview"}, expires_minutes=15)

    # Query token alone MUST NOT grant access
    assert tc.get(f"/site/preview/{cafe_id}?token={preview_token}").status_code == 404
    assert tc.get(f"/site/preview/{cafe_id}/translations/en?token={preview_token}").status_code == 404

    invalid_tokens = [
        create_access_token({"sub": cafe_id}),  # owner token must NOT work
        create_access_token({"sub": "other-cafe", "role": "preview"}),
        create_access_token({"sub": emp_id, "role": "employee"}),
        create_access_token({"sub": cafe_id, "role": "client"}),
        create_access_token({"sub": cafe_id, "role": "preview"}, expires_minutes=-1),
        "not-a-jwt",
    ]
    for tok in invalid_tokens:
        assert is_valid_preview_token(tok, cafe_id) is False
        tc.cookies.set(settings.PREVIEW_COOKIE_NAME, tok)
        assert tc.get(f"/site/preview/{cafe_id}").status_code == 404
        assert tc.get(f"/site/preview/{cafe_id}/translations/en").status_code == 404

    tc.cookies.set(settings.PREVIEW_COOKIE_NAME, preview_token)
    assert tc.get(f"/site/preview/{cafe_id}").status_code == 200
    assert tc.get(f"/site/preview/{cafe_id}/translations/en").status_code in (200, 404)


def test_preview_cookie_domain_derivation():
    dev = Settings(
        ENV="development",
        PUBLIC_SITE_URL="http://localhost:5174",
        API_PUBLIC_URL="http://localhost:8000",
    )
    assert dev.preview_cookie_domain is None

    prod_same = Settings(
        _env_file=None,
        EMAIL_BACKEND="smtp", SMTP_USER="test", SMTP_PASSWORD="test",
        CORS_ORIGINS="",
        ENV="production",
        SECRET_KEY="x" * 40,
        PUBLIC_SITE_URL="https://caffenacci.com",
        COMPANY_APP_URL="https://panel.caffenacci.com",
        API_PUBLIC_URL="https://api.caffenacci.com",
    )
    assert prod_same.preview_cookie_domain == ".caffenacci.com"

    explicit = Settings(
        _env_file=None,
        EMAIL_BACKEND="smtp", SMTP_USER="test", SMTP_PASSWORD="test",
        CORS_ORIGINS="",
        ENV="production",
        SECRET_KEY="x" * 40,
        PUBLIC_SITE_URL="https://caffenacci.com",
        COMPANY_APP_URL="https://caffenacci.company",
        API_PUBLIC_URL="https://api.caffenacci.com",
        PREVIEW_COOKIE_DOMAIN=".caffenacci.com",
    )
    assert explicit.preview_cookie_domain == ".caffenacci.com"


def test_all_owner_routes_share_single_get_current_cafe():
    assert auth_router.get_current_cafe is get_current_cafe
    assert me_router.get_current_cafe is get_current_cafe
    assert billing_router.get_current_cafe is get_current_cafe
    assert cafe_profile_router.get_current_cafe is get_current_cafe
    assert loyalty_router.get_current_cafe is get_current_cafe
    assert menu_router.get_current_cafe is get_current_cafe
    assert news_router.get_current_cafe is get_current_cafe
    assert order_router.get_current_cafe is get_current_cafe
    assert reservation_router.get_current_cafe is get_current_cafe
    assert review_router.get_current_cafe is get_current_cafe
    assert site_router.get_current_cafe is get_current_cafe
    assert translation_router.get_current_cafe is get_current_cafe
    assert analytics_router.get_current_cafe is get_current_cafe
    assert cafe_account_router.get_current_cafe is get_current_cafe
    assert employee_auth_router.get_current_cafe is get_current_cafe
