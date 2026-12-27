from __future__ import annotations

from datetime import date as date_cls, datetime, timedelta
from collections import defaultdict
from dataclasses import dataclass
from typing import Literal

from fastapi import APIRouter, BackgroundTasks, Depends, HTTPException, status, Query
from sqlalchemy import or_
from sqlalchemy.orm import Session, selectinload

from app.core import customer_mail as cm
from app.core import cafe_notify as cn
from app.core.auth import get_current_cafe
from app.core.access import is_site_live
from app.core.database import get_db
from app.core.page_cache import invalidate_cafe
from app.core.cache_purge import purge_urls, cafe_page_urls
from app.core.config import settings
from app.core.cafe_time import cafe_tz, cafe_tz_name, cafe_tz_names, cafe_now, cafe_datetime
from app.core.opening_hours import (
    to_minutes as _to_minutes, from_minutes as _from_minutes, day_of_week as _day_of_week,
    effective_hours_fn, get_hour_exception, sessions_for,
)
from app.core.time import utcnow
from app.core.employee_access import get_current_cafe_id
from app.core.pagination import DATE_PATTERN, LIST_LIMIT, check_date_range, fetch_page

from app.models.cafe import Cafe
from app.models.cafe_profile import CafeProfile
from app.models.client import Client
from app.models.reservation import (
    ReservationSettings, DayHours, CafeTable, Reservation,
    TableType, ReservationStatus,
)
from app.routers.client_auth import get_current_client
from app.schemas.reservation import (
    ReservationSettingsIn, ReservationSettingsOut,
    ReservationIn, ReservationOut, ReservationListOut,
    ClientReservationIn, ClientAdvancedReservationIn,
    ReservationStatusUpdate, ReservationInfoOut, OccupiedSlotOut,
    ReservationHourExceptionOut,
    ClientReservationOut, ClientReservationListOut, ReservationImpactOut,
)

router = APIRouter(prefix="/reservations", tags=["reservations"])

MAX_RESERVATION_DAYS_AHEAD = 30


def _fmt_end(m: int) -> str:
    return "24:00" if m >= 1440 else _from_minutes(m)


def _get_or_create_settings(cafe_id: str, db: Session) -> ReservationSettings:
    s = (
        db.query(ReservationSettings)
        .options(
            selectinload(ReservationSettings.tables),
            selectinload(ReservationSettings.hours),
        )
        .filter(ReservationSettings.cafe_id == cafe_id)
        .first()
    )
    if not s:
        s = ReservationSettings(cafe_id=cafe_id)
        db.add(s)
        db.commit()
        db.refresh(s)
    return s


def _get_profile_hour_exceptions(cafe_id: str, db: Session) -> list[ReservationHourExceptionOut]:
    """Wyjątki godzinowe z profilu kawiarni (te same, co na wizytówce
    publicznej) — używane, żeby widget rezerwacji zaawansowanej nigdy nie
    proponował terminu w dniu, w którym kawiarnia zadeklarowała się jako
    wyjątkowo zamknięta / pracująca w innych godzinach."""
    profile = (
        db.query(CafeProfile)
        .options(selectinload(CafeProfile.hour_exceptions))
        .filter(CafeProfile.cafe_id == cafe_id)
        .first()
    )
    if not profile:
        return []
    return [
        ReservationHourExceptionOut(
            date=e.date, is_closed=e.is_closed,
            open_time=e.open_time, close_time=e.close_time,
        )
        for e in profile.hour_exceptions
    ]


def _reservation_to_out(r: Reservation) -> ReservationOut:
    return ReservationOut(
        id               = r.id,
        table_id         = r.table_id,
        cafe_id          = r.cafe_id,
        date             = r.date,
        start_time       = r.start_time,
        guests           = r.guests,
        guest_name       = r.guest_name,
        guest_phone      = r.guest_phone,
        guest_email      = r.guest_email,
        comment          = r.comment,
        from_portal      = r.client_id is not None,
        created_by_owner = r.created_by_owner,
        status           = r.status,
        owner_note       = r.owner_note,
        cancelled_by     = r.cancelled_by,
        created_at       = r.created_at,
        table_seats      = r.table.seats      if r.table else None,
        table_type       = getattr(r.table.table_type, "value", r.table.table_type) if r.table else None,
        table_label      = r.table.label      if r.table else None,
    )


def _validate_not_in_past(date_str: str, start_time: str, tz) -> None:
    now = cafe_now(tz)
    try:
        reservation_date = date_cls.fromisoformat(date_str)
        reservation_dt = cafe_datetime(date_str, start_time, tz)
    except ValueError:
        raise HTTPException(400, detail="Nieprawidłowa data lub godzina rezerwacji.")
    if reservation_date < now.date():
        raise HTTPException(400, detail="Nie można rezerwować w przeszłości.")
    if reservation_date > now.date() + timedelta(days=MAX_RESERVATION_DAYS_AHEAD):
        raise HTTPException(400, detail="Rezerwacje można składać maksymalnie 30 dni do przodu.")
    if reservation_dt <= now:
        raise HTTPException(
            400, detail="Nie można rezerwować na bieżącą ani wcześniejszą godzinę — wybierz późniejszy termin.")


