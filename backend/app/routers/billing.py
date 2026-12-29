from __future__ import annotations

from datetime import datetime, timedelta
from types import SimpleNamespace

from fastapi import APIRouter, Depends, HTTPException, Request, status
from sqlalchemy import or_, update
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.core.auth import get_current_cafe
from app.core.database import get_db
from app.core.config import settings as app_settings
from app.core.auth_rate import check_limit
from app.core.time import utcnow
from app.models.cafe import Cafe
from app.models.billing import Subscription
from app.models.promo import PromoCode, PromoRedemption
from app.core.billing_prices import BILLING_PRICES_MINOR, default_billing_currency
from app.schemas.billing import SubscriptionStatusOut, PromoRedeemIn, BillingCurrencyIn
from app.routers.employee_auth import ensure_staff_code

router = APIRouter(prefix="/billing", tags=["billing"])

SUBSCRIPTION_PERIOD_DAYS = 30
CANCEL_CUTOFF = timedelta(days=1)  # trzeba anulować najpóźniej dzień przed odnowieniem


def _is_promo(sub) -> bool:
    # Starsze lub ręcznie utworzone okresy próbne mogą mieć kind=subscription
    # bez ceny. Brak ceny oznacza, że nie rozpoczął się płatny okres.
    return sub.kind == "promo" or (sub.kind == "subscription" and sub.price_minor is None)


def _sync_subscription(sub: Subscription, db: Session) -> None:
    """Wylicza w locie, czy opłacony okres (albo kilka kolejnych okresów,
    jeśli aplikacja długo nie była otwierana) już minął i — dla płatnej
    subskrypcji bez zaplanowanego anulowania — symuluje automatyczne
    odnowienie co 30 dni. Zapisuje zmiany w bazie."""
    now = utcnow()
    if _is_promo(sub):
        return
    # Kod pozostaje zapisany do końca promo, aby panel mógł pokazać
    # trwający dostęp promocyjny i datę rozpoczęcia płatnego okresu.
    changed = False
    if sub.kind == "subscription" and sub.promo_code and now >= sub.period_start:
        sub.promo_code = None
        changed = True
    if now < sub.period_end:
        if changed:
            sub.updated_at = now
            db.commit()
            db.refresh(sub)
        return

    if sub.cancel_at_period_end:
        # Zaplanowane anulowanie — subskrypcja kończy się na dobre.
        return

    while now >= sub.period_end:
        sub.period_start = sub.period_end
        sub.period_end = sub.period_start + timedelta(days=SUBSCRIPTION_PERIOD_DAYS)
        sub.price_minor = BILLING_PRICES_MINOR.get(sub.billing_currency, sub.price_minor)
        changed = True
    if changed:
        sub.updated_at = now
        db.commit()
        db.refresh(sub)


def _has_paid(sub) -> bool:
    return bool(sub and sub.price_minor is not None)


def _chosen_currency(cafe: Cafe) -> str:
    pref = cafe.billing_currency
    return pref if pref in BILLING_PRICES_MINOR else default_billing_currency(cafe.country)


def _billing_fields(sub, cafe: Cafe) -> dict:
    locked = _has_paid(sub)
    cur = sub.billing_currency if locked else _chosen_currency(cafe)
    return dict(
        billing_currency=cur,
        price_minor=sub.price_minor if locked else BILLING_PRICES_MINOR[cur],
        currency_locked=locked,
        prices=dict(BILLING_PRICES_MINOR),
    )


