from __future__ import annotations

from datetime import datetime


from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import func, update
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session, selectinload

from app.core.auth import get_current_cafe
from app.core.database import get_db
from app.core.time import utcnow
from app.core.employee_access import get_current_cafe_id
from app.core.page_cache import invalidate_cafe
from app.core.cache_purge import purge_urls, cafe_page_urls
from app.core.config import settings
from app.core.currency import cafe_currency, round_decimal
from app.core.loyalty_rules import DEFAULT_POINTS, default_unit, compute_points
from app.core.images import logo_url as versioned_logo_url
from app.models.cafe import Cafe
from app.models.cafe_profile import CafeProfile
from app.models.client import Client
from app.models.loyalty import (
    LoyaltySettings, LoyaltyReward, ClientLoyalty, LoyaltyTransaction,
)
from app.routers.client_auth import get_current_client
from app.schemas.loyalty import (
    LoyaltySettingsIn, LoyaltySettingsOut,
    LoyaltyLookupOut, LoyaltyEarnIn, LoyaltyRedeemIn, LoyaltyStampActionIn,
    LoyaltyBalanceOut, ClientLoyaltyCodeOut,
    ClientCafeLoyaltyOut, ClientCafeLoyaltyListOut,
    ClientLoyaltyBalanceOut, LoyaltyImpactOut,
)

SQL_INT_MAX = 2_147_483_647   # upper bound for Integer columns (points, points_delta)

router = APIRouter(prefix="/loyalty", tags=["loyalty"])


def _get_or_create_settings(cafe_id: str, db: Session, *, create: bool = True) -> LoyaltySettings:
    s = (
        db.query(LoyaltySettings)
        .options(selectinload(LoyaltySettings.rewards))
        .filter(LoyaltySettings.cafe_id == cafe_id)
        .first()
    )
    if s:
        return s
    unit = default_unit(cafe_currency(cafe_id, db))
    if create:
        s = LoyaltySettings(cafe_id=cafe_id, points_per_amount=DEFAULT_POINTS, points_amount_unit=unit)
        db.add(s)
        db.commit()
        db.refresh(s)
        s = (
            db.query(LoyaltySettings)
            .options(selectinload(LoyaltySettings.rewards))
            .filter(LoyaltySettings.id == s.id)
            .first()
        )
        return s
    return LoyaltySettings(
        id=f"default-{cafe_id}", cafe_id=cafe_id,
        enabled=False, mode="points", stamps_max=10,
        points_per_amount=DEFAULT_POINTS, points_amount_unit=unit, rewards=[],
    )


def _get_or_create_client_loyalty(
    cafe_id: str, client_id: str, db: Session, *, commit: bool = True,
) -> ClientLoyalty:
    q = db.query(ClientLoyalty).filter(
        ClientLoyalty.cafe_id == cafe_id, ClientLoyalty.client_id == client_id)
    cl = q.first()
    if not cl:
        if not commit:
            try:
                with db.begin_nested():
                    db.add(ClientLoyalty(cafe_id=cafe_id, client_id=client_id))
                    db.flush()
            except IntegrityError:  # równoległe utworzenie salda
                pass
            return q.first()
        db.add(ClientLoyalty(cafe_id=cafe_id, client_id=client_id))
        try:
            db.commit()
        except IntegrityError:  # uq_client_loyalty_cafe_client — ktoś był szybszy
            db.rollback()
    return q.first()


def _apply(db: Session, cl: ClientLoyalty, *, guard, **values) -> bool:
    """Atomowa zmiana salda: guard jest sprawdzany w samym UPDATE."""
    res = db.execute(
        update(ClientLoyalty)
        .where(ClientLoyalty.id == cl.id, guard)
        .values(updated_at=utcnow(), **values)
        .execution_options(synchronize_session=False)
    )
    return res.rowcount == 1


def _find_client_by_code(code: str, db: Session) -> Client:
    client = db.query(Client).filter(Client.loyalty_code == code.strip().upper()).first()
    if not client:
        raise HTTPException(404, detail="Nie znaleziono użytkownika o podanym kodzie lojalnościowym.")
    return client


def _mode_impact(db: Session, cafe_id: str, old_mode: str, new_mode: str) -> LoyaltyImpactOut:
    clients = total = 0
    if old_mode != new_mode:
        col = ClientLoyalty.points if old_mode == "points" else ClientLoyalty.stamps
        clients, total = (
            db.query(func.count(ClientLoyalty.id), func.coalesce(func.sum(col), 0))
            .filter(ClientLoyalty.cafe_id == cafe_id, col > 0)
            .one()
        )
    return LoyaltyImpactOut(
        from_mode=old_mode, to_mode=new_mode, clients=int(clients), total=int(total),
    )


