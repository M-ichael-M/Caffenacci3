from fastapi import FastAPI
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from sqlalchemy.pool import StaticPool

import app.models
from app.core.database import Base, get_db
from app.core.security import create_access_token
from app.models.cafe import Cafe
from app.models.client import Client
from app.models.loyalty import LoyaltyTransaction
from app.routers.loyalty import router


def test_history_is_owner_only_and_scoped_to_cafe():
    engine = create_engine("sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool)
    Base.metadata.create_all(engine)
    with Session(engine) as db:
        for cid in ("one", "two"):
            db.add(Cafe(id=cid, owner_name=cid, email=f"{cid}@example.com", password_hash="hash",
                        phone="123", cafe_name=cid, country="Poland", city="Warsaw",
                        street="Street", building_number="1"))
        db.add(Client(id="guest", full_name="Guest", nick="guest", email="guest@example.com",
                      password_hash="hash", loyalty_code="ABCDEFGH"))
        for cid in ("one", "one", "two"):
            db.add(LoyaltyTransaction(cafe_id=cid, client_id="guest", kind="earn_points", points_delta=10))
        db.commit()

    def override_db():
        with Session(engine) as db:
            yield db

    api = FastAPI()
    api.include_router(router)
    api.dependency_overrides[get_db] = override_db
    with TestClient(api) as client:
        def auth(payload):
            return {"Authorization": f"Bearer {create_access_token(payload)}"}

        assert client.get("/loyalty/history").status_code in (401, 403)
        assert client.get("/loyalty/history", headers=auth({"sub": "one", "role": "employee"})).status_code == 401
        response = client.get("/loyalty/history?limit=1&offset=1", headers=auth({"sub": "one"}))
        assert response.status_code == 200
        data = response.json()
        assert data["total"] == 2
        assert len(data["items"]) == 1
        assert data["items"][0]["client_nick"] == "guest"
        assert data["items"][0]["created_at"].endswith("Z")
        assert client.get("/loyalty/history", headers=auth({"sub": "two"})).json()["total"] == 1
        assert client.get("/loyalty/history?limit=101", headers=auth({"sub": "one"})).status_code == 422
    engine.dispose()