def _validate_simple_hours(cafe_id: str, date_str: str, start_time: str, db: Session) -> None:
    """Tryb simple: godziny z profilu kawiarni (wyjątek > plan tygodniowy)."""
    sessions = sessions_for(date_str, effective_hours_fn(cafe_id, db))
    if not sessions:
        raise HTTPException(400, detail="W tym dniu kawiarnia jest zamknięta.")
    start = _to_minutes(start_time)
    if not any(a <= start < b for a, b in sessions):
        text = ", ".join(f"{_from_minutes(max(a, 0))}–{_from_minutes(b)}" for a, b in sessions)
        raise HTTPException(400, detail=f"Godzina poza zakresem pracy ({text}).")


CLIENT_CANCEL_DEADLINE_MINUTES = 30


def _ensure_client_can_cancel(date_str: str, start_time: str, tz) -> None:
    start_dt = cafe_datetime(date_str, start_time, tz)
    if cafe_now(tz) > start_dt - timedelta(minutes=CLIENT_CANCEL_DEADLINE_MINUTES):
        raise HTTPException(
            400, detail=f"Rezerwację można anulować najpóźniej {CLIENT_CANCEL_DEADLINE_MINUTES} minut przed jej terminem.")


BUSY_MSG = "Stolik jest już zajęty w tym terminie."
DUPLICATE_DAY = "Masz już rezerwację w tej kawiarni na ten dzień."


def _ensure_one_per_day(db: Session, client_id: str, cafe_id: str, date_str: str) -> None:
    # Blokada wiersza klienta serializuje równoległe żądania (Postgres; SQLite ignoruje).
    db.query(Client.id).filter(Client.id == client_id).with_for_update().first()
    exists = db.query(Reservation.id).filter(
        Reservation.client_id == client_id,
        Reservation.cafe_id == cafe_id,
        Reservation.date == date_str,
        Reservation.status.in_((ReservationStatus.pending, ReservationStatus.confirmed)),
    ).first()
    if exists:
        raise HTTPException(409, detail=DUPLICATE_DAY)


def _validate_slot(
    table: CafeTable,
    settings: ReservationSettings,
    date: str,
    start_time: str,
    guests: int,
    db: Session,
    exclude_id: str | None = None,
) -> None:
    """Godziny: wyjątek z profilu kawiarni ma pierwszeństwo przed planem rezerwacji."""
    def hours(ds: str):
        exc = get_hour_exception(settings.cafe_id, ds, db)
        if exc is not None:
            return exc
        dh = next((h for h in settings.hours if h.day_of_week == _day_of_week(ds)), None)
        return (dh.open_time, dh.close_time) if dh else (None, None)

    sessions = sessions_for(date, hours)
    if not sessions:
        raise HTTPException(400, detail="W tym dniu kawiarnia jest zamknięta.")

    slot_start = _to_minutes(start_time)
    if not any(a <= slot_start < b for a, b in sessions):
        text = ", ".join(f"{_from_minutes(max(a, 0))}–{_from_minutes(b)}" for a, b in sessions)
        raise HTTPException(400, detail=f"Godzina poza zakresem pracy ({text}).")

    slot_end = slot_start + settings.slot_duration_minutes

    d0 = date_cls.fromisoformat(date)
    offsets = {(d0 - timedelta(days=1)).isoformat(): -1440, date: 0, (d0 + timedelta(days=1)).isoformat(): 1440}
    q = db.query(Reservation).filter(
        Reservation.table_id == table.id,
        Reservation.date.in_(list(offsets)),
        Reservation.status == ReservationStatus.confirmed,
    )
    if exclude_id:
        q = q.filter(Reservation.id != exclude_id)
    overlapping = [
        r for r in q.all()
        if slot_start < (s := _to_minutes(r.start_time) + offsets[r.date]) + settings.slot_duration_minutes
        and slot_end > s
    ]

    if table.table_type == TableType.communal:
        if guests + sum(r.guests for r in overlapping) > table.seats:
            raise HTTPException(400, detail=f"Za mało wolnych miejsc przy stole ({table.seats} total).")
    elif overlapping:
        raise HTTPException(400, detail=BUSY_MSG)

    if guests > table.seats:
        raise HTTPException(400, detail=f"Stolik ma tylko {table.seats} miejsc.")


