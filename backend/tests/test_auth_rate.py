from concurrent.futures import ThreadPoolExecutor

import pytest
from fastapi import FastAPI, Request
from fastapi.testclient import TestClient
from sqlalchemy import create_engine, update
from sqlalchemy.orm import sessionmaker

from app.core.auth_rate import client_ip, check_limit
from app.core.config import settings
from app.core.database import Base, get_db
from app.models.auth_rate import AuthRateLimit
from app.models.cafe import Cafe
from app.routers import auth, client_auth, employee_auth


@pytest.fixture
def rate_env(tmp_path, monkeypatch):
    engine = create_engine(f"sqlite:///{tmp_path / 'rate.db'}",
                           connect_args={"check_same_thread": False, "timeout": 30})
    Base.metadata.create_all(engine)
    session = sessionmaker(bind=engine)
    monkeypatch.setattr(settings, "TRUSTED_CF_PROXY_NETWORKS", "127.0.0.1/32")
    app = FastAPI()
    for router in (auth.router, client_auth.router, employee_auth.router):
        app.include_router(router)

    def override_db():
        with session() as db:
            yield db

    app.dependency_overrides[get_db] = override_db
    with TestClient(app, client=("127.0.0.1", 5000)) as client:
        yield client, session
    engine.dispose()


def request(peer, headers):
    return Request({"type": "http", "method": "GET", "path": "/",
                    "headers": [(k.lower().encode(), v.encode()) for k, v in headers.items()],
                    "client": (peer, 1234)})


def test_only_trusted_peer_can_supply_cf_ip(monkeypatch):
    monkeypatch.setattr(settings, "TRUSTED_CF_PROXY_NETWORKS", "127.0.0.1/32")
    headers = {"CF-Connecting-IP": "203.0.113.8", "X-Forwarded-For": "1.2.3.4"}
    assert client_ip(request("127.0.0.1", headers)) == "203.0.113.8"
    assert client_ip(request("198.51.100.2", headers)) == "198.51.100.2"
    assert client_ip(request("127.0.0.1", {"CF-Connecting-IP": "invalid",
                                         "X-Forwarded-For": "1.2.3.4"})) == "127.0.0.1"


@pytest.mark.parametrize("path,body", [
    ("/auth/login", {"email": "test@example.com", "password": "wrong"}),
    ("/client-auth/login", {"email": "test@example.com", "password": "wrong"}),
    ("/employee-auth/login", {"cafe_code": "ABCDEFGH", "employee_code": "12345678"}),
])
def test_login_account_limit_survives_ip_rotation(rate_env, path, body):
    client, _ = rate_env
    for i in range(10):
        assert client.post(path, json=body, headers={"CF-Connecting-IP": f"203.0.113.{i+1}"}).status_code == 401
    response = client.post(path, json=body, headers={"CF-Connecting-IP": "198.51.100.10"})
    assert response.status_code == 429
    assert int(response.headers["Retry-After"]) > 0


def test_email_check_ignores_forwarded_for(rate_env):
    client, _ = rate_env
    for i in range(60):
        response = client.get("/auth/email-available", params={"email": f"user{i}@example.com"},
                              headers={"CF-Connecting-IP": "203.0.113.1", "X-Forwarded-For": f"1.2.3.{i}"})
        assert response.status_code == 200
    assert client.get("/client-auth/email-available", params={"email": "other@example.com"},
                      headers={"CF-Connecting-IP": "203.0.113.1"}).status_code == 404
    assert client.get("/auth/email-available", params={"email": "other@example.com"},
                      headers={"CF-Connecting-IP": "203.0.113.1"}).status_code == 429


def test_mail_budget_shared_between_reset_resend_and_registration(rate_env):
    client, _ = rate_env
    headers = {"CF-Connecting-IP": "203.0.113.1"}
    for _ in range(3):
        assert client.post("/auth/password-reset/request", json={"email": "test@example.com"},
                           headers=headers).status_code == 200
    # Missing pending registration returns 404, but still consumes the shared mail budget.
    for _ in range(2):
        assert client.post("/client-auth/register/resend", json={"email": "test@example.com"},
                           headers=headers).status_code == 404
    response = client.post("/client-auth/password-reset/request", json={"email": "test@example.com"},
                           headers=headers)
    assert response.status_code == 429


def test_concurrent_reservations_cannot_exceed_limit(rate_env):
    _, session = rate_env

    def attempt(_):
        from fastapi import HTTPException
        with session() as db:
            try:
                check_limit(db, request("198.51.100.1", {}), "owner_login", "same@example.com")
                return True
            except HTTPException as exc:
                assert exc.status_code == 429
                return False

    with ThreadPoolExecutor(max_workers=8) as pool:
        assert sum(pool.map(attempt, range(24))) == 10


def test_reset_does_not_send_after_limit_and_window_expires(rate_env, monkeypatch):
    client, session = rate_env
    with session() as db:
        db.add(Cafe(owner_name="Owner", email="owner@example.com", password_hash="hash",
                    phone="+48500100200", cafe_name="Cafe", country="PL", city="Warszawa",
                    street="Testowa", building_number="1"))
        db.commit()
    sent = []
    monkeypatch.setattr(auth, "send_password_reset_email", lambda *args: sent.append(args))
    headers = {"CF-Connecting-IP": "203.0.113.1"}
    body = {"email": "owner@example.com"}
    path = "/auth/password-reset/request"
    assert client.post(path, json=body, headers=headers).status_code == 200
    # The existing challenge cooldown prevents duplicate delivery.
    for _ in range(2):
        assert client.post(path, json=body, headers=headers).status_code == 200
    assert client.post(path, json=body, headers=headers).status_code == 429
    assert len(sent) == 1
    with session() as db:
        db.execute(update(AuthRateLimit).values(reset_at=0))
        db.commit()
    assert client.post(path, json=body, headers=headers).status_code == 200
