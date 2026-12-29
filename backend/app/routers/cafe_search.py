from __future__ import annotations

import math
import re
import threading
import time
from dataclasses import dataclass
from datetime import datetime, timedelta
from typing import Literal

from fastapi import APIRouter, Depends, HTTPException, Query, Request, Response
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy import and_, case, distinct, func, literal, or_, select, text, union
from sqlalchemy.orm import Session, selectinload

from app.core.database import get_db
from app.core.search_sql import norm
from app.core.access import live_cafe_ids
from app.core.cafe_time import zone, cafe_now
from app.core.opening_hours import day_of_week, sessions_for
from app.core.languages import DEFAULT_TIME_ZONE
from app.core.security import decode_access_token
from app.core.images import logo_url
from app.models.cafe import Cafe
from app.models.client import Client
from app.models.cafe_profile import (
    CafeProfile, CafeProfileBadge, ProfileHourException, ProfileWeeklyHours,
)
from app.models.loyalty import LoyaltyTransaction
from app.models.order import Order, OrderSettings, OrderStatus
from app.models.reservation import Reservation, ReservationSettings, ReservationStatus
from app.models.site import CafeSite
from app.models.translation import CafeLanguageSettings
from app.schemas.badges import ALLOWED_BADGE_KEYS
from app.schemas.cafe_search import (
    CafeSearchResultOut, CafeSearchListOut, CafeSearchMetaOut, TodayHoursOut,
    CafeMapPointOut, CafeMapOut,
)

router = APIRouter(prefix="/cafes", tags=["cafe-search"])

DEFAULT_LIMIT = 50
MAX_LIMIT = 100
MAX_RADIUS_KM = 100

# ── Parametry rankingu (Bayesian rating + odległość) ─────────────────────────
PRIOR_RATING = 3.5
PRIOR_WEIGHT = 5.0
DISTANCE_HALF_LIFE_KM = 3.0
QUALITY_WEIGHT_NEAR = 0.45
DISTANCE_WEIGHT_NEAR = 0.55
TEXT_QUALITY_WEIGHT = 0.5

optional_bearer = HTTPBearer(auto_error=False)

_CAFE_TIMEZONES_TTL = 60.0
_cafe_timezones_lock = threading.Lock()
_cafe_timezones_cache: dict[str, object] = {"at": 0.0, "rows": None}


def _cafe_timezones(db: Session) -> tuple[tuple[str, tuple[str, ...]], ...]:
    now = time.monotonic()
    with _cafe_timezones_lock:
        cached = _cafe_timezones_cache["rows"]
        if cached is not None and now - _cafe_timezones_cache["at"] < _CAFE_TIMEZONES_TTL:
            return cached

        timezone_rows = db.query(CafeLanguageSettings.time_zone, Cafe.id).select_from(Cafe).outerjoin(
            CafeLanguageSettings, CafeLanguageSettings.cafe_id == Cafe.id
        ).all()
        cafes_by_timezone: dict[str, list[str]] = {}
        for tz_name, cafe_id in timezone_rows:
            cafes_by_timezone.setdefault(tz_name or DEFAULT_TIME_ZONE, []).append(cafe_id)
        rows = tuple((tz, tuple(cafe_ids)) for tz, cafe_ids in cafes_by_timezone.items())
        _cafe_timezones_cache.update(at=time.monotonic(), rows=rows)
        return rows


def get_optional_client_id(
    credentials: HTTPAuthorizationCredentials | None = Depends(optional_bearer),
    db: Session = Depends(get_db),
) -> str | None:
    """Return a client ID or None; search remains public for all other requests."""

    if not credentials:
        return None
    payload = decode_access_token(credentials.credentials, db)
    if not payload or payload.get("role") != "client":
        return None
    row = db.query(Client.id).filter(Client.id == payload.get("sub")).first()
    return row[0] if row else None


