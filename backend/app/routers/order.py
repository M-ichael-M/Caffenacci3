from __future__ import annotations

from datetime import date as date_cls, datetime, timedelta
from decimal import Decimal

from fastapi import APIRouter, BackgroundTasks, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session, selectinload

from app.core.auth import get_current_cafe
from app.core.access import is_site_live
from app.core.database import get_db
from app.core.cafe_time import cafe_tz, cafe_now, cafe_today, cafe_datetime, cafe_tz_names
from app.core.opening_hours import to_minutes, from_minutes, effective_hours_fn, sessions_for
from app.core.page_cache import invalidate_cafe
from app.core.cache_purge import purge_urls, cafe_page_urls
from app.core.config import settings
from app.core.currency import cafe_currency, round_decimal
from app.core.time import utcnow
from app.core.employee_access import get_current_cafe_id
from app.core.loyalty_rules import compute_points
from app.core import customer_mail as cm
from app.core import cafe_notify as cn
from app.models.cafe import Cafe
from app.models.client import Client
from app.models.menu import MenuItem, MenuSection
from app.models.order import Order, OrderItem, OrderSettings, OrderStatus
from app.models.loyalty import ClientLoyalty, LoyaltyTransaction
from app.routers.client_auth import get_current_client
from app.routers.loyalty import (
    _get_or_create_settings as _get_loyalty_settings,
    _get_or_create_client_loyalty, _apply, SQL_INT_MAX,
)
from app.schemas.order import (
    OrderSettingsIn, OrderSettingsOut,
    ClientOrderIn,
    OrderStatusUpdate, OrderOut, OrderListOut,
    MAX_ORDER_DAYS_AHEAD, MAX_ORDER_UNITS, MAX_ACTIVE_ORDERS_PER_CAFE,
    ClientOrderOut, ClientOrderListOut,
)
from app.core.pagination import DATE_PATTERN, LIST_LIMIT, check_date_range, fetch_page


router = APIRouter(prefix="/orders", tags=["orders"])


def _get_or_create_settings(cafe_id: str, db: Session) -> OrderSettings:
    s = db.query(OrderSettings).filter(OrderSettings.cafe_id == cafe_id).first()
    if not s:
        s = OrderSettings(cafe_id=cafe_id)
        db.add(s)
        db.commit()
        db.refresh(s)
    return s


def _validate_order_date(date_str: str, tz) -> None:
    y, mo, d = date_str.split("-")
    target = date_cls(int(y), int(mo), int(d))
    today = cafe_today(tz)
    if target < today:
        raise HTTPException(400, detail="Nie można zamawiać na przeszłą datę.")
    if target > today + timedelta(days=MAX_ORDER_DAYS_AHEAD):
        raise HTTPException(
            400,
            detail=f"Zamówienia można składać maksymalnie {MAX_ORDER_DAYS_AHEAD} dni do przodu.",
        )


# ── Walidacja godzin pracy kawiarni (z uwzględnieniem wyjątków) ─────────────
# Zamówienie można złożyć tylko na godzinę mieszczącą się w oknie pracy
# kawiarni pomniejszonym o 15-minutowy bufor z obu stron: pierwsze możliwe
# zamówienie to 15 min po otwarciu, ostatnie — 15 min przed zamknięciem.
# Wyjątek godzinowy z profilu kawiarni (ten sam, co na wizytówce) ma zawsze
# pierwszeństwo przed planem tygodniowym.

ORDER_TIME_BUFFER_MINUTES = 15
ORDER_LEAD_MINUTES = 15  # minimalny odstęp od "teraz" dla zamówień na dzisiaj


def _validate_order_time(cafe_id: str, date_str: str, start_time: str, db: Session, tz) -> None:
    sessions = sessions_for(date_str, effective_hours_fn(cafe_id, db))
    if not sessions:
        raise HTTPException(400, detail="Kawiarnia jest zamknięta w wybranym dniu.")

    buf = ORDER_TIME_BUFFER_MINUTES
    windows = [(a + buf, b - buf) for a, b in sessions if b - a > 2 * buf]
    if not windows:
        raise HTTPException(
            400,
            detail="Kawiarnia jest czynna zbyt krótko w tym dniu, aby przyjąć zamówienie.",
        )

    requested = to_minutes(start_time)
    if not any(a <= requested <= b for a, b in windows):
        text = " oraz ".join(f"od {from_minutes(max(a, 0))} do {from_minutes(b)}" for a, b in windows)
        raise HTTPException(
            400,
            detail=f"Zamówienia na ten dzień przyjmujemy {text}.",
        )

    now = cafe_now(tz)
    if date_str == now.date().isoformat():
        earliest = now.hour * 60 + now.minute + ORDER_LEAD_MINUTES
        if earliest >= 1440 or earliest > max(b for _, b in windows):
            raise HTTPException(
                400,
                detail="Na dzisiaj nie można już złożyć zamówienia — wybierz inną datę.",
            )
        if requested < earliest:
            raise HTTPException(
                400,
                detail=f"Na dzisiaj najwcześniejsza możliwa godzina odbioru to {from_minutes(earliest)}.",
            )


