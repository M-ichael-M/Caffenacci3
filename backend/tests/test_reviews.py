from __future__ import annotations

from datetime import datetime, timedelta, timezone
import uuid

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.core.database import Base, get_db
from app.core.security import create_access_token
from app.models import (  # noqa: F401
    analytics, billing, cafe, cafe_profile, client, email_challenge, gallery,
    loyalty, menu, news, order, promo, reservation, review, site, slug_history,
    translation,
)
from app.models.cafe import Cafe
from app.models.client import Client
from app.models.loyalty import LoyaltyTransaction
from app.models.order import Order, OrderStatus
from app.models.reservation import Reservation, ReservationStatus
from app.models.review import Review
from app.routers import review as review_router


@pytest.fixture()
def reviews_client(tmp_path, monkeypatch):
    engine = create_engine(
        f"sqlite:///{tmp_path / 'reviews_test.db'}",
        connect_args={"check_same_thread": False},
    )
    TestingSession = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    monkeypatch.setattr("app.core.database.SessionLocal", TestingSession)
    Base.metadata.create_all(bind=engine)

    app = FastAPI()
    app.include_router(review_router.router)

    def override_get_db():
        db = TestingSession()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db
    yield TestClient(app), TestingSession


def _make_cafe(db, name: str = "Kawiarnia Test") -> Cafe:
    cid = str(uuid.uuid4())
    cafe = Cafe(
        id=cid,
        owner_name="Owner",
        cafe_name=name,
        slug=f"cafe-{cid[:8]}",
        email=f"owner-{cid[:8]}@example.com",
        phone="123456789",
        country="Polska",
        city="Warszawa",
        street="Mokotowska",
        building_number="1",
        postal_code="00-001",
        password_hash="x",
    )
    db.add(cafe)
    return cafe


def _make_client(db, nick: str = "janek") -> Client:
    clid = str(uuid.uuid4())
    c = Client(
        id=clid,
        full_name="Jan Kowalski",
        nick=nick,
        email=f"{nick}-{clid[:8]}@example.com",
        password_hash="x",
        accepted_terms=True,
        accepted_privacy=True,
        loyalty_code=uuid.uuid4().hex[:8].upper(),
    )
    db.add(c)
    return c


def _cafe_headers(cafe: Cafe) -> dict[str, str]:
    token = create_access_token({"sub": cafe.id})
    return {"Authorization": f"Bearer {token}"}


def _client_headers(c: Client) -> dict[str, str]:
    token = create_access_token({"sub": c.id, "role": "client"})
    return {"Authorization": f"Bearer {token}"}


def test_verified_visit_across_order_reservation_and_loyalty(reviews_client):
    client, Session = reviews_client
    with Session() as db:
        cafe = _make_cafe(db)
        c_none = _make_client(db, "bez_wizyty")
        c_order = _make_client(db, "zamowil")
        c_res_past = _make_client(db, "byl_rezerwacja")
        c_res_future = _make_client(db, "przyszla_rezerwacja")
        c_loyalty = _make_client(db, "lojalny")

        today = datetime.now(timezone.utc).date()
        yesterday_str = (today - timedelta(days=1)).isoformat()
        tomorrow_str = (today + timedelta(days=1)).isoformat()

        # Pending order does NOT verify visit
        db.add(Order(
            cafe_id=cafe.id, client_nick=c_none.nick, client_id=c_none.id,
            date=yesterday_str, start_time="10:00", total_value=20.0,
            status=OrderStatus.pending,
        ))
        # Completed order verifies visit
        db.add(Order(
            cafe_id=cafe.id, client_nick=c_order.nick, client_id=c_order.id,
            date=yesterday_str, start_time="11:00", total_value=25.0,
            status=OrderStatus.completed,
        ))
        # Past confirmed reservation verifies visit
        db.add(Reservation(
            cafe_id=cafe.id, date=yesterday_str, start_time="12:00",
            guests=2, guest_name="Jan", client_id=c_res_past.id,
            status=ReservationStatus.confirmed,
        ))
        # Future confirmed reservation does NOT verify visit yet
        db.add(Reservation(
            cafe_id=cafe.id, date=tomorrow_str, start_time="12:00",
            guests=2, guest_name="Jan", client_id=c_res_future.id,
            status=ReservationStatus.confirmed,
        ))
        # Loyalty transaction verifies visit
        db.add(LoyaltyTransaction(
            cafe_id=cafe.id, client_id=c_loyalty.id,
            kind="add_stamp", stamps_delta=1,
        ))

        for c in (c_none, c_order, c_res_past, c_res_future, c_loyalty):
            db.add(Review(
                cafe_id=cafe.id, nick=c.nick, rating=5,
                comment=f"Opinia {c.nick}", client_id=c.id,
            ))
        # Legacy anonymous review without client_id
        db.add(Review(cafe_id=cafe.id, nick="anonim", rating=4, comment="Ok", client_id=None))
        db.commit()
        cafe_id = cafe.id
        c_order_obj = c_order
        c_none_obj = c_none
        cafe_hdr = _cafe_headers(cafe)
        c_order_hdr = _client_headers(c_order_obj)
        c_none_hdr = _client_headers(c_none_obj)

    pub = client.get(f"/reviews/public/{cafe_id}")
    assert pub.status_code == 200
    by_nick = {r["nick"]: r for r in pub.json()["reviews"]}
    assert by_nick["bez_wizyty"]["verified_visit"] is False
    assert by_nick["przyszla_rezerwacja"]["verified_visit"] is False
    assert by_nick["anonim"]["verified_visit"] is False
    assert by_nick["zamowil"]["verified_visit"] is True
    assert by_nick["byl_rezerwacja"]["verified_visit"] is True
    assert by_nick["lojalny"]["verified_visit"] is True

    # Owner list also includes verified_visit
    owner_res = client.get("/reviews", headers=cafe_hdr)
    assert owner_res.status_code == 200
    owner_by_nick = {r["nick"]: r for r in owner_res.json()["reviews"]}
    assert owner_by_nick["zamowil"]["verified_visit"] is True
    assert owner_by_nick["bez_wizyty"]["verified_visit"] is False

    # Client's own review & /client/mine
    mine_one = client.get(f"/reviews/client/{cafe_id}/mine", headers=c_order_hdr)
    assert mine_one.status_code == 200
    assert mine_one.json()["verified_visit"] is True

    mine_all = client.get("/reviews/client/mine", headers=c_none_hdr)
    assert mine_all.status_code == 200
    assert mine_all.json()["reviews"][0]["verified_visit"] is False