def _visited_subquery(client_id: str, db: Session):
    """Cafes where this client has completed an eligible activity."""
    reservation_cutoffs = [
        and_(Reservation.cafe_id.in_(cafe_ids),
             Reservation.date < cafe_now(zone(tz_name)).date().isoformat())
        for tz_name, cafe_ids in _cafe_timezones(db)
    ]
    return union(
        select(Order.cafe_id.label("cafe_id")).where(
            Order.client_id == client_id, Order.status == OrderStatus.completed),
        select(Reservation.cafe_id.label("cafe_id")).where(
            Reservation.client_id == client_id,
            Reservation.status == ReservationStatus.confirmed,
            or_(*reservation_cutoffs) if reservation_cutoffs else False),
        select(LoyaltyTransaction.cafe_id.label("cafe_id")).where(
            LoyaltyTransaction.client_id == client_id,
            LoyaltyTransaction.kind.in_(("earn_points", "redeem_points", "add_stamp"))),
    ).subquery()


# ── Czas / godziny ──────────────────────────────────────────────────────────

def _today_hours(profile: CafeProfile | None, now: datetime) -> TodayHoursOut | None:
    if not profile:
        return None
    today_str = now.date().isoformat()
    dow = now.weekday()

    exception = next((e for e in profile.hour_exceptions if e.date == today_str), None)
    if exception:
        today = TodayHoursOut(
            is_closed=exception.is_closed or not (exception.open_time and exception.close_time),
            open_time=exception.open_time,
            close_time=exception.close_time,
        )
    else:
        day_plan = next((h for h in profile.weekly_hours if h.day_of_week == dow), None)
        today = TodayHoursOut(
            is_closed=day_plan is None or day_plan.open_time is None or day_plan.close_time is None,
            open_time=day_plan.open_time if day_plan else None,
            close_time=day_plan.close_time if day_plan else None,
        ) if day_plan else None

    def hours(ds: str):
        exc = next((e for e in profile.hour_exceptions if e.date == ds), None)
        if exc:
            return (None, None) if exc.is_closed else (exc.open_time, exc.close_time)
        p = next((h for h in profile.weekly_hours if h.day_of_week == day_of_week(ds)), None)
        return (p.open_time, p.close_time) if p else (None, None)

    cur = now.hour * 60 + now.minute
    if any(a < 0 <= cur < b for a, b in sessions_for(today_str, hours)):
        previous_hours = hours((now.date() - timedelta(days=1)).isoformat())
        return TodayHoursOut(is_closed=False, open_time=previous_hours[0], close_time=previous_hours[1])
    return today


def _is_open_now(profile: CafeProfile | None, now: datetime) -> bool | None:
    if not profile:
        return None
    cur = now.hour * 60 + now.minute

    def hours(ds: str):
        exc = next((e for e in profile.hour_exceptions if e.date == ds), None)
        if exc:
            return (None, None) if exc.is_closed else (exc.open_time, exc.close_time)
        p = next((h for h in profile.weekly_hours if h.day_of_week == day_of_week(ds)), None)
        return (p.open_time, p.close_time) if p else (None, None)

    return any(a <= cur < b for a, b in sessions_for(now.date().isoformat(), hours))


def _open_days(profile: CafeProfile | None) -> list[int]:
    if not profile:
        return []
    return sorted(h.day_of_week for h in profile.weekly_hours if h.open_time and h.close_time)