def _resolve_item(cafe_id: str, item_in, db: Session) -> tuple[str, float]:
    """Resolve every order line to an available item in this cafe's menu."""
    if not item_in.menu_item_id:
        raise HTTPException(400, detail="Każda pozycja zamówienia musi pochodzić z menu.")

    mi = (
        db.query(MenuItem)
        .join(MenuSection, MenuItem.section_id == MenuSection.id)
        .filter(MenuItem.id == item_in.menu_item_id, MenuSection.cafe_id == cafe_id)
        .first()
    )
    if not mi:
        raise HTTPException(400, detail="Pozycja nie istnieje w menu tej kawiarni.")
    if mi.is_unavailable:
        raise HTTPException(400, detail="Ta pozycja jest obecnie niedostępna.")
    if not mi.variants:
        if item_in.variant_id:
            raise HTTPException(400, detail="Wybrany wariant nie jest już dostępny.")
        return mi.name, mi.price
    if not item_in.variant_id:
        raise HTTPException(400, detail=f"Wybierz wariant pozycji „{mi.name}”.")
    variant = next((v for v in mi.variants if v.id == item_in.variant_id), None)
    if not variant:
        raise HTTPException(400, detail="Wybrany wariant nie jest już dostępny.")
    suffix = f" ({variant.name})"
    return mi.name[:200 - len(suffix)] + suffix, variant.price


def _fill_items(order: Order, items_in, cafe_id: str, currency: str, db: Session) -> None:
    """Pozycje + suma, zaokrąglone wg wykładnika waluty kawiarni (JPY/KRW/VND = 0 miejsc)."""
    total = Decimal(0)
    for item_in in items_in:
        name, price = _resolve_item(cafe_id, item_in, db)
        price_d = round_decimal(price, currency)
        total += price_d * item_in.quantity
        order.items.append(OrderItem(
            menu_item_id=item_in.menu_item_id,
            name=name,
            price=float(price_d),
            quantity=item_in.quantity,
        ))
    order.total_value = float(round_decimal(total, currency))


CLIENT_CANCEL_DEADLINE_MINUTES = 30


def _ensure_client_can_cancel(date_str: str, start_time: str, tz) -> None:
    """Klient może anulować najpóźniej 30 minut przed godziną odbioru."""
    start_dt = cafe_datetime(date_str, start_time, tz)
    if cafe_now(tz) > start_dt - timedelta(minutes=CLIENT_CANCEL_DEADLINE_MINUTES):
        raise HTTPException(
            400,
            detail=f"Zamówienie można anulować najpóźniej {CLIENT_CANCEL_DEADLINE_MINUTES} minut przed godziną odbioru.",
        )


# ══════════════════════════════════════════════════════════════════════════════
# USTAWIENIA
# ══════════════════════════════════════════════════════════════════════════════

@router.get("/settings", response_model=OrderSettingsOut,
            summary="Pobierz ustawienia zamówień")
def get_settings(
    current_cafe: Cafe    = Depends(get_current_cafe),
    db:           Session = Depends(get_db),
):
    return db.query(OrderSettings).filter(OrderSettings.cafe_id == current_cafe.id).first() or OrderSettings(
        id=f"default-{current_cafe.id}", cafe_id=current_cafe.id, enabled=False, notify_email=False
    )


@router.put("/settings", response_model=OrderSettingsOut,
            summary="Włącz / wyłącz przyjmowanie zamówień")
def save_settings(
    payload:      OrderSettingsIn,
    current_cafe: Cafe    = Depends(get_current_cafe),
    db:           Session = Depends(get_db),
):
    s = _get_or_create_settings(current_cafe.id, db)
    s.enabled = payload.enabled
    if payload.notify_email is not None:
        s.notify_email = payload.notify_email
    db.commit()
    db.refresh(s)
    invalidate_cafe(current_cafe.id, touch=False)
    purge_urls(cafe_page_urls(current_cafe.slug, settings.PUBLIC_SITE_URL))
    return s


