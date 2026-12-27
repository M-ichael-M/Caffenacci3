from __future__ import annotations

from datetime import datetime, timedelta, timezone
import uuid

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.core.database import Base, get_db
from app.models import (  # noqa: F401 - register all tables in Base.metadata
    analytics, billing, cafe, cafe_profile, client, email_challenge, gallery,
    loyalty, menu, news, order, promo, reservation, review, site, slug_history,
    translation,
)
from app.models.billing import Subscription
from app.models.cafe import Cafe
from app.models.cafe_profile import CafeProfile, ProfileWeeklyHours
from app.models.review import Review
from app.models.site import CafeSite
from app.routers import cafe_search


@pytest.fixture()
def search_client(tmp_path):
    engine = create_engine(
        f"sqlite:///{tmp_path / 'search_test.db'}",
        connect_args={"check_same_thread": False},
    )
    TestingSession = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    Base.metadata.create_all(bind=engine)

    app = FastAPI()
    app.include_router(cafe_search.router)

    def override_get_db():
        db = TestingSession()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db
    yield TestClient(app), TestingSession


def _add_cafe(
    db,
    name: str,
    *,
    city: str = "Warszawa",
    country: str = "Polska",
    lat: float | None = None,
    lng: float | None = None,
    location_visible: bool = False,
    ratings: list[int] | None = None,
    open_all_week: bool = False,
    open_days: list[int] | None = None,
) -> Cafe:
    cid = str(uuid.uuid4())
    now = datetime.now(timezone.utc).replace(tzinfo=None)
    cafe = Cafe(
        id=cid,
        owner_name="Owner",
        email=f"{cid}@example.com",
        password_hash="x",
        phone="123456789",
        cafe_name=name,
        slug=cid,
        country=country,
        city=city,
        street="Testowa",
        building_number="1",
        postal_code="00-001",
    )
    db.add(cafe)
    db.add(CafeSite(cafe_id=cid, is_published=True))
    db.add(Subscription(
        cafe_id=cid,
        kind="subscription",
        price_minor=2000,
        period_start=now - timedelta(days=1),
        period_end=now + timedelta(days=30),
        cancel_at_period_end=False,
    ))
    profile = CafeProfile(
        cafe_id=cid,
        latitude=lat,
        longitude=lng,
        location_visible=location_visible,
    )
    db.add(profile)
    db.flush()

    days = list(range(7)) if open_all_week else (open_days or [])
    for d in days:
        db.add(ProfileWeeklyHours(
            profile_id=profile.id,
            day_of_week=d,
            open_time="00:00",
            close_time="23:59",
        ))

    for idx, r in enumerate(ratings or []):
        db.add(Review(cafe_id=cid, nick=f"G{idx}", rating=r))

    return cafe


def test_pagination_beyond_50_and_alphabet_reachability(search_client):
    client, Session = search_client
    with Session() as db:
        for i in range(65):
            # Prefix with letter from A..Z cycling; include Zzz unrated and Zzz Top rated
            _add_cafe(db, f"Cafe {i:03d}")
        _add_cafe(db, "Zzz Unrated")
        _add_cafe(db, "Zebra Top", ratings=[5] * 20)
        db.commit()

    r1 = client.get("/cafes/search").json()
    assert r1["total"] == 67
    assert r1["count"] == 50
    assert r1["has_more"] is True
    # Top-rated cafe starting with 'Z' ranks #1 instead of being buried alphabetically
    assert r1["results"][0]["cafe_name"] == "Zebra Top"

    r2 = client.get("/cafes/search", params={"offset": 50, "limit": 50}).json()
    assert r2["total"] == 67
    assert r2["count"] == 17
    assert r2["has_more"] is False

    all_names = [item["cafe_name"] for item in r1["results"] + r2["results"]]
    assert len(set(all_names)) == 67
    assert "Zzz Unrated" in all_names

    r_past = client.get("/cafes/search", params={"offset": 100}).json()
    assert r_past == {"results": [], "count": 0, "total": 67, "has_more": False}