def _pick_free_table(
    s: ReservationSettings, chosen: CafeTable,
    date: str, start_time: str, guests: int, db: Session,
) -> CafeTable:
    """Frontend pokazuje identyczne stoliki jako jedną pozycję — tu wybieramy
    pierwszy wolny stolik tego samego typu, liczby miejsc i opisu."""
    label = _norm_label(chosen.label)
    ids = sorted(
        t.id for t in s.tables
        if t.table_type == chosen.table_type and t.seats == chosen.seats
        and _norm_label(t.label) == label
    ) or [chosen.id]
    # Blokuj kandydatów w stałej kolejności, żeby uniknąć deadlocków.
    locked = (
        db.query(CafeTable).filter(CafeTable.id.in_(ids))
        .order_by(CafeTable.id).with_for_update().all()
    )
    locked.sort(key=lambda t: (t.id != chosen.id, t.id))
    last: HTTPException | None = None
    for table in locked:
        try:
            _validate_slot(table, s, date, start_time, guests, db)
            return table
        except HTTPException as e:
            last = e
    if len(locked) > 1 and last is not None and last.detail == BUSY_MSG:
        raise HTTPException(400, detail="Brak wolnego stolika tego typu w tym terminie.")
    raise last or HTTPException(400, detail=BUSY_MSG)


# ══════════════════════════════════════════════════════════════════════════════
# USTAWIENIA
# ══════════════════════════════════════════════════════════════════════════════

ACTIVE_STATUSES = (ReservationStatus.pending, ReservationStatus.confirmed)


@dataclass
class _Plan:
    affected: list
    pairs: list
    removed: list
    reason: str | None


def _norm_label(v) -> str | None:
    return (v or "").strip() or None


def _wanted_tables(payload: ReservationSettingsIn) -> list[tuple]:
    out: list[tuple] = []
    for t in payload.tables:
        tp = TableType(t.table_type.value)
        qty = t.quantity if tp == TableType.standard else 1
        out.extend([(tp, t.seats, _norm_label(t.label))] * qty)
    return out


def _match_tables(old: list[CafeTable], wanted: list[tuple]):
    """Zachowuje ID stolików: najpierw dokładne dopasowanie, potem ten sam typ."""
    used: set[str] = set()
    assigned: list[CafeTable | None] = [None] * len(wanted)
    for i, (tp, seats, label) in enumerate(wanted):
        for o in old:
            if o.id not in used and o.table_type == tp and o.seats == seats and _norm_label(o.label) == label:
                assigned[i] = o
                used.add(o.id)
                break
    for i, (tp, _, _) in enumerate(wanted):
        if assigned[i] is None:
            for o in old:
                if o.id not in used and o.table_type == tp:
                    assigned[i] = o
                    used.add(o.id)
                    break
    removed = [o for o in old if o.id not in used]
    return list(zip(assigned, wanted)), removed


def _abs_start(r: Reservation) -> int:
    return date_cls.fromisoformat(r.date).toordinal() * 1440 + _to_minutes(r.start_time)


def _plan_settings_change(db: Session, cafe_id: str, s: ReservationSettings,
                          payload: ReservationSettingsIn) -> _Plan:
    tz = cafe_tz(cafe_id, db)
    now = cafe_now(tz)
    rows = (
        db.query(Reservation).options(selectinload(Reservation.table))
        .filter(Reservation.cafe_id == cafe_id, Reservation.status.in_(ACTIVE_STATUSES),
                Reservation.date >= now.date().isoformat())
        .all()
    )
    future = sorted(
        (r for r in rows if cafe_datetime(r.date, r.start_time, tz) > now),
        key=lambda r: (r.created_at, r.id),
    )
    pairs, removed = _match_tables(sorted(s.tables, key=lambda t: t.id), _wanted_tables(payload))

    if s.enabled and not payload.enabled:
        return _Plan(future, pairs, removed, "disable" if future else None)
    if s.mode != payload.mode:
        return _Plan(future, pairs, removed, "mode" if future else None)
    if not (payload.enabled and payload.mode == "advanced"):
        return _Plan([], pairs, removed, None)

    new_info = {o.id: (tp, seats) for o, (tp, seats, _) in pairs if o is not None}
    by_dow = {h.day_of_week: (h.open_time, h.close_time) for h in payload.hours}

    def hours(ds: str):
        exc = get_hour_exception(cafe_id, ds, db)
        return exc if exc is not None else by_dow.get(_day_of_week(ds), (None, None))

    affected: list[Reservation] = []
    by_table: dict[str, list[Reservation]] = defaultdict(list)
    for r in future:
        if r.table_id is None:
            continue
        info = new_info.get(r.table_id)
        if info is None or r.guests > info[1]:
            affected.append(r)
            continue
        start = _to_minutes(r.start_time)
        if not any(a <= start < b for a, b in sessions_for(r.date, hours)):
            affected.append(r)
            continue
        by_table[r.table_id].append(r)

    duration = payload.slot_duration_minutes
    for tid, lst in by_table.items():
        tp, seats = new_info[tid]
        accepted: list[tuple[int, int, int]] = []
        for r in lst:
            a0 = _abs_start(r)
            a1 = a0 + duration
            overlapping = [x for x in accepted if a0 < x[1] and a1 > x[0]]
            if tp == TableType.communal:
                if r.guests + sum(x[2] for x in overlapping) > seats:
                    affected.append(r)
                    continue
            elif overlapping:
                affected.append(r)
                continue
            accepted.append((a0, a1, r.guests))

    return _Plan(affected, pairs, removed, "config" if affected else None)