# ══════════════════════════════════════════════════════════════════════════════
# PUBLICZNY ENDPOINT TWORZENIA ZAMÓWIEŃ USUNIĘTY
# Strona klienta używa uwierzytelnionego endpointu /client/{cafe_id}.
# ══════════════════════════════════════════════════════════════════════════════
# ══════════════════════════════════════════════════════════════════════════════
# ZAMÓWIENIE OD ZALOGOWANEGO KLIENTA — wygenerowana strona kawiarni
# ══════════════════════════════════════════════════════════════════════════════
# client_nick / client_id NIE są przyjmowane z ciała żądania — pochodzą
# z tokenu JWT klienta, dzięki czemu nie da się złożyć zamówienia "pod kogoś".

@router.post(
    "/client/{cafe_id}",
    response_model=OrderOut,
    status_code=status.HTTP_201_CREATED,
    summary="Złóż zamówienie jako zalogowany klient",
)
def create_order_as_client(
    cafe_id: str,
    payload: ClientOrderIn,
    background_tasks: BackgroundTasks,
    current_client: Client  = Depends(get_current_client),
    db:             Session = Depends(get_db),
):
    cafe = db.query(Cafe).filter(Cafe.id == cafe_id).first()
    if not cafe:
        raise HTTPException(404, detail="Kawiarnia nie istnieje.")
    if not is_site_live(cafe_id, db):
        raise HTTPException(404, detail="Ta strona nie jest obecnie publicznie dostępna.")

    settings = db.query(OrderSettings).filter(OrderSettings.cafe_id == cafe_id).first()
    if not settings or not settings.enabled:
        raise HTTPException(400, detail="Ta kawiarnia nie przyjmuje zamówień online.")

    tz = cafe_tz(cafe_id, db)
    _validate_order_date(payload.date, tz)
    _validate_order_time(cafe_id, payload.date, payload.start_time, db, tz)

    if sum(item.quantity for item in payload.items) > MAX_ORDER_UNITS:
        raise HTTPException(400, detail="Zamówienie może zawierać maksymalnie 20 sztuk.")

    # A write lock on the client serializes concurrent creations for this account.
    # UPDATE also acquires a write lock on SQLite, where FOR UPDATE is ignored.
    db.query(Client).filter(Client.id == current_client.id).update(
        {Client.id: Client.id}, synchronize_session=False,
    )
    active = db.query(Order).filter(
        Order.cafe_id == cafe_id, Order.client_id == current_client.id,
        Order.status == OrderStatus.pending,
    ).count()
    if active >= MAX_ACTIVE_ORDERS_PER_CAFE:
        db.rollback()
        raise HTTPException(409, detail="Masz już 3 aktywne zamówienia w tej kawiarni.")

    currency = cafe_currency(cafe_id, db)
    order = Order(
        cafe_id     = cafe_id,
        client_nick = current_client.nick,
        client_id   = current_client.id,
        comment     = (payload.comment or "").strip() or None,
        date        = payload.date,
        start_time  = payload.start_time,
        currency    = currency,
        status      = OrderStatus.pending,
    )
    _fill_items(order, payload.items, cafe_id, currency, db)

    db.add(order)
    db.commit()
    db.refresh(order)
    background_tasks.add_task(cm.send, cm.order_pending(order, cafe, current_client.email))
    background_tasks.add_task(cm.send, cn.new_order_mail(order, cafe, db))
    return order


# ══════════════════════════════════════════════════════════════════════════════
# MOJE ZAMÓWIENIA — połączony widok klienta, wszystkie kawiarnie naraz
# ══════════════════════════════════════════════════════════════════════════════