def _haversine_km(lat1: float, lng1: float, lat2: float, lng2: float) -> float:
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dphi, dl = p2 - p1, math.radians(lng2 - lng1)
    a = math.sin(dphi / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * 6371.0088 * math.asin(min(1.0, math.sqrt(a)))


def _city_filter(city: str, db: Session):
    # Miasto jest filtrem dokładnym, niezależnym od dopasowania tekstowego q.
    if db.get_bind().dialect.name == "postgresql":
        return norm(Cafe.city) == norm(literal(city))
    return func.lower(Cafe.city) == city.lower()


def _logo_url(cafe_id: str, profile: CafeProfile | None) -> str | None:
    return logo_url(cafe_id, profile.logo_path) if profile else None


def _featured_badges(profile: CafeProfile | None) -> list[str]:
    if not profile:
        return []
    return [b.key for b in profile.badges if b.featured][:3]


# ── Meta: kraje + wykryty kraj użytkownika ──────────────────────────────────

@router.get(
    "/meta",
    response_model=CafeSearchMetaOut,
    summary="Kraje dostępne w wyszukiwarce + kraj wykryty po IP (jeśli CDN go podaje)",
)
def search_meta(request: Request, response: Response, db: Session = Depends(get_db)):
    # Odpowiedź zależy od nagłówka CDN → nie może być współdzielona w cache.
    response.headers["Cache-Control"] = "private, max-age=300"
    response.headers["Vary"] = "CF-IPCountry"

    code = (request.headers.get("cf-ipcountry") or "").strip().upper()
    detected = code if re.fullmatch(r"[A-Z]{2}", code) and code not in ("XX", "T1") else None

    rows = (
        db.query(Cafe.country, func.count(Cafe.id))
        .join(CafeSite, CafeSite.cafe_id == Cafe.id)
        .filter(Cafe.id.in_(live_cafe_ids()))
        .group_by(Cafe.country)
        .order_by(func.count(Cafe.id).desc(), Cafe.country)
        .all()
    )
    return CafeSearchMetaOut(countries=[r[0] for r in rows if r[0]], detected_country_code=detected)


# ── Mapa: wszystkie opublikowane kawiarnie z udostępnioną lokalizacją ───────

MAX_MAP_POINTS = 3000


@router.get("/map", response_model=CafeMapOut,
            summary="Punkty kawiarni do wyświetlenia na mapie (tylko z włączoną widocznością lokalizacji)")
def map_cafes(
    q: str | None = Query(None, max_length=200),
    country: str | None = Query(None, max_length=100),
    city: str | None = Query(None, max_length=100),
    db: Session = Depends(get_db),
):
    query = (
        db.query(Cafe, CafeProfile)
        .join(CafeSite, CafeSite.cafe_id == Cafe.id)
        .join(CafeProfile, CafeProfile.cafe_id == Cafe.id)
        .options(selectinload(CafeProfile.weekly_hours), selectinload(CafeProfile.hour_exceptions))
        .filter(
            Cafe.id.in_(live_cafe_ids()), CafeProfile.location_visible.is_(True),
            CafeProfile.latitude.isnot(None), CafeProfile.longitude.isnot(None),
        )
    )
    term = (q or "").strip()
    if term:
        fields = (Cafe.cafe_name, Cafe.city, Cafe.street, Cafe.postal_code)
        if db.get_bind().dialect.name == "postgresql":
            nterm = norm(literal(term))
            query = query.filter(or_(*[
                norm(field).like(func.concat("%", nterm, "%")) for field in fields
            ]))
        else:
            like = f"%{term}%"
            query = query.filter(or_(*[field.ilike(like) for field in fields]))
    if country and country.strip():
        query = query.filter(func.lower(Cafe.country) == country.strip().lower())
    if city and city.strip():
        query = query.filter(_city_filter(city.strip(), db))

    rows = query.order_by(Cafe.cafe_name).limit(MAX_MAP_POINTS).all()
    if not rows:
        return CafeMapOut(cafes=[], count=0)
    tz_map = dict(db.query(CafeLanguageSettings.cafe_id, CafeLanguageSettings.time_zone)
                  .filter(CafeLanguageSettings.cafe_id.in_([c.id for c, _ in rows])).all())
    points: list[CafeMapPointOut] = []
    for cafe, profile in rows:
        now = cafe_now(zone(tz_map.get(cafe.id)))
        today = _today_hours(profile, now)
        points.append(CafeMapPointOut(
            cafe_id=cafe.id, slug=cafe.slug or cafe.id, cafe_name=cafe.cafe_name,
            latitude=profile.latitude, longitude=profile.longitude,
            is_open_now=_is_open_now(profile, now),
            open_time=today.open_time if today and not today.is_closed else None,
            close_time=today.close_time if today and not today.is_closed else None,
            closed_today=bool(today and today.is_closed),
        ))
    return CafeMapOut(cafes=points, count=len(points))


# ── Ranking i paginacja ─────────────────────────────────────────────────────

def _bayesian_rating(review_sum: float, review_count: int) -> float:
    """Wygładzona ocena Bayesa — łączy średnią z liczbą opinii."""
    return (PRIOR_WEIGHT * PRIOR_RATING + review_sum) / (PRIOR_WEIGHT + review_count)


def _quality_score(review_sum: float, review_count: int) -> float:
    """Znormalizowana jakość kawiarni w przedziale [0, 1]."""
    return (_bayesian_rating(review_sum, review_count) - 1.0) / 4.0


def _distance_score(distance_km: float) -> float:
    """Współczynnik bliskości w przedziale (0, 1]."""
    return 1.0 / (1.0 + distance_km / DISTANCE_HALF_LIFE_KM)


def _relevance_score(
    review_sum: float,
    review_count: int,
    distance_km: float | None,
    text_score: float | None,
) -> float:
    """Łączny wynik trafności: jakość (ocena + liczba opinii), odległość i dopasowanie frazy."""
    quality = _quality_score(review_sum, review_count)
    base = (
        QUALITY_WEIGHT_NEAR * quality + DISTANCE_WEIGHT_NEAR * _distance_score(distance_km)
        if distance_km is not None
        else quality
    )
    if text_score is not None:
        return text_score + TEXT_QUALITY_WEIGHT * base
    return base


# ── „Otwarte teraz” w SQL ────────────────────────────────────────────────────
# Lustro logiki z _is_open_now / opening_hours.sessions_for:
#   • godziny dnia = wyjątek z profilu (jeśli istnieje) albo plan tygodniowy,
#   • sesja zaczęta dziś:  open <= teraz  i  (close <= open [przez północ]  lub  close > teraz),
#   • ogon sesji nocnej z wczoraj:  close <= open  i  close > teraz.
# Godziny to napisy "HH:MM" (zero-padded), więc porównanie tekstowe = porównanie minut.

_TZ_NAMES_TTL = 60.0
_tz_names_lock = threading.Lock()
_tz_names_cache: dict[str, object] = {"at": 0.0, "names": None}


def _timezone_names(db: Session) -> tuple[str, ...]:
    """Różne strefy kawiarni (cache 60 s). Brak wiersza ustawień = strefa domyślna."""
    now = time.monotonic()
    with _tz_names_lock:
        names = _tz_names_cache["names"]
        if names is not None and now - _tz_names_cache["at"] < _TZ_NAMES_TTL:
            return names
        rows = db.query(CafeLanguageSettings.time_zone).distinct().all()
        names = tuple(sorted({r[0] or DEFAULT_TIME_ZONE for r in rows} | {DEFAULT_TIME_ZONE}))
        _tz_names_cache.update(at=time.monotonic(), names=names)
        return names


def _has_hours(o, c):
    return and_(o.isnot(None), c.isnot(None), o != "", c != "")


def _open_now_clause(tz_names: tuple[str, ...]):
    P, W, E = CafeProfile, ProfileWeeklyHours, ProfileHourException
    zone_col = func.coalesce(CafeLanguageSettings.time_zone, DEFAULT_TIME_ZONE)

    def day_open(day, matcher):
        day_s = day.isoformat()
        base = lambda *conds: (  # noqa: E731
            select(literal(1)).select_from(E).where(E.profile_id == P.id, E.date == day_s, *conds)
            .correlate(P).exists()
        )
        exc_any = base()
        exc_ok = base(E.is_closed.is_(False), matcher(E.open_time, E.close_time))
        week_ok = (
            select(literal(1)).select_from(W)
            .where(W.profile_id == P.id, W.day_of_week == day.weekday(), matcher(W.open_time, W.close_time))
            .correlate(P).exists()
        )
        # wyjątek ma pierwszeństwo: bez niego wracamy do planu tygodniowego
        return or_(exc_ok, and_(~exc_any, week_ok))

    groups = []
    for tz_name in tz_names:
        now = cafe_now(zone(tz_name))
        cur = f"{now.hour:02d}:{now.minute:02d}"
        today = now.date()

        def started(o, c, cur=cur):
            return and_(_has_hours(o, c), o <= cur, or_(c <= o, c > cur))

        def tail(o, c, cur=cur):
            return and_(_has_hours(o, c), c <= o, c > cur)

        groups.append(and_(
            zone_col == tz_name,
            or_(day_open(today, started), day_open(today - timedelta(days=1), tail)),
        ))
    return or_(*groups)

@dataclass
class _Candidate:
    cafe_id: str
    cafe_name: str
    avg: float | None
    review_sum: float
    review_count: int
    dist: float | None
    text_score: float


def _sort_candidates(
    candidates: list[_Candidate],
    sort_mode: str,
    has_term: bool,
) -> None:
    if sort_mode == "relevance":
        candidates.sort(key=lambda c: (
            -_relevance_score(c.review_sum, c.review_count, c.dist, c.text_score if has_term else None),
            -c.review_count,
            c.cafe_name.lower(),
            c.cafe_id,
        ))
    elif sort_mode == "distance":
        candidates.sort(key=lambda c: (
            c.dist is None,
            c.dist or 0.0,
            -_quality_score(c.review_sum, c.review_count),
            -c.review_count,
            c.cafe_name.lower(),
            c.cafe_id,
        ))
    elif sort_mode == "rating":
        candidates.sort(key=lambda c: (
            c.avg is None,
            -(float(c.avg) if c.avg is not None else 0.0),
            -c.review_count,
            c.cafe_name.lower(),
            c.cafe_id,
        ))
    elif sort_mode == "name":
        candidates.sort(key=lambda c: (c.cafe_name.lower(), c.cafe_id))


def _hydrate_page(
    page_rows: list[tuple[Cafe, float | None, int | None, float | None]],
    db: Session,
    client_id: str | None,
    visited_sq,
) -> list[CafeSearchResultOut]:
    """Dociąga szczegóły (profile, godziny, plakietki, flagi) wyłącznie dla bieżącej strony."""
    if not page_rows:
        return []
    cafe_ids = [cafe.id for cafe, _, _, _ in page_rows]

    profiles = {
        p.cafe_id: p
        for p in (
            db.query(CafeProfile)
            .options(
                selectinload(CafeProfile.weekly_hours),
                selectinload(CafeProfile.hour_exceptions),
                selectinload(CafeProfile.badges),
            )
            .filter(CafeProfile.cafe_id.in_(cafe_ids))
            .all()
        )
    }
    tz_map = dict(
        db.query(CafeLanguageSettings.cafe_id, CafeLanguageSettings.time_zone)
        .filter(CafeLanguageSettings.cafe_id.in_(cafe_ids)).all()
    )
    res_on = {r[0] for r in db.query(ReservationSettings.cafe_id).filter(
        ReservationSettings.cafe_id.in_(cafe_ids), ReservationSettings.enabled.is_(True)).all()}
    ord_on = {r[0] for r in db.query(OrderSettings.cafe_id).filter(
        OrderSettings.cafe_id.in_(cafe_ids), OrderSettings.enabled.is_(True)).all()}
    visited_ids: set[str] = set()
    if visited_sq is not None:
        visited_ids = {r[0] for r in db.execute(
            select(visited_sq.c.cafe_id).where(visited_sq.c.cafe_id.in_(cafe_ids))).all()}

    results: list[CafeSearchResultOut] = []
    for cafe, avg, cnt, dist in page_rows:
        profile = profiles.get(cafe.id)
        now = cafe_now(zone(tz_map.get(cafe.id)))
        today = _today_hours(profile, now)
        is_open = _is_open_now(profile, now)
        cafe_days = _open_days(profile)

        results.append(CafeSearchResultOut(
            cafe_id=cafe.id,
            slug=cafe.slug or cafe.id,
            cafe_name=cafe.cafe_name,
            country=cafe.country,
            city=cafe.city,
            street=cafe.street,
            building_number=cafe.building_number,
            postal_code=cafe.postal_code,
            logo_url=_logo_url(cafe.id, profile),
            today_hours=today,
            featured_badges=_featured_badges(profile),
            average_rating=round(float(avg), 2) if avg is not None else None,
            review_count=cnt or 0,
            distance_km=round(dist, 1) if dist is not None else None,
            is_open_now=is_open,
            open_days=cafe_days,
            reservations_enabled=cafe.id in res_on,
            orders_enabled=cafe.id in ord_on,
            badges=[b.key for b in profile.badges] if profile else [],
            visited=(cafe.id in visited_ids) if client_id else None,
        ))
    return results


# ── Wyszukiwarka ────────────────────────────────────────────────────────────

@router.get(
    "/search",
    response_model=CafeSearchListOut,
    summary="Wyszukaj opublikowane kawiarnie z filtrami (publiczne)",
)
def search_cafes(
    q: str | None = Query(None, max_length=200),
    country: str | None = Query(None, max_length=100),
    city: str | None = Query(None, max_length=100),
    lat: float | None = Query(None, ge=-90, le=90),
    lng: float | None = Query(None, ge=-180, le=180),
    radius_km: float = Query(25, ge=1, le=MAX_RADIUS_KM),
    min_rating: float | None = Query(None, ge=1, le=5),
    min_reviews: int | None = Query(None, ge=1, le=1000),
    open_now: bool = False,
    open_days: list[int] = Query(default=[]),
    reservations: bool = False,
    orders: bool = False,
    badges: list[str] = Query(default=[]),
    sort: Literal["relevance", "distance", "rating", "name"] = "relevance",
    visited: Literal["any", "visited", "not_visited"] = "any",
    limit: int = Query(DEFAULT_LIMIT, ge=1, le=MAX_LIMIT),
    offset: int = Query(0, ge=0),
    client_id: str | None = Depends(get_optional_client_id),
    db: Session = Depends(get_db),
):
    if (lat is None) != (lng is None):
        raise HTTPException(400, detail="Parametry lat i lng muszą być podane razem.")
    near = lat is not None and lng is not None

    days = sorted(set(open_days))
    if any(d < 0 or d > 6 for d in days):
        raise HTTPException(400, detail="Dni otwarcia muszą być z zakresu 0–6.")
    wanted_badges = sorted(set(badges))
    unknown = [b for b in wanted_badges if b not in ALLOWED_BADGE_KEYS]
    if unknown:
        raise HTTPException(400, detail=f"Nieznane plakietki: {', '.join(unknown)}")
    if visited != "any" and not client_id:
        raise HTTPException(401, detail="Zaloguj si\u0119 na konto go\u015bcia, aby filtrowa\u0107 kawiarnie po odwiedzinach.")
    visited_sq = _visited_subquery(client_id, db) if client_id else None

    # Oceny pochodzą z denormalizowanych kolumn cafes — bez agregacji tabeli reviews.
    query = (
        db.query(Cafe)
        .join(CafeSite, CafeSite.cafe_id == Cafe.id)
        .outerjoin(CafeProfile, CafeProfile.cafe_id == Cafe.id)
        .filter(Cafe.id.in_(live_cafe_ids()))
    )

    # ── Tekst ──
    term = (q or "").strip()
    text_score_expr = None
    if term:
        if db.get_bind().dialect.name == "postgresql":
            # % używa pg_trgm.similarity_threshold (domyślnie 0.3); zachowujemy dotychczasowe 0.25.
            db.execute(text("SELECT set_config('pg_trgm.similarity_threshold', '0.25', true)"))

            fields = (Cafe.cafe_name, Cafe.city, Cafe.street, Cafe.postal_code)
            nterm = norm(literal(term))
            nfields = [norm(f) for f in fields]
            contains = [f.like(func.concat("%", nterm, "%")) for f in nfields]
            fuzzy = [f.op("%")(nterm) for f in nfields]
            similarities = [func.similarity(f, nterm) for f in nfields]
            name_exact = case((nfields[0] == nterm, 2.0), else_=0.0)
            name_contains = case((contains[0], 0.5), else_=0.0)
            any_contains = case((or_(*contains), 0.25), else_=0.0)
            text_score_expr = name_exact + name_contains + any_contains + func.greatest(*similarities)
            query = query.filter(or_(*contains, *fuzzy))
        else:
            like = f"%{term}%"
            prefix_like = f"{term}%"
            query = query.filter(
                Cafe.cafe_name.ilike(like) | Cafe.city.ilike(like)
                | Cafe.street.ilike(like) | Cafe.postal_code.ilike(like)
            )
            text_score_expr = (
                case((func.lower(Cafe.cafe_name) == term.lower(), 2.0), else_=0.0)
                + case((Cafe.cafe_name.ilike(prefix_like), 0.25), else_=0.0)
                + case((Cafe.cafe_name.ilike(like), 0.75), else_=0.0)
                + case((Cafe.city.ilike(like), 0.5), else_=0.0)
                + case((or_(Cafe.street.ilike(like), Cafe.postal_code.ilike(like)), 0.25), else_=0.0)
            )

    # ── Kraj ──
    if country and country.strip():
        query = query.filter(func.lower(Cafe.country) == country.strip().lower())
    if city and city.strip():
        query = query.filter(_city_filter(city.strip(), db))

    # ── Opinie (denormalizowane) ──
    if min_rating is not None:
        query = query.filter(Cafe.avg_rating >= min_rating)
    if min_reviews is not None:
        query = query.filter(Cafe.review_count >= min_reviews)

    # ── Rezerwacje / zamówienia ──
    if reservations:
        query = query.filter(Cafe.id.in_(
            select(ReservationSettings.cafe_id).where(ReservationSettings.enabled.is_(True))))
    if orders:
        query = query.filter(Cafe.id.in_(
            select(OrderSettings.cafe_id).where(OrderSettings.enabled.is_(True))))

    # Visited / not visited
    if visited_sq is not None and visited == "visited":
        query = query.filter(Cafe.id.in_(select(visited_sq.c.cafe_id)))
    elif visited_sq is not None and visited == "not_visited":
        query = query.filter(Cafe.id.notin_(select(visited_sq.c.cafe_id)))

    # ── Plakietki (kawiarnia musi mieć WSZYSTKIE zaznaczone) ──
    for key in wanted_badges:
        query = query.filter(Cafe.id.in_(
            select(CafeProfile.cafe_id)
            .join(CafeProfileBadge, CafeProfileBadge.profile_id == CafeProfile.id)
            .where(CafeProfileBadge.key == key)
        ))

    # ── Dni otwarcia: jedno podzapytanie, profil musi mieć otwarte WSZYSTKIE wybrane dni ──
    if days:
        query = query.filter(CafeProfile.id.in_(
            select(ProfileWeeklyHours.profile_id)
            .where(
                ProfileWeeklyHours.day_of_week.in_(days),
                ProfileWeeklyHours.open_time.isnot(None),
                ProfileWeeklyHours.open_time != "",
                ProfileWeeklyHours.close_time.isnot(None),
                ProfileWeeklyHours.close_time != "",
            )
            .group_by(ProfileWeeklyHours.profile_id)
            .having(func.count(distinct(ProfileWeeklyHours.day_of_week)) == len(days))
        ))

    # ── Otwarte teraz — w SQL, z uwzględnieniem stref czasowych kawiarni ──
    if open_now:
        query = (
            query.outerjoin(CafeLanguageSettings, CafeLanguageSettings.cafe_id == Cafe.id)
            .filter(_open_now_clause(_timezone_names(db)))
        )

    # ── W okolicy: prefiltr prostokątem (indeksowalny), dokładny dystans niżej ──
    if near:
        dlat = radius_km / 111.0
        dlng = radius_km / (111.32 * max(math.cos(math.radians(lat)), 0.01))
        query = query.filter(
            CafeProfile.location_visible.is_(True),
            CafeProfile.latitude.isnot(None),
            CafeProfile.longitude.isnot(None),
            CafeProfile.latitude.between(lat - dlat, lat + dlat),
            CafeProfile.longitude.between(lng - dlng, lng + dlng),
        )

    effective_sort = "relevance" if (sort == "distance" and not near) else sort

    # Bez odległości sortowanie, COUNT i paginacja idą w całości w SQL.
    if not near:
        total = query.with_entities(func.count(Cafe.id)).scalar() or 0
        if total == 0 or offset >= total:
            return CafeSearchListOut(results=[], count=0, total=total, has_more=False)

        cnt_expr = Cafe.review_count
        bayesian_expr = (PRIOR_WEIGHT * PRIOR_RATING + Cafe.review_sum) / (PRIOR_WEIGHT + cnt_expr)
        quality_expr = (bayesian_expr - 1.0) / 4.0

        ordered = query.with_entities(Cafe, Cafe.avg_rating, Cafe.review_count)
        if effective_sort == "relevance":
            rank_expr = (text_score_expr + TEXT_QUALITY_WEIGHT * quality_expr) if text_score_expr is not None else quality_expr
            ordered = ordered.order_by(rank_expr.desc(), cnt_expr.desc(), func.lower(Cafe.cafe_name), Cafe.id)
        elif effective_sort == "rating":
            has_rating = case((Cafe.avg_rating.isnot(None), 0), else_=1)
            ordered = ordered.order_by(
                has_rating.asc(),
                func.coalesce(Cafe.avg_rating, 0.0).desc(),
                cnt_expr.desc(),
                func.lower(Cafe.cafe_name),
                Cafe.id,
            )
        else:  # name
            ordered = ordered.order_by(func.lower(Cafe.cafe_name), Cafe.id)

        rows = ordered.offset(offset).limit(limit).all()
        results = _hydrate_page(
            [(cafe, avg, cnt, None) for cafe, avg, cnt in rows],
            db, client_id, visited_sq,
        )
        return CafeSearchListOut(
            results=results,
            count=len(results),
            total=total,
            has_more=offset + len(results) < total,
        )

    # Ścieżka „w okolicy”: kandydaci to tylko kawiarnie z prostokąta (≤ MAX_RADIUS_KM),
    # już po wszystkich filtrach SQL (w tym open_now) — Python liczy tylko haversine.
    candidate_rows = query.with_entities(
        Cafe.id.label("cafe_id"),
        Cafe.cafe_name.label("cafe_name"),
        CafeProfile.latitude.label("latitude"),
        CafeProfile.longitude.label("longitude"),
        Cafe.avg_rating.label("avg"),
        Cafe.review_sum.label("sum"),
        Cafe.review_count.label("cnt"),
        (text_score_expr if text_score_expr is not None else literal(0.0)).label("text_score"),
    ).all()

    candidates: list[_Candidate] = []
    for row in candidate_rows:
        dist = _haversine_km(lat, lng, row.latitude, row.longitude)
        if dist > radius_km:
            continue
        candidates.append(_Candidate(
            cafe_id=row.cafe_id,
            cafe_name=row.cafe_name,
            avg=row.avg,
            review_sum=float(row.sum or 0.0),
            review_count=int(row.cnt or 0),
            dist=dist,
            text_score=float(row.text_score or 0.0),
        ))

    total = len(candidates)
    if total == 0 or offset >= total:
        return CafeSearchListOut(results=[], count=0, total=total, has_more=False)

    _sort_candidates(candidates, effective_sort, has_term=bool(term))
    page = candidates[offset : offset + limit]
    cafes_by_id = {
        c.id: c
        for c in db.query(Cafe).filter(Cafe.id.in_([item.cafe_id for item in page])).all()
    }
    results = _hydrate_page(
        [(cafes_by_id[item.cafe_id], item.avg, item.review_count, item.dist)
         for item in page if item.cafe_id in cafes_by_id],
        db, client_id, visited_sq,
    )
    return CafeSearchListOut(
        results=results,
        count=len(results),
        total=total,
        has_more=offset + len(results) < total,
    )
