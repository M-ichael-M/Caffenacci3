import time

import jwt
import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

import app.models
from app.core import database, page_cache, security
from app.core.config import settings
from app.models.cafe import Cafe
from app.models.cafe_profile import CafeProfile, ProfileEmployee
from app.core.time import utcnow
from app.models.client import Client
from app.models.menu import MenuItem, MenuSection
from app.models.order import Order
from app.models.reservation import Reservation
from app.models.review import Review
from app.routers import auth, client_auth, employee_auth, site, order, reservation, review
from app.routers.order import _fill_items
from app.schemas.order import OrderItemIn


@pytest.fixture
def security_env(tmp_path, monkeypatch):
    engine = create_engine(f"sqlite:///{tmp_path / 'security.db'}",
                           connect_args={"check_same_thread": False})
    session = sessionmaker(bind=engine)
    monkeypatch.setattr(database, "SessionLocal", session)
    monkeypatch.setattr(page_cache, "engine", engine)
    database.Base.metadata.create_all(engine)
    with session() as db:
        db.add(Cafe(id="cafe", owner_name="Owner", cafe_name="Cafe",
                    email="owner@example.com", password_hash=security.hash_password("Secret#123"),
                    phone="123", country="PL", city="Warszawa", street="Street", building_number="1"))
        db.add(Client(id="client", full_name="Client", nick="client", email="client@example.com",
                      password_hash=security.hash_password("Secret#123"), loyalty_code="ABCDEFGH"))
        db.commit()
        db.add(MenuSection(id="section", cafe_id="cafe", name="Coffee"))
        db.flush()
        db.add(MenuItem(id="item", section_id="section", name="Espresso", price=12))
        db.commit()
    app = FastAPI()
    for router in (auth.router, client_auth.router, employee_auth.router, site.router,
                   order.router, reservation.router, review.router):
        app.include_router(router)

    def override_db():
        with session() as db:
            yield db

    app.dependency_overrides[database.get_db] = override_db
    with TestClient(app) as client:
        yield client, session
    engine.dispose()


def bearer(token):
    return {"Authorization": f"Bearer {token}"}


def test_owner_logout_revokes_refresh_and_preview(security_env):
    client, _ = security_env
    login = client.post("/auth/login", json={"email": "owner@example.com", "password": "Secret#123"})
    assert login.status_code == 200
    token = login.json()["access_token"]
    preview = client.cookies.get(settings.PREVIEW_COOKIE_NAME)
    refreshed = client.post("/auth/refresh", headers=bearer(token))
    assert refreshed.status_code == 200
    renewed = refreshed.json()["access_token"]
    assert client.post("/auth/logout", headers=bearer(renewed)).status_code == 200
    for old in (token, renewed):
        assert client.post("/auth/refresh", headers=bearer(old)).status_code == 401
    assert security.decode_access_token(preview) is None


def test_client_logout_and_absolute_expiry(security_env):
    client, session = security_env
    login = client.post("/client-auth/login", json={"email": "client@example.com", "password": "Secret#123"})
    assert login.status_code == 200
    token = login.json()["access_token"]
    claims = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
    assert 0 < claims["exp"] - time.time() <= 15 * 60
    with session() as db:
        old = security.create_access_token(
            {"sub": "client", "role": "client", "sst": int(time.time()) - 30 * 86400 - 1}, db=db)
        assert security.decode_access_token(old, db) is None
    renewed = client.post("/client-auth/refresh", headers=bearer(token)).json()["access_token"]
    assert client.post("/client-auth/logout", headers=bearer(renewed)).status_code == 200
    assert client.get("/client-auth/me", headers=bearer(token)).status_code == 401
    assert client.get("/client-auth/email-available").status_code == 404


def test_order_ignores_client_name_and_price(security_env):
    _, session = security_env
    line = OrderItemIn.model_validate({"menu_item_id": "item", "name": "Fake",
                                       "price": -999, "quantity": 2})
    with session() as db:
        order = Order()
        _fill_items(order, [line], "cafe", "PLN", db)
        assert order.items[0].name == "Espresso"
        assert order.items[0].price == 12
        assert order.total_value == 24


def test_other_clients_resources_cannot_be_modified(security_env):
    client, session = security_env
    with session() as db:
        db.add(Order(id="other-order", cafe_id="cafe", client_id="other",
                     client_nick="other", date="2030-01-01", start_time="12:00"))
        db.add(Reservation(id="other-reservation", cafe_id="cafe", client_id="other",
                           date="2030-01-01", start_time="12:00", guests=2, guest_name="Other"))
        db.add(Review(id="other-review", cafe_id="cafe", client_id="other", nick="other", rating=4))
        db.commit()
        token = security.create_access_token({"sub": "client", "role": "client"}, db=db)
    headers = bearer(token)
    assert client.post("/orders/client/other-order/cancel", headers=headers).status_code == 404
    assert client.post("/reservations/client/other-reservation/cancel", headers=headers).status_code == 404
    assert client.patch("/reviews/client/other-review", headers=headers,
                        json={"rating": 5, "comment": "Changed"}).status_code == 403
    assert client.delete("/reviews/client/other-review", headers=headers).status_code == 403


def test_employee_refresh_and_logout(security_env):
    client, session = security_env
    with session() as db:
        db.add(CafeProfile(id="profile", cafe_id="cafe"))
        db.flush()
        db.add(ProfileEmployee(id="employee", profile_id="profile", full_name="Employee",
                               role="Barista", access_enabled=True, access_granted_at=utcnow()))
        db.commit()
        token = security.create_access_token({"sub": "employee", "role": "employee"}, db=db)
    response = client.post("/employee-auth/refresh", headers=bearer(token))
    assert response.status_code == 200
    renewed = response.json()["access_token"]
    assert client.post("/employee-auth/logout", headers=bearer(renewed)).status_code == 200
    assert client.post("/employee-auth/refresh", headers=bearer(token)).status_code == 401


def test_owner_refresh_preserves_absolute_twelve_hour_limit(security_env):
    client, session = security_env
    login = client.post("/auth/login", json={"email": "owner@example.com", "password": "Secret#123"})
    token = login.json()["access_token"]
    claims = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
    renewed = client.post("/auth/refresh", headers=bearer(token)).json()["access_token"]
    renewed_claims = jwt.decode(renewed, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
    assert renewed_claims["sst"] == claims["sst"]
    assert renewed_claims["sid"] == claims["sid"]
    # A signed token with a future exp must still be rejected after the session deadline.
    claims["sst"] = int(time.time()) - 12 * 3600
    claims["exp"] = int(time.time()) + 600
    expired = jwt.encode(claims, settings.SECRET_KEY, algorithm=settings.ALGORITHM)
    assert client.post("/auth/refresh", headers=bearer(expired)).status_code == 401
    with session() as db:
        near_end = security.create_access_token(
            {"sub": "cafe", "sst": int(time.time()) - 12 * 3600 + 30}, db=db)
    near_claims = jwt.decode(near_end, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
    assert near_claims["exp"] == near_claims["sst"] + 12 * 3600