@router.get(
    "/client/mine",
    response_model=ClientOrderListOut,
    summary="Pobierz wszystkie zamówienia zalogowanego klienta (wszystkie kawiarnie)",
)
def list_my_orders(
    status_filter: list[str] = Query(default=[], alias="status"),
    limit:  int = Query(50, ge=1, le=200),
    offset: int = Query(0, ge=0),
    current_client: Client = Depends(get_current_client),
    db: Session = Depends(get_db),
):
    q = (db.query(Order).options(selectinload(Order.items))
         .filter(Order.client_id == current_client.id))
    if status_filter:
        try:
            q = q.filter(Order.status.in_([OrderStatus(s) for s in status_filter]))
        except ValueError:
            raise HTTPException(400, detail="Nieprawidłowy status.")
    q = q.order_by(Order.created_at.desc(), Order.id.desc())
    rows, has_more = fetch_page(q, limit, offset)

    cafe_ids = {o.cafe_id for o in rows}
    cafes = {c.id: c for c in db.query(Cafe).filter(Cafe.id.in_(cafe_ids)).all()} if cafe_ids else {}
    tzs = cafe_tz_names(cafe_ids, db)

    result = [
        ClientOrderOut(
            **OrderOut.model_validate(o).model_dump(),
            cafe_name=(cafes.get(o.cafe_id).cafe_name if cafes.get(o.cafe_id) else "Nieznana kawiarnia"),
            time_zone=tzs.get(o.cafe_id),
        )
        for o in rows
    ]
    return ClientOrderListOut(orders=result, has_more=has_more)


# ══════════════════════════════════════════════════════════════════════════════
# ANULOWANIE przez klienta (najpóźniej 30 min przed odbiorem)
# ══════════════════════════════════════════════════════════════════════════════

@router.post(
    "/client/{order_id}/cancel",
    response_model=OrderOut,
    summary="Anuluj własne zamówienie (najpóźniej 30 min przed odbiorem)",
)
def cancel_order_as_client(
    order_id: str,
    background_tasks: BackgroundTasks,
    current_client: Client  = Depends(get_current_client),
    db:             Session = Depends(get_db),
):
    order = (
        db.query(Order).options(selectinload(Order.items))
        .filter(Order.id == order_id, Order.client_id == current_client.id)
        .first()
    )
    if not order:
        raise HTTPException(404, detail="Zamówienie nie istnieje.")
    if order.status != OrderStatus.pending:
        raise HTTPException(
            400,
            detail=f"Zamówienie ma już status '{order.status}' i nie może być anulowane.",
        )

    _ensure_client_can_cancel(order.date, order.start_time, cafe_tz(order.cafe_id, db))

    changed = db.query(Order).filter(
        Order.id == order_id, Order.client_id == current_client.id, Order.status == OrderStatus.pending,
    ).update({
        Order.status: OrderStatus.cancelled, Order.cancelled_by: "client", Order.updated_at: utcnow(),
    }, synchronize_session=False)
    if changed != 1:
        db.rollback()
        raise HTTPException(400, detail="Zamówienie ma już zmieniony status.")
    db.commit()
    db.refresh(order)
    cafe = db.get(Cafe, order.cafe_id)
    if cafe:
        background_tasks.add_task(cm.send, cm.order_cancelled(order, cafe, current_client.email, "client"))
    return order


# ══════════════════════════════════════════════════════════════════════════════
# LISTA ZAMÓWIEŃ (właściciel/pracownik) — chronologicznie wg daty i godziny
# ══════════════════════════════════════════════════════════════════════════════

@router.get("", response_model=OrderListOut, summary="Pobierz zamówienia (właściciel/pracownik)")
def list_orders(
    status_filter: list[str] = Query(default=[], alias="status"),
    date_from: str | None = Query(None, pattern=DATE_PATTERN),
    date_to:   str | None = Query(None, pattern=DATE_PATTERN),
    limit: int = Query(LIST_LIMIT, ge=1, le=LIST_LIMIT),
    cafe_id: str = Depends(get_current_cafe_id),
    db: Session = Depends(get_db),
):
    check_date_range(date_from, date_to)
    q = db.query(Order).options(selectinload(Order.items)).filter(Order.cafe_id == cafe_id)
    if status_filter:
        try:
            q = q.filter(Order.status.in_([OrderStatus(s) for s in status_filter]))
        except ValueError:
            raise HTTPException(400, detail=f"Nieprawidłowy status: {', '.join(status_filter)}")
    if date_from:
        q = q.filter(Order.date >= date_from)
    if date_to:
        q = q.filter(Order.date <= date_to)
    rows, has_more = fetch_page(q.order_by(Order.date, Order.start_time, Order.id), limit)
    return OrderListOut(orders=rows, has_more=has_more)


# ══════════════════════════════════════════════════════════════════════════════
# ZMIANA STATUSU — realizacja lub anulowanie (właściciel/pracownik)
# ══════════════════════════════════════════════════════════════════════════════