def _migrate_balances(
    db: Session, cafe_id: str, old_mode: str, new_mode: str,
    how: str, rate: int | None, stamps_max: int,
) -> None:
    """Zeruje stary system u wszystkich klientów kawiarni; przy 'convert' przelicza
    saldo na nowy system. Bez commitu — robi go wołający (jedna transakcja z ustawieniami)."""
    now = utcnow()
    currency = cafe_currency(cafe_id, db)
    rows = db.query(ClientLoyalty).filter(ClientLoyalty.cafe_id == cafe_id).all()
    for cl in rows:
        old_points, old_stamps = cl.points, cl.stamps
        old = cl.points if old_mode == "points" else cl.stamps
        cl.points = 0
        cl.stamps = 0
        if how == "convert" and old > 0 and rate:
            if new_mode == "stamps":
                cl.stamps = min(old // rate, stamps_max)      # nadwyżka przepada
            else:
                cl.points = min(old * rate, SQL_INT_MAX)
        cl.updated_at = now
        if cl.points != old_points or cl.stamps != old_stamps:
            db.add(LoyaltyTransaction(
                cafe_id=cafe_id, client_id=cl.client_id, kind="mode_change",
                description=f"{old_mode} -> {new_mode} ({how})",
                points_delta=cl.points - old_points, stamps_delta=cl.stamps - old_stamps,
                currency=currency,
            ))


@router.get("/history", summary="Historia operacji lojalnościowych właściciela")
def loyalty_history(
    current_cafe: Cafe = Depends(get_current_cafe),
    db: Session = Depends(get_db),
    offset: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=100),
):
    query = db.query(LoyaltyTransaction).filter(LoyaltyTransaction.cafe_id == current_cafe.id)
    total = query.count()
    rows = (db.query(LoyaltyTransaction, Client.nick)
            .outerjoin(Client, Client.id == LoyaltyTransaction.client_id)
            .filter(LoyaltyTransaction.cafe_id == current_cafe.id)
            .order_by(LoyaltyTransaction.created_at.desc(), LoyaltyTransaction.id.desc())
            .offset(offset).limit(limit).all())
    return {
        "total": total,
        "items": [{
            "id": tx.id, "client_nick": nick, "kind": tx.kind,
            "description": tx.description, "points_delta": tx.points_delta,
            "stamps_delta": tx.stamps_delta, "currency": tx.currency,
            "created_at": tx.created_at.isoformat() + "Z",
        } for tx, nick in rows],
    }


# ══════════════════════════════════════════════════════════════════════════════
# USTAWIENIA (właściciel)
# ══════════════════════════════════════════════════════════════════════════════

@router.get("/settings", response_model=LoyaltySettingsOut,
            summary="Pobierz ustawienia programu lojalnościowego (odczyt — właściciel/pracownik)")
def get_settings(
    cafe_id: str = Depends(get_current_cafe_id),
    db:      Session = Depends(get_db),
):
    return _get_or_create_settings(cafe_id, db, create=False)


@router.post("/settings/impact", response_model=LoyaltyImpactOut,
             summary="Ilu klientów dotknie zmiana trybu programu (bez zapisu)")
def settings_impact(
    payload:      LoyaltySettingsIn,
    current_cafe: Cafe    = Depends(get_current_cafe),
    db:           Session = Depends(get_db),
):
    s = _get_or_create_settings(current_cafe.id, db, create=False)
    if s.enabled and not payload.enabled:
        other_mode = "stamps" if s.mode == "points" else "points"
        return _mode_impact(db, current_cafe.id, s.mode, other_mode)
    return _mode_impact(db, current_cafe.id, s.mode, payload.mode)


@router.put("/settings", response_model=LoyaltySettingsOut,
            summary="Zapisz ustawienia programu lojalnościowego")