def _get_effective_subscription(cafe_id: str, db: Session, *, sync: bool = False) -> Subscription | SimpleNamespace | None:
    sub = db.query(Subscription).filter(Subscription.cafe_id == cafe_id).first()
    if sub and sync:
        _sync_subscription(sub, db)
    elif sub and not _is_promo(sub) and sub.kind == "subscription" and not sub.cancel_at_period_end:
        # GET-owi potrzebny jest efektywny okres, ale odczyt nie powinien
        # modyfikować ORM ani zatwierdzać zmian w bazie.
        start, end = sub.period_start, sub.period_end
        now = utcnow()
        while now >= end:
            start = end
            end = start + timedelta(days=SUBSCRIPTION_PERIOD_DAYS)
        if end != sub.period_end:
            sub = SimpleNamespace(
                kind=sub.kind, period_start=start, period_end=end,
                cancel_at_period_end=sub.cancel_at_period_end,
                promo_code=sub.promo_code,
                billing_currency=sub.billing_currency,
                price_minor=BILLING_PRICES_MINOR.get(sub.billing_currency, sub.price_minor),
            )
    return sub


def _to_status_out(sub: Subscription | None, cafe: Cafe) -> SubscriptionStatusOut:
    extra = _billing_fields(sub, cafe)
    if not sub:
        return SubscriptionStatusOut(status="none", **extra)

    now = utcnow()
    kind = "promo" if _is_promo(sub) else sub.kind

    if now >= sub.period_end:
        return SubscriptionStatusOut(
            kind=kind,
            status="expired",
            period_start=sub.period_start,
            period_end=sub.period_end,
            cancel_at_period_end=sub.cancel_at_period_end,
            promo_code=sub.promo_code,
            can_cancel=False,
            **extra,
        )

    scheduled = kind == "subscription" and now < sub.period_start
    is_cancelling = kind == "subscription" and sub.cancel_at_period_end
    can_cancel = (
        kind == "subscription"
        and not sub.cancel_at_period_end
        and now <= sub.period_end - CANCEL_CUTOFF
    )

    return SubscriptionStatusOut(
        kind=kind,
        status="scheduled" if scheduled else "cancelling" if is_cancelling else "active",
        period_start=sub.period_start,
        period_end=sub.period_end,
        cancel_at_period_end=sub.cancel_at_period_end,
        promo_code=sub.promo_code if kind == "promo" or scheduled else None,
        can_cancel=can_cancel,
        next_billing_date=(sub.period_end if kind == "subscription" and not sub.cancel_at_period_end else None),
        **extra,
    )


def has_active_access(cafe_id: str, db: Session) -> bool:
    """Czy kawiarnia ma prawo mieć opublikowaną stronę — aktywna płatna
    subskrypcja (również z zaplanowanym anulowaniem, bo opłacony okres
    jeszcze trwa) albo ważny kod promocyjny."""
    sub = _get_effective_subscription(cafe_id, db)
    if not sub:
        return False
    return utcnow() < sub.period_end


# ══════════════════════════════════════════════════════════════════════════════
# STATUS
# ══════════════════════════════════════════════════════════════════════════════

@router.get("/status", response_model=SubscriptionStatusOut, summary="Pobierz status subskrypcji")
def get_status(
    current_cafe: Cafe    = Depends(get_current_cafe),
    db:           Session = Depends(get_db),
):
    sub = _get_effective_subscription(current_cafe.id, db)
    return _to_status_out(sub, current_cafe)


# ══════════════════════════════════════════════════════════════════════════════
# AKTYWACJA (symulacja — bez prawdziwej płatności)
# ══════════════════════════════════════════════════════════════════════════════

@router.post("/subscribe", response_model=SubscriptionStatusOut,
             summary="Aktywuj subskrypcję (symulacja płatności)")