@router.patch("/{order_id}/status", response_model=OrderOut,
              summary="Oznacz zamówienie jako zrealizowane lub anuluj (właściciel/pracownik)")
def update_order_status(
    order_id: str,
    payload: OrderStatusUpdate,
    background_tasks: BackgroundTasks,
    cafe_id: str = Depends(get_current_cafe_id),
    db: Session = Depends(get_db),
):
    order = (
        db.query(Order).options(selectinload(Order.items))
        .filter(Order.id == order_id, Order.cafe_id == cafe_id).first()
    )
    if not order:
        raise HTTPException(404, detail="Zamówienie nie istnieje.")
    if order.status != OrderStatus.pending:
        raise HTTPException(400, detail=f"Zamówienie ma już status '{order.status}' i nie może być zmienione.")
    from app.schemas.order import OrderStatusEnum
    if payload.status not in (OrderStatusEnum.completed, OrderStatusEnum.cancelled):
        raise HTTPException(400, detail="Dozwolone statusy: completed, cancelled.")

    if payload.status == OrderStatusEnum.completed and order.client_id:
        code = (payload.loyalty_code or "").strip().upper()
        if not code:
            raise HTTPException(400, detail="Aby zrealizować zamówienie, podaj kod klienta.")
        client = db.query(Client).filter(Client.loyalty_code == code).first()
        if not client or client.id != order.client_id:
            raise HTTPException(400, detail="Podany kod nie należy do klienta, który złożył to zamówienie.")

    points_awarded: int | None = None
    earned = 0
    if payload.status == OrderStatusEnum.completed and payload.award_points:
        if not order.client_id:
            raise HTTPException(400, detail="To zamówienie nie jest powiązane z kontem klienta — nie można naliczyć punktów.")

        loyalty_settings = _get_loyalty_settings(cafe_id, db, create=False)
        if not loyalty_settings.enabled or loyalty_settings.mode != "points":
            raise HTTPException(400, detail="Ta kawiarnia nie korzysta z punktowego programu lojalnościowego.")

        # Reguła punktów jest w walucie kawiarni — po zmianie waluty stare zamówienie
        # (w starej walucie) nie może być przeliczone tą regułą.
        if order.currency != cafe_currency(cafe_id, db):
            raise HTTPException(400, detail="Zamówienie jest w innej walucie niż obecna waluta kawiarni — nie można naliczyć punktów.")

        earned = compute_points(
            order.total_value, order.currency,
            loyalty_settings.points_per_amount, loyalty_settings.points_amount_unit,
        )

    # Tylko jedno żądanie może zmienić pending. Punkty zapisujemy w tej samej transakcji.
    changed = db.query(Order).filter(
        Order.id == order_id, Order.cafe_id == cafe_id, Order.status == OrderStatus.pending,
    ).update({
        Order.status: payload.status.value,
        Order.cancelled_by: "owner" if payload.status == OrderStatusEnum.cancelled else None,
        Order.updated_at: utcnow(),
    }, synchronize_session=False)
    if changed != 1:
        db.rollback()
        raise HTTPException(400, detail="Zamówienie ma już zmieniony status.")

    if payload.status == OrderStatusEnum.completed and payload.award_points:
        if earned > 0:
            cl = _get_or_create_client_loyalty(cafe_id, order.client_id, db, commit=False)
            if earned > SQL_INT_MAX or not _apply(
                db, cl,
                guard=ClientLoyalty.points <= SQL_INT_MAX - earned,
                points=ClientLoyalty.points + earned,
            ):
                db.rollback()
                raise HTTPException(400, detail="Przyznanie tylu punktów przekroczyłoby maksymalne saldo klienta.")
            db.add(LoyaltyTransaction(
                cafe_id=cafe_id, client_id=order.client_id, kind="earn_points",
                description=f"Zamówienie: {order.total_value} {order.currency}",
                points_delta=earned, currency=order.currency,
            ))
        points_awarded = earned

    db.commit()
    db.refresh(order)

    email = db.query(Client.email).filter(Client.id == order.client_id).scalar() if order.client_id else None
    cafe = db.get(Cafe, cafe_id)
    if email and cafe:
        mail = (cm.order_completed(order, cafe, email, points_awarded)
                if payload.status == OrderStatusEnum.completed
                else cm.order_cancelled(order, cafe, email, "owner"))
        background_tasks.add_task(cm.send, mail)

    out = OrderOut.model_validate(order)
    out.points_awarded = points_awarded
    return out