def save_settings(
    payload:      LoyaltySettingsIn,
    current_cafe: Cafe    = Depends(get_current_cafe),
    db:           Session = Depends(get_db),
):
    s = _get_or_create_settings(current_cafe.id, db)

    disabling = s.enabled and not payload.enabled
    if disabling:
        if not payload.confirm_disable:
            raise HTTPException(409, detail="Potwierdź wyłączenie programu i wyzerowanie sald.")
        balances = (db.query(ClientLoyalty)
                    .filter(ClientLoyalty.cafe_id == current_cafe.id)
                    .filter((ClientLoyalty.points != 0) | (ClientLoyalty.stamps != 0)).all())
        currency = cafe_currency(current_cafe.id, db)
        for balance in balances:
            db.add(LoyaltyTransaction(
                cafe_id=current_cafe.id, client_id=balance.client_id, kind="program_disabled",
                points_delta=-balance.points, stamps_delta=-balance.stamps, currency=currency,
            ))
        db.execute(
            update(ClientLoyalty)
            .where(ClientLoyalty.cafe_id == current_cafe.id)
            .values(points=0, stamps=0, updated_at=utcnow())
            .execution_options(synchronize_session=False)
        )
    impact = _mode_impact(db, current_cafe.id, s.mode, payload.mode) if not disabling else None
    if impact and impact.clients > 0:
        if payload.migration is None:
            raise HTTPException(
                409,
                detail=f"Zmiana systemu wpłynie na {impact.clients} klientów z saldem. "
                       "Wybierz wyzerowanie sald albo konwersję.",
            )
        if payload.migration == "convert" and not payload.convert_rate:
            raise HTTPException(400, detail="Podaj przelicznik konwersji.")
        _migrate_balances(
            db, current_cafe.id, s.mode, payload.mode,
            payload.migration, payload.convert_rate, payload.stamps_max,
        )

    s.enabled            = payload.enabled
    s.mode               = payload.mode
    s.stamps_max         = payload.stamps_max
    s.stamps_earn_desc   = payload.stamps_earn_desc
    s.stamps_reward_desc = payload.stamps_reward_desc
    if payload.points_per_amount is not None:
        s.points_per_amount = payload.points_per_amount
    if payload.points_amount_unit is not None:
        s.points_amount_unit = payload.points_amount_unit
    s.updated_at         = utcnow()

    # Nagrody — replace-all (analogicznie do menu)
    db.query(LoyaltyReward).filter(LoyaltyReward.settings_id == s.id).delete()
    for r in payload.rewards:
        db.add(LoyaltyReward(
            settings_id=s.id,
            name=r.name,
            cost_points=r.cost_points,
            position=r.position,
        ))

    db.commit()
    invalidate_cafe(current_cafe.id, touch=False)
    purge_urls(cafe_page_urls(current_cafe.slug, settings.PUBLIC_SITE_URL))
    return _get_or_create_settings(current_cafe.id, db)


# ══════════════════════════════════════════════════════════════════════════════
# KASA — wyszukanie klienta po kodzie lojalnościowym (właściciel / pracownik)
# ══════════════════════════════════════════════════════════════════════════════

@router.get("/lookup/{loyalty_code}", response_model=LoyaltyLookupOut,
            summary="Wyszukaj klienta po kodzie lojalnościowym")
def lookup_client(
    loyalty_code: str,
    cafe_id:      str = Depends(get_current_cafe_id),
    db:           Session = Depends(get_db),
):
    settings = _get_or_create_settings(cafe_id, db, create=False)
    if not settings.enabled:
        raise HTTPException(400, detail="Program lojalnościowy jest wyłączony.")

    client = _find_client_by_code(loyalty_code, db)
    cl = (
        db.query(ClientLoyalty)
        .filter(ClientLoyalty.cafe_id == cafe_id, ClientLoyalty.client_id == client.id)
        .first()
    )

    return LoyaltyLookupOut(
        client_nick=client.nick,
        full_name=client.full_name,
        loyalty_code=client.loyalty_code,
        mode=settings.mode,
        points=cl.points if cl else 0,
        stamps=cl.stamps if cl else 0,
        stamps_max=settings.stamps_max,
        rewards=settings.rewards,
    )


# ══════════════════════════════════════════════════════════════════════════════
# PUNKTY — doliczenie za transakcję / wymiana na nagrodę
# ══════════════════════════════════════════════════════════════════════════════

@router.post("/earn", response_model=LoyaltyBalanceOut,
             summary="Dolicz punkty za kwotę transakcji zgodnie z regułą programu")