def subscribe(
    current_cafe: Cafe    = Depends(get_current_cafe),
    db:           Session = Depends(get_db),
):
    if app_settings.is_production and not app_settings.ALLOW_SIMULATED_PAYMENTS:
        raise HTTPException(503, detail="Płatności nie są jeszcze dostępne.")
    existing = _get_effective_subscription(current_cafe.id, db, sync=True)
    now = utcnow()
    if existing and now < existing.period_end and not _is_promo(existing):
        raise HTTPException(400, detail="Masz już aktywny dostęp — nie można aktywować kolejnej subskrypcji.")
    # Niewykorzystane dni z kodu promo nie przepadają.
    start_from = existing.period_end if existing and existing.period_end > now else now
    period_end = start_from + timedelta(days=SUBSCRIPTION_PERIOD_DAYS)

    # Po pierwszej płatności waluta jest zamrożona; wcześniej obowiązuje wybór właściciela.
    currency = existing.billing_currency if _has_paid(existing) else _chosen_currency(current_cafe)
    price = BILLING_PRICES_MINOR[currency]

    if existing:
        promo_code = existing.promo_code if _is_promo(existing) and start_from > now else None
        existing.kind = "subscription"
        existing.promo_code = promo_code
        existing.billing_currency = currency
        existing.price_minor = price
        existing.period_start = start_from
        existing.period_end = period_end
        existing.cancel_at_period_end = False
        existing.cancelled_at = None
        existing.updated_at = now
        db.commit()
        db.refresh(existing)
        sub = existing
    else:
        sub = Subscription(
            cafe_id=current_cafe.id,
            kind="subscription",
            billing_currency=currency,
            price_minor=price,
            period_start=now,
            period_end=period_end,
        )
        db.add(sub)
        db.commit()
        db.refresh(sub)

    return _to_status_out(sub, current_cafe)


@router.post("/promo", response_model=SubscriptionStatusOut,
             summary="Aktywuj kod promocyjny")
def redeem_promo(
    payload:      PromoRedeemIn,
    request:      Request,
    current_cafe: Cafe    = Depends(get_current_cafe),
    db:           Session = Depends(get_db),
):
    check_limit(db, request, "account_password", f"promo:{current_cafe.id}")
    code = payload.code.strip().upper()
    existing = _get_effective_subscription(current_cafe.id, db, sync=True)
    now = utcnow()
    if existing and now < existing.period_end:
        raise HTTPException(400, detail="Masz już aktywny dostęp — nie można aktywować kodu promocyjnego.")

    promo = db.query(PromoCode).filter(PromoCode.code == code).first()
    if not promo or not promo.is_active or (promo.expires_at and promo.expires_at <= now):
        raise HTTPException(400, detail="Nieprawidłowy lub nieaktywny kod promocyjny.")

    already = db.query(PromoRedemption.id).filter(
        PromoRedemption.cafe_id == current_cafe.id, PromoRedemption.promo_id == promo.id,
    ).first()
    if already:
        raise HTTPException(400, detail="Ten kod promocyjny został już wykorzystany przez Twoją kawiarnię.")

    # Atomowe zajęcie jednego użycia: warunki limitu/ważności są w samym UPDATE,
    # więc dwa równoległe żądania nie przekroczą max_uses.
    claimed = db.execute(
        update(PromoCode)
        .where(
            PromoCode.id == promo.id,
            PromoCode.is_active.is_(True),
            or_(PromoCode.max_uses.is_(None), PromoCode.uses_count < PromoCode.max_uses),
            or_(PromoCode.expires_at.is_(None), PromoCode.expires_at > now),
        )
        .values(uses_count=PromoCode.uses_count + 1)
    )
    if claimed.rowcount != 1:
        db.rollback()
        raise HTTPException(400, detail="Limit użyć tego kodu promocyjnego został wyczerpany.")

    db.add(PromoRedemption(promo_id=promo.id, cafe_id=current_cafe.id, redeemed_at=now))

    if existing:
        existing.kind = "promo"
        existing.promo_code = code
        if not _has_paid(existing):
            existing.billing_currency = _chosen_currency(current_cafe)
        existing.period_start = now
        existing.period_end = now + timedelta(days=promo.days)
        existing.cancel_at_period_end = False
        existing.cancelled_at = None
        existing.updated_at = now
        sub = existing
    else:
        sub = Subscription(
            cafe_id=current_cafe.id,
            kind="promo",
            promo_code=code,
            billing_currency=_chosen_currency(current_cafe),
            period_start=now,
            period_end=now + timedelta(days=promo.days),
        )
        db.add(sub)

    try:
        db.commit()           # użycie, wpis w redemptions i subskrypcja zapisują się razem
    except IntegrityError:    # wyścig dwóch żądań tej samej kawiarni → uq_promo_redemption_cafe_promo
        db.rollback()
        raise HTTPException(409, detail="Ten kod promocyjny został już wykorzystany przez Twoją kawiarnię.")
    db.refresh(sub)

    return _to_status_out(sub, current_cafe)


