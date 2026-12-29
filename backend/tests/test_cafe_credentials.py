import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.core.database import Base, get_db
from app.core.security import create_access_token, hash_password
from app.models.cafe import Cafe
from app.routers import cafe_account


@pytest.fixture
def credentials_env(tmp_path, monkeypatch):
    engine = create_engine(f"sqlite:///{tmp_path / 'credentials.db'}",
                           connect_args={"check_same_thread": False})
    session = sessionmaker(bind=engine)
    monkeypatch.setattr("app.core.database.SessionLocal", session)
    Base.metadata.create_all(bind=engine)
    with session() as db:
        for id_, email in [("owner", "owner@example.com"), ("other", "other@example.com")]:
            db.add(Cafe(id=id_, owner_name="Owner", email=email,
                        password_hash=hash_password("Secret#123"), phone="+48500100200",
                        cafe_name=id_, country="PL", city="Warszawa",
                        street="Testowa", building_number="1"))
        db.commit()
    app = FastAPI()
    app.include_router(cafe_account.router)

    def override_db():
        with session() as db:
            yield db

    app.dependency_overrides[get_db] = override_db
    sent = []
    monkeypatch.setattr(cafe_account, "send_email_change_code_email",
                        lambda email, code, *args: sent.append((email, code)))
    headers = lambda id_: {"Authorization": f"Bearer {create_access_token({'sub': id_})}"}
    with TestClient(app) as client:
        yield client, headers, sent, session
    engine.dispose()


def test_email_change_requires_password_and_bound_code(credentials_env):
    client, headers, sent, session = credentials_env
    request = "/cafe-account/email/request"
    confirm = "/cafe-account/email/confirm"
    body = {"email": "new@example.com", "password": "Secret#123"}
    assert client.post(request, json=body).status_code in (401, 403)
    assert client.post(request, headers=headers("owner"), json={**body, "password": "wrong"}).status_code == 400
    assert client.post(request, headers=headers("owner"), json={**body, "email": "other@example.com"}).status_code == 409
    assert client.post(request, headers=headers("owner"), json=body).status_code == 202
    email, code = sent[-1]
    with session() as db:
        assert db.get(Cafe, "owner").email == "owner@example.com"
    verification = {"email": email, "code": code}
    assert client.post(confirm, headers=headers("other"), json=verification).status_code == 400
    assert client.post(confirm, headers=headers("owner"), json=verification).status_code == 200
    assert client.post(confirm, headers=headers("owner"), json=verification).status_code == 400
    with session() as db:
        assert db.get(Cafe, "owner").email == email


def test_password_change(credentials_env):
    client, headers, _, _ = credentials_env
    path = "/cafe-account/password"
    body = {"current_password": "Secret#123", "new_password": "Different#123"}
    assert client.post(path, headers=headers("owner"), json={**body, "current_password": "wrong"}).status_code == 400
    assert client.post(path, headers=headers("owner"), json={**body, "new_password": "Secret#123"}).status_code == 400
    assert client.post(path, headers=headers("owner"), json={**body, "new_password": "short"}).status_code == 422
    assert client.post(path, headers=headers("owner"), json=body).status_code == 200
    assert client.post(path, headers=headers("owner"), json=body).status_code == 400