def test_relevance_ranking_rating_and_review_count(search_client):
    client, Session = search_client
    with Session() as db:
        _add_cafe(db, "One Five-Star", ratings=[5])
        _add_cafe(db, "Proven Great", ratings=[5] * 24 + [4] * 6)   # avg 4.8, 30 reviews
        _add_cafe(db, "Unrated Aaa", ratings=[])
        _add_cafe(db, "Poorly Rated", ratings=[2] * 10)
        db.commit()

    data = client.get("/cafes/search").json()
    names = [r["cafe_name"] for r in data["results"]]
    assert names == [
        "Proven Great",
        "One Five-Star",
        "Unrated Aaa",
        "Poorly Rated",
    ]


def test_relevance_ranking_combines_distance_and_quality(search_client):
    client, Session = search_client
    # Origin: Warsaw center (52.2297, 21.0122)
    with Session() as db:
        # ~0.3 km away, proven good
        _add_cafe(db, "Close Good", lat=52.2320, lng=21.0122, location_visible=True, ratings=[5] * 21 + [4] * 9)
        # ~0.3 km away, unrated
        _add_cafe(db, "Close Unrated", lat=52.2322, lng=21.0122, location_visible=True, ratings=[])
        # ~20 km away, top rated
        _add_cafe(db, "Far Top", lat=52.4090, lng=21.0122, location_visible=True, ratings=[5] * 100)
        # ~30 km away, outside 25 km radius
        _add_cafe(db, "Too Far", lat=52.5000, lng=21.0122, location_visible=True, ratings=[5] * 100)
        db.commit()

    res = client.get("/cafes/search", params={"lat": 52.2297, "lng": 21.0122, "radius_km": 25, "limit": 2}).json()
    assert res["total"] == 3
    assert res["count"] == 2
    assert res["has_more"] is True
    assert [r["cafe_name"] for r in res["results"]] == ["Close Good", "Close Unrated"]

    page2 = client.get(
        "/cafes/search",
        params={"lat": 52.2297, "lng": 21.0122, "radius_km": 25, "limit": 2, "offset": 2},
    ).json()
    assert page2["total"] == 3
    assert page2["count"] == 1
    assert page2["has_more"] is False
    assert [r["cafe_name"] for r in page2["results"]] == ["Far Top"]


def test_text_search_ranks_by_quality_within_same_city(search_client):
    client, Session = search_client
    with Session() as db:
        _add_cafe(db, "Alpha Low", city="Kraków", ratings=[2] * 10)
        _add_cafe(db, "Zeta Best", city="Kraków", ratings=[5] * 25)
        _add_cafe(db, "Mid Cafe", city="Kraków", ratings=[4] * 10)
        _add_cafe(db, "Kraków", city="Gdańsk", ratings=[])  # exact name match
        db.commit()

    data = client.get("/cafes/search", params={"q": "Kraków"}).json()
    assert [r["cafe_name"] for r in data["results"]] == [
        "Kraków",
        "Zeta Best",
        "Mid Cafe",
        "Alpha Low",
    ]


def test_explicit_sort_modes_and_open_now_pagination(search_client):
    client, Session = search_client
    with Session() as db:
        _add_cafe(db, "Bravo", ratings=[4] * 10, open_all_week=True)
        _add_cafe(db, "Alpha", ratings=[5], open_all_week=False)
        _add_cafe(db, "Charlie", ratings=[], open_all_week=True)
        db.commit()

    by_rating = client.get("/cafes/search", params={"sort": "rating"}).json()
    assert [r["cafe_name"] for r in by_rating["results"]] == ["Alpha", "Bravo", "Charlie"]

    by_name = client.get("/cafes/search", params={"sort": "name"}).json()
    assert [r["cafe_name"] for r in by_name["results"]] == ["Alpha", "Bravo", "Charlie"]

    # sort=distance without lat/lng falls back to relevance ranking (not alphabet)
    dist_fallback = client.get("/cafes/search", params={"sort": "distance"}).json()
    assert [r["cafe_name"] for r in dist_fallback["results"]] == ["Bravo", "Alpha", "Charlie"]

    # open_now + pagination
    open_page1 = client.get("/cafes/search", params={"open_now": True, "limit": 1, "offset": 0}).json()
    assert open_page1["total"] == 2
    assert open_page1["has_more"] is True
    assert [r["cafe_name"] for r in open_page1["results"]] == ["Bravo"]

    open_page2 = client.get("/cafes/search", params={"open_now": True, "limit": 1, "offset": 1}).json()
    assert open_page2["total"] == 2
    assert open_page2["has_more"] is False
    assert [r["cafe_name"] for r in open_page2["results"]] == ["Charlie"]