@router.put("/currency", response_model=SubscriptionStatusOut,
            summary="Ustaw walutę rozliczeń z Caffenacci (do pierwszej płatności)")
def set_billing_currency(
    payload:      BillingCurrencyIn,
    current_cafe: Cafe    = Depends(get_current_cafe),
    db:           Session = Depends(get_db),
):
    code = payload.currency.strip().upper()
    if code not in BILLING_PRICES_MINOR:
        raise HTTPException(400, detail="Nieobsługiwana waluta rozliczeń.")
    sub = _get_effective_subscription(current_cafe.id, db)
    if _has_paid(sub):
        raise HTTPException(400, detail="Waluta rozliczeń jest zablokowana po pierwszej płatności.")
    current_cafe.billing_currency = code
    db.commit()
    return _to_status_out(sub, current_cafe)


# ══════════════════════════════════════════════════════════════════════════════
# ANULOWANIE / WZNOWIENIE (wyłącznie płatna subskrypcja)
# ══════════════════════════════════════════════════════════════════════════════

@router.post("/cancel", response_model=SubscriptionStatusOut,
             summary="Anuluj subskrypcję (obowiązuje do końca opłaconego okresu)")
def cancel_subscription(
    current_cafe: Cafe    = Depends(get_current_cafe),
    db:           Session = Depends(get_db),
):
    sub = _get_effective_subscription(current_cafe.id, db, sync=True)
    now = utcnow()
    if not sub or _is_promo(sub) or sub.kind != "subscription" or now >= sub.period_end:
        raise HTTPException(400, detail="Brak aktywnej subskrypcji do anulowania.")
    if sub.cancel_at_period_end:
        raise HTTPException(400, detail="Subskrypcja jest już zaplanowana do anulowania.")
    if now > sub.period_end - CANCEL_CUTOFF:
        raise HTTPException(
            400,
            detail="Za późno na anulowanie przed najbliższym odnowieniem — spróbuj ponownie po tej dacie.",
        )

    sub.cancel_at_period_end = True
    sub.cancelled_at = now
    sub.updated_at = now
    db.commit()
    db.refresh(sub)
    return _to_status_out(sub, current_cafe)


@router.post("/resume", response_model=SubscriptionStatusOut,
             summary="Cofnij zaplanowane anulowanie subskrypcji")
def resume_subscription(
    current_cafe: Cafe    = Depends(get_current_cafe),
    db:           Session = Depends(get_db),
):
    sub = _get_effective_subscription(current_cafe.id, db, sync=True)
    now = utcnow()
    if not sub or _is_promo(sub) or sub.kind != "subscription" or now >= sub.period_end or not sub.cancel_at_period_end:
        raise HTTPException(400, detail="Brak zaplanowanego anulowania do cofnięcia.")

    sub.cancel_at_period_end = False
    sub.cancelled_at = None
    sub.updated_at = now
    db.commit()
    db.refresh(sub)
    return _to_status_out(sub, current_cafe)


# ══════════════════════════════════════════════════════════════════════════════
# KOD PERSONELU
# ══════════════════════════════════════════════════════════════════════════════

@router.get("/staff-code", summary="Pobierz stały kod kawiarni dla pracowników")
def get_staff_code(
    current_cafe: Cafe = Depends(get_current_cafe),
    db: Session = Depends(get_db),
):
    return {"staff_code": ensure_staff_code(current_cafe, db)}