def earn_points(
    payload: LoyaltyEarnIn,
    cafe_id: str = Depends(get_current_cafe_id),
    db:      Session = Depends(get_db),
):
    currency = cafe_currency(cafe_id, db)
    settings = _get_or_create_settings(cafe_id, db)
    if not settings.enabled or settings.mode != "points":
        raise HTTPException(400, detail="Ta kawiarnia nie korzysta z punktowego programu lojalnościowego.")

    client = _find_client_by_code(payload.loyalty_code, db)
    try:
        amount = round_decimal(payload.amount, currency)
        earned = compute_points(amount, currency, settings.points_per_amount, settings.points_amount_unit)
    except ArithmeticError:   # decimal.InvalidOperation: absurdly large amount
        raise HTTPException(400, detail="Kwota jest zbyt duża.")
    if earned == 0:
        raise HTTPException(400, detail="Kwota jest zbyt niska, aby naliczyć punkty.")

    cl = _get_or_create_client_loyalty(cafe_id, client.id, db)

    # Validate points, not the amount: each transaction and the balance must fit in Integer.
    if earned > SQL_INT_MAX or not _apply(
        db, cl,
        guard=ClientLoyalty.points <= SQL_INT_MAX - earned,
        points=ClientLoyalty.points + earned,
    ):
        db.rollback()
        raise HTTPException(400, detail="Przyznanie tylu punktów przekroczyłoby maksymalne saldo klienta.")

    db.add(LoyaltyTransaction(
        cafe_id=cafe_id, client_id=client.id, kind="earn_points",
        description=f"{amount} {currency}",
        points_delta=earned, currency=currency,
    ))
    db.commit()
    db.refresh(cl)

    return LoyaltyBalanceOut(
        client_nick=client.nick, mode=settings.mode,
        points=cl.points, stamps=cl.stamps, stamps_max=settings.stamps_max,
    )


@router.post("/redeem", response_model=LoyaltyBalanceOut,
             summary="Wymień punkty klienta na nagrodę")
def redeem_reward(
    payload: LoyaltyRedeemIn,
    cafe_id: str = Depends(get_current_cafe_id),
    db:      Session = Depends(get_db),
):
    currency = cafe_currency(cafe_id, db)
    settings = _get_or_create_settings(cafe_id, db)
    if not settings.enabled or settings.mode != "points":
        raise HTTPException(400, detail="Ta kawiarnia nie korzysta z punktowego programu lojalnościowego.")

    reward = next((r for r in settings.rewards if r.id == payload.reward_id), None)
    if not reward:
        raise HTTPException(404, detail="Nagroda nie istnieje.")

    client = _find_client_by_code(payload.loyalty_code, db)
    cl = _get_or_create_client_loyalty(cafe_id, client.id, db)

    if not _apply(
        db, cl,
        guard=ClientLoyalty.points >= reward.cost_points,
        points=ClientLoyalty.points - reward.cost_points,
    ):
        db.rollback()
        db.refresh(cl)
        raise HTTPException(
            400,
            detail=f"Za mało punktów — potrzeba {reward.cost_points}, dostępne {cl.points}.",
        )

    db.add(LoyaltyTransaction(
        cafe_id=cafe_id, client_id=client.id, kind="redeem_points",
        description=reward.name,
        points_delta=-reward.cost_points, currency=currency,
    ))
    db.commit()
    db.refresh(cl)

    return LoyaltyBalanceOut(
        client_nick=client.nick, mode=settings.mode,
        points=cl.points, stamps=cl.stamps, stamps_max=settings.stamps_max,
    )


# ══════════════════════════════════════════════════════════════════════════════
# PIECZĄTKI CYFROWE
# ══════════════════════════════════════════════════════════════════════════════

@router.post("/stamp/add", response_model=LoyaltyBalanceOut,
             summary="Dodaj kolejną pieczątkę klientowi")
def add_stamp(
    payload: LoyaltyStampActionIn,
    cafe_id: str = Depends(get_current_cafe_id),
    db:      Session = Depends(get_db),
):
    currency = cafe_currency(cafe_id, db)
    settings = _get_or_create_settings(cafe_id, db)
    if not settings.enabled or settings.mode != "stamps":
        raise HTTPException(400, detail="Ta kawiarnia nie korzysta z systemu pieczątek.")

    client = _find_client_by_code(payload.loyalty_code, db)
    cl = _get_or_create_client_loyalty(cafe_id, client.id, db)

    if not _apply(
        db, cl,
        guard=ClientLoyalty.stamps < settings.stamps_max,
        stamps=ClientLoyalty.stamps + 1,
    ):
        db.rollback()
        raise HTTPException(400, detail="Karta jest już zapełniona — użyj opcji „Zeruj”.")

    db.add(LoyaltyTransaction(
        cafe_id=cafe_id, client_id=client.id, kind="add_stamp",
        stamps_delta=1, currency=currency,
    ))
    db.commit()
    db.refresh(cl)

    return LoyaltyBalanceOut(
        client_nick=client.nick, mode=settings.mode,
        points=cl.points, stamps=cl.stamps, stamps_max=settings.stamps_max,
    )


@router.post("/stamp/reset", response_model=LoyaltyBalanceOut,
             summary="Wyzeruj kartę pieczątek po odebraniu nagrody")