@router.get("/settings", response_model=ReservationSettingsOut,
            summary="Pobierz ustawienia rezerwacji (odczyt — właściciel/pracownik)")
def get_settings(cafe_id: str = Depends(get_current_cafe_id), db: Session = Depends(get_db)):
    return db.query(ReservationSettings).options(
        selectinload(ReservationSettings.tables), selectinload(ReservationSettings.hours)
    ).filter(ReservationSettings.cafe_id == cafe_id).first() or ReservationSettings(
        id=f"default-{cafe_id}", cafe_id=cafe_id, enabled=False, notify_email=False,
        mode="simple", slot_duration_minutes=60
    )


@router.post("/settings/impact", response_model=ReservationImpactOut,
             summary="Ile przyszłych rezerwacji dotknie ta zmiana ustawień (bez zapisu)")
def settings_impact(
    payload:      ReservationSettingsIn,
    current_cafe: Cafe    = Depends(get_current_cafe),
    db:           Session = Depends(get_db),
):
    s = _get_or_create_settings(current_cafe.id, db)
    plan = _plan_settings_change(db, current_cafe.id, s, payload)
    pending = sum(1 for r in plan.affected if r.status == ReservationStatus.pending)
    return ReservationImpactOut(
        total=len(plan.affected), pending=pending,
        confirmed=len(plan.affected) - pending, reason=plan.reason,
    )


@router.put("/settings", response_model=ReservationSettingsOut,
            summary="Zapisz ustawienia rezerwacji")
def save_settings(
    payload:          ReservationSettingsIn,
    background_tasks: BackgroundTasks,
    current_cafe:     Cafe    = Depends(get_current_cafe),
    db:               Session = Depends(get_db),
):
    s = _get_or_create_settings(current_cafe.id, db)
    plan = _plan_settings_change(db, current_cafe.id, s, payload)

    if plan.affected and not payload.cancel_affected:
        raise HTTPException(409, detail=f"Zmiana wpłynie na {len(plan.affected)} przyszłych rezerwacji. Potwierdź ich anulowanie.")

    now = utcnow()
    mails: list[cm.Mail | None] = []
    for r in plan.affected:
        changed = db.query(Reservation).filter(
            Reservation.id == r.id, Reservation.cafe_id == current_cafe.id,
            Reservation.status == r.status,
        ).update({Reservation.status: ReservationStatus.cancelled, Reservation.cancelled_by: "owner",
                  Reservation.updated_at: now}, synchronize_session=False)
        if changed != 1:
            continue
        db.refresh(r)
        if r.client_id and r.guest_email:
            mails.append(cm.reservation_cancelled(r, current_cafe, r.guest_email, "owner"))

    s.enabled = payload.enabled
    s.mode = payload.mode
    s.slot_duration_minutes = payload.slot_duration_minutes
    if payload.notify_email is not None:
        s.notify_email = payload.notify_email

    for old, (tp, seats, label) in plan.pairs:
        if old is not None:
            old.table_type, old.seats, old.label, old.quantity = tp, seats, label, 1
        else:
            db.add(CafeTable(settings_id=s.id, table_type=tp, seats=seats, quantity=1, label=label))
    if plan.removed:
        ids = [t.id for t in plan.removed]
        db.query(Reservation).filter(Reservation.table_id.in_(ids)).update(
            {Reservation.table_id: None}, synchronize_session=False)
        db.query(CafeTable).filter(CafeTable.id.in_(ids)).delete(synchronize_session=False)

    db.query(DayHours).filter(DayHours.settings_id == s.id).delete(synchronize_session=False)
    for h in payload.hours:
        db.add(DayHours(settings_id=s.id, day_of_week=h.day_of_week,
                        open_time=h.open_time, close_time=h.close_time))

    db.commit()
    for m in mails:
        background_tasks.add_task(cm.send, m)
    invalidate_cafe(current_cafe.id, touch=False)
    purge_urls(cafe_page_urls(current_cafe.slug, settings.PUBLIC_SITE_URL))

    return (
        db.query(ReservationSettings)
        .options(selectinload(ReservationSettings.tables), selectinload(ReservationSettings.hours))
        .filter(ReservationSettings.id == s.id)
        .first()
    )


# ══════════════════════════════════════════════════════════════════════════════
# INFORMACJE PUBLICZNE — tryb, stoliki, godziny, zajętość (bez logowania)
# ══════════════════════════════════════════════════════════════════════════════
# Używane przez widget rezerwacji na stronie klienta, żeby wiedzieć:
#   • w jakim trybie działa kawiarnia (simple / advanced),
#   • jakie stoliki są dostępne w trybie advanced,
#   • które terminy są już zajęte dla wybranej daty (do wyszarzenia w UI).