def test_owner_reply_create_edit_delete_and_auth(reviews_client):
    client, Session = reviews_client
    with Session() as db:
        cafe1 = _make_cafe(db, "Kawiarnia 1")
        cafe2 = _make_cafe(db, "Kawiarnia 2")
        guest = _make_client(db, "gosia")
        db.add(Order(
            cafe_id=cafe1.id, client_nick=guest.nick, client_id=guest.id,
            date="2026-01-01", start_time="10:00", total_value=15.0,
            status=OrderStatus.completed,
        ))
        rev = Review(
            cafe_id=cafe1.id, nick=guest.nick, rating=5,
            comment="Świetna kawa!", client_id=guest.id,
        )
        db.add(rev)
        db.commit()
        rev_id = rev.id
        cafe1_id = cafe1.id
        hdr1 = _cafe_headers(cafe1)
        hdr2 = _cafe_headers(cafe2)
        guest_hdr = _client_headers(guest)

    # Whitespace-only reply rejected
    empty_res = client.put(f"/reviews/{rev_id}/reply", json={"reply": "   "}, headers=hdr1)
    assert empty_res.status_code == 422

    # Other owner cannot reply
    forbidden_res = client.put(f"/reviews/{rev_id}/reply", json={"reply": "Hej"}, headers=hdr2)
    assert forbidden_res.status_code == 403

    # Owner creates reply
    create_res = client.put(
        f"/reviews/{rev_id}/reply",
        json={"reply": "  Dziękujemy za wizytę!  "},
        headers=hdr1,
    )
    assert create_res.status_code == 200
    body = create_res.json()
    assert body["owner_reply"] == "Dziękujemy za wizytę!"
    assert body["owner_reply_at"] is not None
    assert body["verified_visit"] is True

    # Visible in public list and client/mine
    pub_res = client.get(f"/reviews/public/{cafe1_id}")
    assert pub_res.status_code == 200
    assert pub_res.json()["reviews"][0]["owner_reply"] == "Dziękujemy za wizytę!"

    mine_res = client.get("/reviews/client/mine", headers=guest_hdr)
    assert mine_res.status_code == 200
    assert mine_res.json()["reviews"][0]["owner_reply"] == "Dziękujemy za wizytę!"

    # Owner edits reply
    edit_res = client.put(
        f"/reviews/{rev_id}/reply",
        json={"reply": "Zapraszamy ponownie!"},
        headers=hdr1,
    )
    assert edit_res.status_code == 200
    assert edit_res.json()["owner_reply"] == "Zapraszamy ponownie!"

    # Other owner cannot delete reply
    del_forbidden = client.delete(f"/reviews/{rev_id}/reply", headers=hdr2)
    assert del_forbidden.status_code == 403

    # Owner deletes reply
    del_res = client.delete(f"/reviews/{rev_id}/reply", headers=hdr1)
    assert del_res.status_code == 204

    after_del = client.get(f"/reviews/public/{cafe1_id}")
    assert after_del.json()["reviews"][0]["owner_reply"] is None
    assert after_del.json()["reviews"][0]["owner_reply_at"] is None