def reset_stamps(
    payload: LoyaltyStampActionIn,
    cafe_id: str = Depends(get_current_cafe_id),
    db:      Session = Depends(get_db),
):
    currency = cafe_currency(cafe_id, db)
    settings = _get_or_create_settings(cafe_id, db)
    if not settings.enabled or settings.mode != "stamps":
        raise HTTPException(400, detail="Ta kawiarnia nie korzysta z systemu pieczątek.")

    client = _find_client_by_code(payload.loyalty_code, db)
    cl = _get_or_create_client_loyalty(cafe_id, client.id, db)

    if not _apply(
        db, cl,
        guard=(ClientLoyalty.stamps >= settings.stamps_max) & (ClientLoyalty.stamps == cl.stamps),
        stamps=0,
    ):
        db.rollback()
        raise HTTPException(400, detail="Karta nie jest jeszcze zapełniona.")

    db.add(LoyaltyTransaction(
        cafe_id=cafe_id, client_id=client.id, kind="reset_stamps",
        stamps_delta=-cl.stamps, currency=currency,
    ))
    db.commit()
    db.refresh(cl)

    return LoyaltyBalanceOut(
        client_nick=client.nick, mode=settings.mode,
        points=cl.points, stamps=cl.stamps, stamps_max=settings.stamps_max,
    )


# ══════════════════════════════════════════════════════════════════════════════
# KLIENT — własny kod lojalnościowy
# ══════════════════════════════════════════════════════════════════════════════

@router.get("/me", response_model=ClientLoyaltyCodeOut,
            summary="Pobierz własny kod lojalnościowy (QR)")
def get_my_code(current_client: Client = Depends(get_current_client)):
    return ClientLoyaltyCodeOut(loyalty_code=current_client.loyalty_code)

# ══════════════════════════════════════════════════════════════════════════════
# KLIENT — własne saldo w konkretnej kawiarni (do wygenerowanej strony kawiarni)
# ══════════════════════════════════════════════════════════════════════════════

@router.get(
    "/client/{cafe_id}/mine",
    response_model=ClientLoyaltyBalanceOut,
    summary="Pobierz własny stan punktowy / pieczątek w konkretnej kawiarni",
)
def get_my_loyalty_in_cafe(
    cafe_id: str,
    current_client: Client  = Depends(get_current_client),
    db:             Session = Depends(get_db),
):
    cl = (
        db.query(ClientLoyalty)
        .filter(ClientLoyalty.cafe_id == cafe_id, ClientLoyalty.client_id == current_client.id)
        .first()
    )
    return ClientLoyaltyBalanceOut(
        points=cl.points if cl else 0,
        stamps=cl.stamps if cl else 0,
    )

# ══════════════════════════════════════════════════════════════════════════════
# KLIENT — "Moje kawiarnie"
# ══════════════════════════════════════════════════════════════════════════════

@router.get("/client/mine", response_model=ClientCafeLoyaltyListOut,
            summary="Pobierz status lojalnościowy klienta we wszystkich kawiarniach")
def list_my_loyalty(
    current_client: Client  = Depends(get_current_client),
    db:             Session = Depends(get_db),
):
    rows = (
        db.query(ClientLoyalty)
        .filter(ClientLoyalty.client_id == current_client.id)
        .all()
    )
    if not rows:
        return ClientCafeLoyaltyListOut(cafes=[])

    cafe_ids = [r.cafe_id for r in rows]
    cafes = {c.id: c for c in db.query(Cafe).filter(Cafe.id.in_(cafe_ids)).all()}
    settings_map = {
        s.cafe_id: s
        for s in (
            db.query(LoyaltySettings)
            .options(selectinload(LoyaltySettings.rewards))
            .filter(LoyaltySettings.cafe_id.in_(cafe_ids))
            .all()
        )
    }
    profiles = {
        p.cafe_id: p
        for p in db.query(CafeProfile).filter(CafeProfile.cafe_id.in_(cafe_ids)).all()
    }

    result: list[ClientCafeLoyaltyOut] = []
    for r in rows:
        cafe = cafes.get(r.cafe_id)
        if not cafe:
            continue
        s = settings_map.get(r.cafe_id)
        profile = profiles.get(r.cafe_id)
        logo = versioned_logo_url(cafe.id, profile.logo_path) if profile else None

        result.append(ClientCafeLoyaltyOut(
            cafe_id=cafe.id,
            cafe_name=cafe.cafe_name,
            logo_url=logo,
            mode=(s.mode if s else "points"),
            points=r.points,
            stamps=r.stamps,
            stamps_max=(s.stamps_max if s else 10),
            rewards=(s.rewards if s else []),
        ))

    return ClientCafeLoyaltyListOut(cafes=result)