@router.get(
    "/info/{cafe_id}",
    response_model=ReservationInfoOut,
    summary="Publiczne informacje o rezerwacjach: tryb, stoliki, godziny, zajętość",
)
def get_reservation_info(
    cafe_id: str,
    date:    str | None = Query(None, pattern=r"^\d{4}-\d{2}-\d{2}$"),
    db:      Session = Depends(get_db),
):
    cafe = db.query(Cafe).filter(Cafe.id == cafe_id).first()
    if not cafe:
        raise HTTPException(404, detail="Kawiarnia nie istnieje.")

    hour_exceptions = _get_profile_hour_exceptions(cafe_id, db)

    s = (
        db.query(ReservationSettings)
        .options(
            selectinload(ReservationSettings.tables),
            selectinload(ReservationSettings.hours),
        )
        .filter(ReservationSettings.cafe_id == cafe_id)
        .first()
    )
    if not s:
        return ReservationInfoOut(
            cafe_id=cafe_id, enabled=False, mode="simple",
            slot_duration_minutes=60, tables=[], hours=[], occupied=[],
            hour_exceptions=hour_exceptions,
            time_zone=cafe_tz_name(cafe_id, db),
        )

    occupied: list[OccupiedSlotOut] = []
    if date and s.enabled and s.mode == "advanced":
        previous_date = (date_cls.fromisoformat(date) - timedelta(days=1)).isoformat()
        rows = (
            db.query(Reservation)
            .filter(
                Reservation.cafe_id == cafe_id,
                Reservation.date.in_((previous_date, date)),
                Reservation.status  == ReservationStatus.confirmed,
                Reservation.table_id.isnot(None),
            )
            .all()
        )
        for r in rows:
            day_offset = -1440 if r.date == previous_date else 0
            start_m = _to_minutes(r.start_time) + day_offset
            end_m = start_m + s.slot_duration_minutes
            if r.date == previous_date:
                if end_m <= 0:
                    continue
                start_m = 0
                end_m = min(end_m, 1440)
            else:
                end_m = min(end_m, 1440)
            occupied.append(OccupiedSlotOut(
                table_id=r.table_id,
                start_time=_from_minutes(start_m) if r.date == previous_date else r.start_time,
                end_time=_fmt_end(end_m),
                guests=r.guests,
            ))

    return ReservationInfoOut(
        cafe_id=cafe_id,
        enabled=s.enabled,
        mode=s.mode,
        slot_duration_minutes=s.slot_duration_minutes,
        tables=s.tables,
        hours=s.hours,
        occupied=occupied,
        hour_exceptions=hour_exceptions,
        time_zone=cafe_tz_name(cafe_id, db),
    )



# ══════════════════════════════════════════════════════════════════════════════
# REZERWACJA OD ZALOGOWANEGO KLIENTA — TRYB SIMPLE (pending → akceptacja właściciela)
# ══════════════════════════════════════════════════════════════════════════════

@router.post(
    "/client/{cafe_id}",
    response_model=ReservationOut,
    status_code=status.HTTP_201_CREATED,
    summary="Złóż rezerwację jako zalogowany klient (tryb simple — czeka na akceptację)",
)
def create_reservation_as_client(
    cafe_id: str,
    payload: ClientReservationIn,
    background_tasks: BackgroundTasks,
    current_client: Client  = Depends(get_current_client),
    db:             Session = Depends(get_db),
):
    cafe = db.query(Cafe).filter(Cafe.id == cafe_id).first()
    if not cafe:
        raise HTTPException(404, detail="Kawiarnia nie istnieje.")
    if not is_site_live(cafe_id, db):
        raise HTTPException(404, detail="Ta strona nie jest obecnie publicznie dostępna.")

    s = db.query(ReservationSettings).filter(ReservationSettings.cafe_id == cafe_id).first()
    if not s or not s.enabled:
        raise HTTPException(400, detail="Ta kawiarnia nie przyjmuje rezerwacji online.")

    if s.mode != "simple":
        raise HTTPException(
            400,
            detail="Ta kawiarnia korzysta z zaawansowanego systemu rezerwacji. Użyj POST /reservations/client/{cafe_id}/advanced.",
        )

    _validate_not_in_past(payload.date, payload.start_time, cafe_tz(cafe_id, db))
    _validate_simple_hours(cafe_id, payload.date, payload.start_time, db)
    _ensure_one_per_day(db, current_client.id, cafe_id, payload.date)

    r = Reservation(
        table_id         = None,
        cafe_id          = cafe_id,
        date             = payload.date,
        start_time       = payload.start_time,
        guests           = payload.guests,
        guest_name       = current_client.full_name,
        guest_phone      = current_client.phone,
        guest_email      = current_client.email,
        comment          = payload.comment,
        client_id        = current_client.id,
        created_by_owner = False,
        status           = ReservationStatus.pending,
    )
    db.add(r)
    db.commit()
    db.refresh(r)
    background_tasks.add_task(cm.send, cm.reservation_received(r, cafe, current_client.email))
    background_tasks.add_task(cm.send, cn.new_reservation_mail(r, cafe, db))
    return _reservation_to_out(r)