def test_no_1000_candidate_cap_with_open_now_and_chunking(search_client):
    client, Session = search_client
    with Session() as db:
        for i in range(1050):
            _add_cafe(db, f"Cafe {i:04d}", open_all_week=True)
        db.commit()

    # Works both with SQL path and open_now chunked path beyond 999/1000 items
    sql_tail = client.get("/cafes/search", params={"offset": 1020, "limit": 50}).json()
    assert sql_tail["total"] == 1050
    assert sql_tail["count"] == 30
    assert sql_tail["has_more"] is False

    open_tail = client.get("/cafes/search", params={"open_now": True, "offset": 1020, "limit": 50}).json()
    assert open_tail["total"] == 1050
    assert open_tail["count"] == 30
    assert open_tail["has_more"] is False


def test_distance_sort_open_days_and_pagination_validation(search_client):
    client, Session = search_client
    with Session() as db:
        _add_cafe(db, "Far Good", lat=52.30, lng=21.0122, location_visible=True, ratings=[5] * 20, open_days=[5, 6])
        _add_cafe(db, "Near Low", lat=52.23, lng=21.0122, location_visible=True, ratings=[2] * 5, open_days=[5, 6])
        _add_cafe(db, "Weekday Only", lat=52.23, lng=21.0122, location_visible=True, ratings=[5] * 10, open_days=[0, 1])
        db.commit()

    by_dist = client.get(
        "/cafes/search",
        params={"lat": 52.2297, "lng": 21.0122, "open_days": [5, 6], "sort": "distance"},
    ).json()
    assert by_dist["total"] == 2
    assert [r["cafe_name"] for r in by_dist["results"]] == ["Near Low", "Far Good"]

    past = client.get(
        "/cafes/search",
        params={"lat": 52.2297, "lng": 21.0122, "open_days": [5, 6], "offset": 5},
    ).json()
    assert past == {"results": [], "count": 0, "total": 2, "has_more": False}

    assert client.get("/cafes/search", params={"limit": 0}).status_code == 422
    assert client.get("/cafes/search", params={"limit": 101}).status_code == 422
    assert client.get("/cafes/search", params={"offset": -1}).status_code == 422


def test_city_filter_is_exact_for_search_and_map(search_client):
    client, Session = search_client
    with Session() as db:
        _add_cafe(db, "Local", city="Kraków", lat=50.06, lng=19.94, location_visible=True)
        other = _add_cafe(db, "Other", city="Warszawa", lat=52.23, lng=21.01, location_visible=True)
        other.street = "Krakowska"
        _add_cafe(db, "Suburb", city="Kraków Nowy", lat=50.1, lng=19.9, location_visible=True)
        _add_cafe(db, "Abroad", city="Kraków", country="Inny kraj", lat=50.0, lng=19.9, location_visible=True)
        db.commit()

    for endpoint, key in (("/cafes/search", "results"), ("/cafes/map", "cafes")):
        unfiltered = client.get(endpoint, params={"q": "Krak"}).json()[key]
        assert "Other" in {row["cafe_name"] for row in unfiltered}
        filtered = client.get(endpoint, params={"city": " kraków ", "country": "Polska"}).json()[key]
        assert [row["cafe_name"] for row in filtered] == ["Local"]
        combined = client.get(endpoint, params={"city": "Kraków", "country": "Polska", "q": "Other"}).json()[key]
        assert combined == []
        assert client.get(endpoint, params={"city": "x" * 101}).status_code == 422