# ══════════════════════════════════════════════════════════════════════════════
# REZERWACJA OD ZALOGOWANEGO KLIENTA — TRYB ADVANCED (od razu confirmed)
# ══════════════════════════════════════════════════════════════════════════════
# Dokładnie ten sam mechanizm co przy rezerwacji zakładanej przez właściciela:
# klient wybiera stolik + termin, backend waliduje dostępność (_validate_slot)
# i od razu potwierdza. Brak statusu pending, brak akceptacji, brak jakiejkolwiek
# zależności od trybu simple.

@router.post(
    "/client/{cafe_id}/advanced",
    response_model=ReservationOut,
    status_code=status.HTTP_201_CREATED,
    summary="Złóż rezerwację jako zalogowany klient (tryb advanced — od razu potwierdzona)",
)
def create_advanced_reservation_as_client(
    cafe_id: str,
    payload: ClientAdvancedReservationIn,
    background_tasks: BackgroundTasks,
    current_client: Client  = Depends(get_current_client),
    db:             Session = Depends(get_db),
):
    cafe = db.query(Cafe).filter(Cafe.id == cafe_id).first()
    if not cafe:
        raise HTTPException(404, detail="Kawiarnia nie istnieje.")
    if not is_site_live(cafe_id, db):
        raise HTTPException(404, detail="Ta strona nie jest obecnie publicznie dostępna.")

    s = (
        db.query(ReservationSettings)
        .options(selectinload(ReservationSettings.hours))
        .filter(ReservationSettings.cafe_id == cafe_id)
        .first()
    )
    if not s or not s.enabled or s.mode != "advanced":
        raise HTTPException(400, detail="Ta kawiarnia nie obsługuje rezerwacji w trybie zaawansowanym.")

    table = db.query(CafeTable).filter(
        CafeTable.id == payload.table_id,
        CafeTable.settings_id == s.id,
    ).with_for_update().first()
    if not table:
        raise HTTPException(404, detail="Wybrany stolik nie istnieje.")

    _validate_not_in_past(payload.date, payload.start_time, cafe_tz(cafe_id, db))

    _validate_slot(table, s, payload.date, payload.start_time, payload.guests, db)
    _ensure_one_per_day(db, current_client.id, cafe_id, payload.date)

    r = Reservation(
        table_id         = table.id,
        cafe_id          = cafe_id,
        date             = payload.date,
        start_time       = payload.start_time,
        guests           = payload.guests,
        guest_name       = current_client.full_name,
        guest_phone      = current_client.phone,
        guest_email      = current_client.email,
        comment          = payload.comment,
        client_id        = current_client.id,
        created_by_owner = False,
        status           = ReservationStatus.confirmed,  # advanced = od razu potwierdzone
    )
    db.add(r)
    db.commit()
    db.refresh(r)
    background_tasks.add_task(cm.send, cm.reservation_received(r, cafe, current_client.email))
    background_tasks.add_task(cm.send, cn.new_reservation_mail(r, cafe, db))
    return _reservation_to_out(r)


# ══════════════════════════════════════════════════════════════════════════════
# ANULOWANIE przez klienta (najpóźniej 30 min przed terminem)
# ══════════════════════════════════════════════════════════════════════════════

@router.post(
    "/client/{reservation_id}/cancel",
    response_model=ReservationOut,
    summary="Anuluj własną rezerwację (najpóźniej 30 min przed terminem)",
)
def cancel_reservation_as_client(
    reservation_id: str,
    background_tasks: BackgroundTasks,
    current_client: Client  = Depends(get_current_client),
    db:             Session = Depends(get_db),
):
    r = (
        db.query(Reservation)
        .options(selectinload(Reservation.table))
        .filter(Reservation.id == reservation_id, Reservation.client_id == current_client.id)
        .first()
    )
    if not r:
        raise HTTPException(404, detail="Rezerwacja nie istnieje.")
    if r.status == ReservationStatus.cancelled:
        raise HTTPException(400, detail="Ta rezerwacja jest już anulowana.")

    _ensure_client_can_cancel(r.date, r.start_time, cafe_tz(r.cafe_id, db))

    changed = db.query(Reservation).filter(
        Reservation.id == reservation_id, Reservation.client_id == current_client.id,
        Reservation.status == r.status,
    ).update({
        Reservation.status: ReservationStatus.cancelled, Reservation.cancelled_by: "client",
        Reservation.updated_at: utcnow(),
    }, synchronize_session=False)
    if changed != 1:
        db.rollback()
        raise HTTPException(400, detail="Rezerwacja ma już zmieniony status.")
    db.commit()
    db.refresh(r)
    cafe = db.get(Cafe, r.cafe_id)
    if cafe:
        background_tasks.add_task(cm.send, cm.reservation_cancelled(r, cafe, current_client.email, "client"))
    return _reservation_to_out(r)


# ══════════════════════════════════════════════════════════════════════════════
# MOJE REZERWACJE — połączony widok klienta, wszystkie kawiarnie naraz
# ══════════════════════════════════════════════════════════════════════════════

@router.get(
    "/client/mine",
    response_model=ClientReservationListOut,
    summary="Pobierz wszystkie rezerwacje zalogowanego klienta (wszystkie kawiarnie)",
)
def list_my_reservations(
    scope: Literal["upcoming", "history"] | None = Query(None),
    since: str | None = Query(None, pattern=DATE_PATTERN),
    limit:  int = Query(50, ge=1, le=200),
    offset: int = Query(0, ge=0),
    current_client: Client = Depends(get_current_client),
    db: Session = Depends(get_db),
):
    q = (db.query(Reservation).options(selectinload(Reservation.table))
         .filter(Reservation.client_id == current_client.id))
    if scope:
        if not since:
            raise HTTPException(400, detail="Brak parametru since.")
        cancelled = ReservationStatus("cancelled")
        if scope == "upcoming":
            q = q.filter(Reservation.status != cancelled, Reservation.date >= since)
        else:
            q = q.filter(or_(Reservation.status == cancelled, Reservation.date < since))
    q = q.order_by(Reservation.date.desc(), Reservation.start_time.desc(), Reservation.id.desc())
    rows, has_more = fetch_page(q, limit, offset)

    cafe_ids = {r.cafe_id for r in rows}
    cafes = {c.id: c for c in db.query(Cafe).filter(Cafe.id.in_(cafe_ids)).all()} if cafe_ids else {}
    tzs = cafe_tz_names(cafe_ids, db)

    result: list[ClientReservationOut] = []
    for r in rows:
        base = _reservation_to_out(r)
        cafe = cafes.get(r.cafe_id)
        result.append(ClientReservationOut(
            **base.model_dump(),
            cafe_name=cafe.cafe_name if cafe else "Nieznana kawiarnia",
            is_advanced=r.table_id is not None,
            time_zone=tzs.get(r.cafe_id),
        ))

    return ClientReservationListOut(reservations=result, has_more=has_more)

# ══════════════════════════════════════════════════════════════════════════════
# LISTA REZERWACJI (właściciel/pracownik)
# ══════════════════════════════════════════════════════════════════════════════

@router.get(
    "",
    response_model=ReservationListOut,
    summary="Pobierz rezerwacje (właściciel/pracownik)",
)
def list_reservations(
    date:          str | None = Query(None, pattern=DATE_PATTERN),
    date_from:     str | None = Query(None, pattern=DATE_PATTERN),
    date_to:       str | None = Query(None, pattern=DATE_PATTERN),
    status_filter: list[str] = Query(default=[], alias="status"),
    limit: int = Query(LIST_LIMIT, ge=1, le=LIST_LIMIT),
    cafe_id: str = Depends(get_current_cafe_id),
    db: Session = Depends(get_db),
):
    check_date_range(date_from, date_to)
    q = db.query(Reservation).options(selectinload(Reservation.table)).filter(Reservation.cafe_id == cafe_id)
    if date:
        q = q.filter(Reservation.date == date)
    if date_from:
        q = q.filter(Reservation.date >= date_from)
    if date_to:
        q = q.filter(Reservation.date <= date_to)
    if status_filter:
        try:
            q = q.filter(Reservation.status.in_([ReservationStatus(s) for s in status_filter]))
        except ValueError:
            raise HTTPException(400, detail=f"Nieprawidłowy status: {', '.join(status_filter)}")
    rows, has_more = fetch_page(q.order_by(Reservation.date, Reservation.start_time, Reservation.id), limit)
    return ReservationListOut(date=date, reservations=[_reservation_to_out(r) for r in rows], has_more=has_more)

# ══════════════════════════════════════════════════════════════════════════════
# ZMIANA STATUSU — akceptacja lub odrzucenie — WYŁĄCZNIE TRYB SIMPLE
# ══════════════════════════════════════════════════════════════════════════════

@router.patch(
    "/{reservation_id}/status",
    response_model=ReservationOut,
    summary="Akceptuj lub odrzuć rezerwację (tryb simple — właściciel/pracownik)",
)
def update_reservation_status(
    reservation_id: str,
    payload:        ReservationStatusUpdate,
    background_tasks: BackgroundTasks,
    cafe_id:        str = Depends(get_current_cafe_id),
    db:             Session = Depends(get_db),
):
    r = (
        db.query(Reservation)
        .filter(
            Reservation.id      == reservation_id,
            Reservation.cafe_id == cafe_id,
        )
        .first()
    )
    if not r:
        raise HTTPException(404, detail="Rezerwacja nie istnieje.")

    if r.status != ReservationStatus.pending:
        raise HTTPException(
            400,
            detail=f"Rezerwacja ma już status '{r.status}' i nie może być zmieniona.",
        )

    if payload.status not in (ReservationStatus.confirmed, ReservationStatus.cancelled):
        raise HTTPException(400, detail="Dozwolone statusy: confirmed, cancelled.")

    changed = db.query(Reservation).filter(
        Reservation.id == reservation_id, Reservation.cafe_id == cafe_id,
        Reservation.status == ReservationStatus.pending,
    ).update({
        Reservation.status: payload.status, Reservation.owner_note: payload.owner_note,
        Reservation.cancelled_by: "owner" if payload.status.value == "cancelled" else None,
        Reservation.updated_at: utcnow(),
    }, synchronize_session=False)
    if changed != 1:
        db.rollback()
        raise HTTPException(400, detail="Rezerwacja ma już zmieniony status.")

    db.commit()
    db.refresh(r)

    cafe = db.get(Cafe, cafe_id)
    if cafe and r.client_id and r.guest_email:
        mail = (cm.reservation_confirmed(r, cafe, r.guest_email)
                if r.status == ReservationStatus.confirmed
                else cm.reservation_cancelled(r, cafe, r.guest_email, "owner"))
        background_tasks.add_task(cm.send, mail)
    return _reservation_to_out(r)


# ══════════════════════════════════════════════════════════════════════════════
# TWORZENIE przez właściciela/pracownika (zaawansowane)
# ══════════════════════════════════════════════════════════════════════════════

@router.post(
    "",
    response_model=ReservationOut,
    status_code=status.HTTP_201_CREATED,
    summary="Utwórz rezerwację ręcznie (właściciel/pracownik; simple i advanced)",
)
def create_reservation(
    payload: ReservationIn,
    cafe_id: str = Depends(get_current_cafe_id),
    db:      Session = Depends(get_db),
):
    s = _get_or_create_settings(cafe_id, db)
    if not s.enabled:
        raise HTTPException(400, detail="System rezerwacji jest wyłączony.")

    _validate_not_in_past(payload.date, payload.start_time, cafe_tz(cafe_id, db))
    if s.mode == "advanced":
        if not payload.table_id:
            raise HTTPException(400, detail="Wybierz stolik.")
        chosen = db.query(CafeTable).filter(
            CafeTable.id == payload.table_id, CafeTable.settings_id == s.id,
        ).first()
        if not chosen:
            raise HTTPException(404, detail="Stolik nie istnieje.")
        table = _pick_free_table(s, chosen, payload.date, payload.start_time, payload.guests, db)
        table_id = table.id
    else:
        # Tryb simple nie przypisuje stolika ani nie sprawdza jego pojemności.
        table_id = None

    r = Reservation(
        table_id         = table_id,
        cafe_id          = cafe_id,
        date             = payload.date,
        start_time       = payload.start_time,
        guests           = payload.guests,
        guest_name       = payload.guest_name,
        guest_phone      = payload.guest_phone,
        guest_email      = payload.guest_email,
        comment          = payload.comment,
        client_id        = None,
        created_by_owner = True,
        status           = ReservationStatus.confirmed,
    )
    db.add(r)
    db.commit()
    db.refresh(r)
    return _reservation_to_out(r)


# ══════════════════════════════════════════════════════════════════════════════
# ANULOWANIE przez kawiarnię
# ══════════════════════════════════════════════════════════════════════════════

@router.post(
    "/{reservation_id}/cancel",
    response_model=ReservationOut,
    summary="Anuluj rezerwację jako kawiarnia (zostaje w historii jako odrzucona)",
)
def cancel_reservation_as_owner(
    reservation_id: str,
    background_tasks: BackgroundTasks,
    cafe_id:        str = Depends(get_current_cafe_id),
    db:             Session = Depends(get_db),
):
    r = (db.query(Reservation).options(selectinload(Reservation.table))
         .filter(Reservation.id == reservation_id, Reservation.cafe_id == cafe_id).first())
    if not r:
        raise HTTPException(404, detail="Rezerwacja nie istnieje.")
    if r.status == ReservationStatus.cancelled:
        raise HTTPException(400, detail="Ta rezerwacja jest już anulowana.")

    changed = db.query(Reservation).filter(
        Reservation.id == reservation_id, Reservation.cafe_id == cafe_id,
        Reservation.status == r.status,
    ).update({
        Reservation.status: ReservationStatus.cancelled, Reservation.cancelled_by: "owner",
        Reservation.updated_at: utcnow(),
    }, synchronize_session=False)
    if changed != 1:
        db.rollback()
        raise HTTPException(400, detail="Rezerwacja ma już zmieniony status.")
    db.commit()
    db.refresh(r)

    cafe = db.get(Cafe, cafe_id)
    if cafe and r.client_id and r.guest_email:
        background_tasks.add_task(cm.send, cm.reservation_cancelled(r, cafe, r.guest_email, "owner"))
    return _reservation_to_out(r)
