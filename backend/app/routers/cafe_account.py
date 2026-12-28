from __future__ import annotations

import json
import logging
from datetime import timedelta
from typing import Any

from fastapi import APIRouter, BackgroundTasks, Depends, HTTPException, Request, Response, status
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session, selectinload

from app.core import customer_mail as cm
from app.core import email_challenges as ec
from app.core.auth_rate import check_limit
from app.core import seo_listenings as listings
from app.core.database import get_db
from app.core.emailer import email_lang_for_country, send_account_deletion_code_email, send_email_change_code_email
from app.core.images import delete_image_files
from app.core.page_cache import invalidate_cafe
from app.core.cache_purge import cafe_page_urls, purge_urls
from app.core.config import settings
from app.core.security import hash_password, verify_password
from app.core.storage import get_storage
from app.core.time import utcnow
from app.models.analytics import AnalyticsDaily, AnalyticsVisitorDay
from app.models.billing import Subscription
from app.models.cafe import Cafe
from app.models.cafe_profile import (
    CafeProfile, CafeProfileBadge, ProfileEmployee, ProfileHourException,
    ProfileSocialLink, ProfileWeeklyHours,
)
from app.models.client import Client
from app.models.email_challenge import EmailChallenge
from app.models.gallery import CafeGalleryImage
from app.models.loyalty import (
    ClientLoyalty, LoyaltyReward, LoyaltySettings, LoyaltyTransaction,
)
from app.models.menu import MenuItem, MenuItemVariant, MenuSection
from app.models.news import NewsPost, NewsSettings
from app.models.order import Order, OrderItem, OrderSettings, OrderStatus
from app.models.promo import PromoRedemption
from app.models.reservation import (
    CafeTable, DayHours, Reservation, ReservationSettings, ReservationStatus,
)
from app.models.review import Review
from app.models.site import CafeSite
from app.models.slug_history import CafeSlugHistory
from app.models.translation import CafeLanguageSettings, CafeTranslation, TranslationPackage
from app.routers.billing import _get_effective_subscription
from app.core.auth import get_current_cafe
from app.schemas.cafe_account import (
    CafeDeleteConfirmIn, CafeDeleteInfoOut, CafeDeleteRequestIn,
)
from app.schemas.email_verification import MessageOut, PendingVerificationOut, VerifyEmailIn
from app.schemas.client_account import EmailChangeRequestIn, PasswordChangeIn
from app.routers.auth import _email_taken

router = APIRouter(prefix="/cafe-account", tags=["cafe-account"])
log = logging.getLogger("caffenacci.cafe_account")

WRONG_PASSWORD = "Hasło jest nieprawidłowe."
LOGO_DIR, GALLERY_DIR, NEWS_DIR = "logos", "gallery", "news"


def _require_password(cafe: Cafe, password: str) -> None:
    # 400, a NIE 401 — frontendowy sessionGuard traktuje 401 jako wygaśnięcie sesji.
    try:
        ok = verify_password(password, cafe.password_hash)
    except ValueError:        # bcrypt: hasło > 72 bajtów
        ok = False
    if not ok:
        raise HTTPException(status.HTTP_400_BAD_REQUEST, detail=WRONG_PASSWORD)


@router.post("/password", response_model=MessageOut, summary="Zmień hasło właściciela")
def change_password(payload: PasswordChangeIn, request: Request, cafe: Cafe = Depends(get_current_cafe),
                    db: Session = Depends(get_db)):
    check_limit(db, request, "account_password", f"cafe:{cafe.id}")
    _require_password(cafe, payload.current_password)
    if payload.current_password == payload.new_password:
        raise HTTPException(400, detail="Nowe hasło musi różnić się od obecnego.")
    cafe.password_hash = hash_password(payload.new_password)
    db.commit()
    return MessageOut(message="Hasło zostało zmienione.")


@router.post("/email/request", response_model=PendingVerificationOut,
             status_code=status.HTTP_202_ACCEPTED, summary="Wyślij kod na nowy adres właściciela")
def email_request(payload: EmailChangeRequestIn, background_tasks: BackgroundTasks, request: Request,
                  cafe: Cafe = Depends(get_current_cafe), db: Session = Depends(get_db)):
    check_limit(db, request, "account_password", f"cafe:{cafe.id}")
    _require_password(cafe, payload.password)
    if payload.email == cafe.email.lower():
        raise HTTPException(400, detail="To jest Twój obecny adres e-mail.")
    if _email_taken(payload.email, db):
        raise HTTPException(409, detail="Konto z podanym adresem email już istnieje.")
    check_limit(db, request, "account_email", payload.email, mail=True, actor=f"cafe:{cafe.id}")
    code = ec.issue(db, ec.CHANGE_EMAIL_CAFE, payload.email, {"cafe_id": cafe.id})
    background_tasks.add_task(send_email_change_code_email, payload.email, code,
                              ec.CODE_TTL_MINUTES, email_lang_for_country(cafe.country))
    return ec.pending_response(payload.email)


@router.post("/email/confirm", response_model=MessageOut, summary="Potwierdź nowy adres właściciela")
def email_confirm(payload: VerifyEmailIn, cafe: Cafe = Depends(get_current_cafe),
                  db: Session = Depends(get_db)):
    row = ec.check(db, ec.CHANGE_EMAIL_CAFE, payload.email, payload.code)
    if ec.load_payload(row).get("cafe_id") != cafe.id:
        raise HTTPException(400, detail=ec.INVALID_CODE)
    if _email_taken(payload.email, db):
        db.delete(row)
        db.commit()
        raise HTTPException(409, detail="Konto z podanym adresem email już istnieje.")
    cafe.email = payload.email
    db.delete(row)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(409, detail="Konto z podanym adresem email już istnieje.")
    return MessageOut(message="Adres e-mail został zmieniony.")


def _v(x: Any) -> Any:
    return getattr(x, "value", x)


def _iso(dt) -> str | None:
    return dt.isoformat() + "Z" if dt else None      # daty w bazie = UTC bez strefy


# ══════════════════════════════════════════════════════════════════════════════
# EKSPORT DANYCH
# ══════════════════════════════════════════════════════════════════════════════

@router.get("/export", summary="Pobierz wszystkie dane kawiarni (JSON)")
def export_data(cafe: Cafe = Depends(get_current_cafe), db: Session = Depends(get_db)):
    cid, now = cafe.id, utcnow()

    profile = (
        db.query(CafeProfile)
        .options(
            selectinload(CafeProfile.weekly_hours), selectinload(CafeProfile.hour_exceptions),
            selectinload(CafeProfile.social_links), selectinload(CafeProfile.employees),
            selectinload(CafeProfile.badges),
        )
        .filter(CafeProfile.cafe_id == cid).first()
    )
    site = db.query(CafeSite).filter(CafeSite.cafe_id == cid).first()
    sub = db.query(Subscription).filter(Subscription.cafe_id == cid).first()
    lang = db.query(CafeLanguageSettings).filter(CafeLanguageSettings.cafe_id == cid).first()
    translations = db.query(CafeTranslation).filter(CafeTranslation.cafe_id == cid).all()
    gallery = (db.query(CafeGalleryImage).filter(CafeGalleryImage.cafe_id == cid)
               .order_by(CafeGalleryImage.position).all())
    news_settings = db.query(NewsSettings).filter(NewsSettings.cafe_id == cid).first()
    news = db.query(NewsPost).filter(NewsPost.cafe_id == cid).order_by(NewsPost.created_at).all()
    sections = (db.query(MenuSection).options(selectinload(MenuSection.items))
                .filter(MenuSection.cafe_id == cid).order_by(MenuSection.position).all())
    reviews = db.query(Review).filter(Review.cafe_id == cid).order_by(Review.created_at).all()
    orders = (db.query(Order).options(selectinload(Order.items))
              .filter(Order.cafe_id == cid).order_by(Order.created_at).all())
    order_settings = db.query(OrderSettings).filter(OrderSettings.cafe_id == cid).first()
    res_settings = (
        db.query(ReservationSettings)
        .options(selectinload(ReservationSettings.tables), selectinload(ReservationSettings.hours))
        .filter(ReservationSettings.cafe_id == cid).first()
    )
    reservations = (db.query(Reservation).options(selectinload(Reservation.table))
                    .filter(Reservation.cafe_id == cid).order_by(Reservation.created_at).all())
    loyalty = (db.query(LoyaltySettings).options(selectinload(LoyaltySettings.rewards))
               .filter(LoyaltySettings.cafe_id == cid).first())
    txs = (db.query(LoyaltyTransaction).filter(LoyaltyTransaction.cafe_id == cid)
           .order_by(LoyaltyTransaction.created_at).all())
    analytics = (db.query(AnalyticsDaily).filter(AnalyticsDaily.cafe_id == cid)
                 .order_by(AnalyticsDaily.day, AnalyticsDaily.metric).all())

    data = {
        "meta": {
            "service": "Caffenacci",
            "exported_at": _iso(now),
            "format": "JSON (UTF-8). Daty w UTC, chyba że zaznaczono inaczej.",
            "note": (
                "Plik zawiera dane kawiarni oraz dane osobowe gości widoczne dla właściciela "
                "(zamówienia, rezerwacje). Nie zawiera skrótu hasła, kodów logowania pracowników "
                "ani plików graficznych (podano ich adresy)."
            ),
        },
        "account": {
            "id": cafe.id, "owner_name": cafe.owner_name, "email": cafe.email, "phone": cafe.phone,
            "cafe_name": cafe.cafe_name, "slug": cafe.slug, "country": cafe.country, "city": cafe.city,
            "street": cafe.street, "building_number": cafe.building_number,
            "postal_code": cafe.postal_code, "billing_currency": cafe.billing_currency,
        },
        "subscription": ({
            "kind": sub.kind, "promo_code": sub.promo_code, "billing_currency": sub.billing_currency,
            "price_minor": sub.price_minor, "period_start": _iso(sub.period_start),
            "period_end": _iso(sub.period_end), "cancel_at_period_end": sub.cancel_at_period_end,
            "cancelled_at": _iso(sub.cancelled_at), "created_at": _iso(sub.created_at),
        } if sub else None),
        "site": ({
            "template": site.template, "palette": site.palette,
            "custom_palette": json.loads(site.custom_palette_colors) if site.custom_palette_colors else None,
            "is_published": site.is_published, "published_at": _iso(site.published_at),
        } if site else None),
        "languages": ({
            "primary_language": lang.primary_language, "secondary_language": lang.secondary_language,
            "currency": lang.currency, "time_zone": lang.time_zone,
        } if lang else None),
        "translations": [
            {"target_language": t.target_language, "source_language": t.source_language,
             "uploaded_at": _iso(t.uploaded_at), "entries": json.loads(t.entries or "{}")}
            for t in translations
        ],
        "profile": ({
            "contact_email": profile.contact_email, "contact_email_visible": profile.contact_email_visible,
            "contact_phone": profile.contact_phone, "contact_phone_visible": profile.contact_phone_visible,
            "description": profile.description, "description_visible": profile.description_visible,
            "latitude": profile.latitude, "longitude": profile.longitude,
            "location_visible": profile.location_visible,
            "gallery_visible": profile.gallery_visible,
            "weekly_hours": [{"day_of_week": h.day_of_week, "open_time": h.open_time,
                              "close_time": h.close_time} for h in profile.weekly_hours],
            "hour_exceptions": [{"date": e.date, "is_closed": e.is_closed, "open_time": e.open_time,
                                 "close_time": e.close_time} for e in profile.hour_exceptions],
            "social_links": [{"platform": s.platform, "url": s.url, "label": s.label,
                              "visible": s.visible} for s in profile.social_links],
            "badges": [{"key": b.key, "featured": b.featured} for b in profile.badges],
            "employees": [{"full_name": e.full_name, "role": e.role, "bio": e.bio, "visible": e.visible,
                           "email": e.email, "access_enabled": e.access_enabled,
                           "access_granted_at": _iso(e.access_granted_at),
                           "invited_at": _iso(e.invited_at)} for e in profile.employees],
            "has_logo": bool(profile.logo_path),
        } if profile else None),
        "gallery": [{"position": g.position, "width": g.width, "height": g.height,
                     "created_at": _iso(g.created_at)} for g in gallery],
        "news": {
            "enabled": bool(news_settings and news_settings.enabled),
            "posts": [{"title": p.title, "content": p.content, "has_image": bool(p.image_path),
                       "created_at": _iso(p.created_at)} for p in news],
        },
        "menu": [
            {"name": s.name, "position": s.position,
             "items": [{"name": i.name, "description": i.description, "price": i.price,
                        "is_vege": i.is_vege, "is_hot": i.is_hot, "is_unavailable": i.is_unavailable,
                        "allergens": i.allergens or [],
                        "variants": [{"name": v.name, "price": v.price} for v in i.variants]}
                       for i in s.items]}
            for s in sections
        ],
        "reviews": [
            {"nick": r.nick, "rating": r.rating, "comment": r.comment, "owner_reply": r.owner_reply,
             "owner_reply_at": _iso(r.owner_reply_at), "created_at": _iso(r.created_at)}
            for r in reviews
        ],
        "orders": {
            "enabled": bool(order_settings and order_settings.enabled),
            "notify_email": bool(order_settings and order_settings.notify_email),
            "list": [
                {"client_nick": o.client_nick, "comment": o.comment, "pickup_date": o.date, "pickup_time": o.start_time,
                 "status": _v(o.status), "cancelled_by": o.cancelled_by, "total_value": o.total_value,
                 "currency": o.currency, "created_at": _iso(o.created_at),
                 "items": [{"name": i.name, "unit_price": i.price, "quantity": i.quantity}
                           for i in o.items]}
                for o in orders
            ],
        },
        "reservations": {
            "enabled": bool(res_settings and res_settings.enabled),
            "mode": res_settings.mode if res_settings else None,
            "slot_duration_minutes": res_settings.slot_duration_minutes if res_settings else None,
            "tables": [{"type": _v(t.table_type), "seats": t.seats, "label": t.label}
                       for t in (res_settings.tables if res_settings else [])],
            "hours": [{"day_of_week": h.day_of_week, "open_time": h.open_time, "close_time": h.close_time}
                      for h in (res_settings.hours if res_settings else [])],
            "list": [
                {"date": r.date, "start_time": r.start_time, "guests": r.guests,
                 "guest_name": r.guest_name, "guest_phone": r.guest_phone, "guest_email": r.guest_email,
                 "comment": r.comment, "status": _v(r.status), "cancelled_by": r.cancelled_by,
                 "owner_note": r.owner_note, "created_by_owner": r.created_by_owner,
                 "table": ({"type": _v(r.table.table_type), "seats": r.table.seats,
                            "label": r.table.label} if r.table else None),
                 "created_at": _iso(r.created_at)}
                for r in reservations
            ],
        },
        "loyalty": {
            "settings": ({
                "enabled": loyalty.enabled, "mode": loyalty.mode, "stamps_max": loyalty.stamps_max,
                "stamps_earn_desc": loyalty.stamps_earn_desc,
                "stamps_reward_desc": loyalty.stamps_reward_desc,
                "points_per_amount": loyalty.points_per_amount,
                "points_amount_unit": loyalty.points_amount_unit,
                "rewards": [{"name": r.name, "cost_points": r.cost_points} for r in loyalty.rewards],
            } if loyalty else None),
            # bez identyfikatorów klientów
            "transactions": [{"kind": t.kind, "description": t.description,
                              "points_delta": t.points_delta, "stamps_delta": t.stamps_delta,
                              "currency": t.currency, "created_at": _iso(t.created_at)} for t in txs],
        },
        "analytics_daily": [{"day": a.day, "metric": a.metric, "dim": a.dim, "value": a.value}
                            for a in analytics],
    }

    body = json.dumps(data, ensure_ascii=False, indent=2)
    return Response(
        content=body, media_type="application/json; charset=utf-8",
        headers={"Content-Disposition": f'attachment; filename="caffenacci-kawiarnia-{now:%Y%m%d}.json"'},
    )


# ══════════════════════════════════════════════════════════════════════════════
# USUNIĘCIE KONTA — info → kod na e-mail (po haśle) → potwierdzenie kodem
# ══════════════════════════════════════════════════════════════════════════════

@router.get("/delete/info", response_model=CafeDeleteInfoOut,
            summary="Skutki usunięcia konta (w tym brak zwrotu za subskrypcję)")
def delete_info(cafe: Cafe = Depends(get_current_cafe), db: Session = Depends(get_db)):
    sub = _get_effective_subscription(cafe.id, db)
    active = bool(sub and utcnow() < sub.period_end)
    return CafeDeleteInfoOut(
        has_active_access=active,
        subscription_kind=sub.kind if active else None,
        access_until=sub.period_end if active else None,
    )


@router.post("/delete/request", response_model=PendingVerificationOut,
             status_code=status.HTTP_202_ACCEPTED,
             summary="Usunięcie konta — krok 1: hasło → kod weryfikacyjny na e-mail")
def delete_request(
    payload: CafeDeleteRequestIn, background_tasks: BackgroundTasks, request: Request,
    cafe: Cafe = Depends(get_current_cafe), db: Session = Depends(get_db),
):
    check_limit(db, request, "account_password", f"cafe:{cafe.id}")
    _require_password(cafe, payload.password)
    check_limit(db, request, "account_email", cafe.email, mail=True, actor=f"cafe:{cafe.id}")
    code = ec.issue(db, ec.DELETE_CAFE, cafe.email, {"cafe_id": cafe.id})
    background_tasks.add_task(
        send_account_deletion_code_email, cafe.email, code, ec.CODE_TTL_MINUTES,
        email_lang_for_country(cafe.country))
    return ec.pending_response(cafe.email)


@router.post("/delete/confirm", status_code=status.HTTP_204_NO_CONTENT,
             summary="Usunięcie konta — krok 2: kod z e-maila → trwałe usunięcie")
def delete_confirm(
    payload: CafeDeleteConfirmIn, background_tasks: BackgroundTasks,
    cafe: Cafe = Depends(get_current_cafe), db: Session = Depends(get_db),
):
    row = ec.check(db, ec.DELETE_CAFE, cafe.email, payload.code)
    if ec.load_payload(row).get("cafe_id") != cafe.id:
        raise HTTPException(400, detail=ec.INVALID_CODE)

    cafe_id, slug = cafe.id, cafe.slug
    mails = _build_client_cancellations(db, cafe)         # przed usunięciem — czytają ORM
    files = _collect_files(db, cafe_id)

    try:
        _purge_cafe(db, cafe)
        db.commit()
    except Exception:
        db.rollback()
        log.exception("Cafe account deletion failed: %s", cafe_id)
        raise HTTPException(500, detail="Nie udało się usunąć konta. Spróbuj ponownie.")

    # Po commicie: cache, CDN, pliki, maile. Błędy tu nie cofają usunięcia.
    invalidate_cafe(cafe_id, touch=False)
    listings.reset()
    purge_urls(cafe_page_urls(slug, settings.PUBLIC_SITE_URL))
    _delete_files(cafe_id, files)
    if mails:
        background_tasks.add_task(_send_all, mails)


# ── pomocnicze ──────────────────────────────────────────────────────────────

def _build_client_cancellations(db: Session, cafe: Cafe) -> list[cm.Mail]:
    """Maile do gości z oczekującymi zamówieniami / przyszłymi rezerwacjami."""
    horizon = (utcnow().date() - timedelta(days=1)).isoformat()   # zapas na strefy czasowe
    mails: list[cm.Mail] = []

    orders = (
        db.query(Order).options(selectinload(Order.items))
        .filter(Order.cafe_id == cafe.id, Order.status == OrderStatus.pending,
                Order.client_id.isnot(None), Order.date >= horizon).all()
    )
    emails = (dict(db.query(Client.id, Client.email)
                   .filter(Client.id.in_({o.client_id for o in orders})).all()) if orders else {})
    for o in orders:
        if emails.get(o.client_id):
            mails.append(cm.order_cancelled(o, cafe, emails[o.client_id], "owner"))

    reservations = (
        db.query(Reservation).options(selectinload(Reservation.table))
        .filter(Reservation.cafe_id == cafe.id,
                Reservation.status.in_([ReservationStatus.pending, ReservationStatus.confirmed]),
                Reservation.client_id.isnot(None), Reservation.guest_email.isnot(None),
                Reservation.date >= horizon).all()
    )
    for r in reservations:
        mails.append(cm.reservation_cancelled(r, cafe, r.guest_email, "owner"))
    return mails


def _send_all(mails: list[cm.Mail]) -> None:
    for m in mails:
        cm.send(m)


def _collect_files(db: Session, cafe_id: str) -> list[tuple[str, str]]:
    files: list[tuple[str, str]] = []
    logo = db.query(CafeProfile.logo_path).filter(CafeProfile.cafe_id == cafe_id).scalar()
    if logo:
        files.append((LOGO_DIR, logo))
    files += [(GALLERY_DIR, p) for (p,) in
              db.query(CafeGalleryImage.image_path).filter(CafeGalleryImage.cafe_id == cafe_id)]
    files += [(NEWS_DIR, p) for (p,) in
              db.query(NewsPost.image_path).filter(NewsPost.cafe_id == cafe_id,
                                                   NewsPost.image_path.isnot(None))]
    return files


def _delete_files(cafe_id: str, files: list[tuple[str, str]]) -> None:
    for directory, path in files:
        try:
            delete_image_files(directory, path)
        except Exception:
            log.exception("Could not delete %s/%s", directory, path)
    try:
        get_storage().delete_prefix(f"og/{cafe_id}_")
    except Exception:
        log.exception("Could not delete OG image for %s", cafe_id)


def _purge_cafe(db: Session, cafe: Cafe) -> None:
    """Jawne kasowanie w kolejności zależności — nie polegamy na ON DELETE CASCADE
    (SQLite w dev go nie egzekwuje). Bez commitu: robi to wołający."""
    cid = cafe.id
    q = lambda m: db.query(m)  # noqa: E731
    d = dict(synchronize_session=False)

    profile_ids = select(CafeProfile.id).where(CafeProfile.cafe_id == cid)
    for m in (ProfileWeeklyHours, ProfileHourException, ProfileSocialLink,
              ProfileEmployee, CafeProfileBadge):
        q(m).filter(m.profile_id.in_(profile_ids)).delete(**d)
    q(CafeProfile).filter(CafeProfile.cafe_id == cid).delete(**d)

    q(CafeGalleryImage).filter(CafeGalleryImage.cafe_id == cid).delete(**d)
    q(NewsPost).filter(NewsPost.cafe_id == cid).delete(**d)
    q(NewsSettings).filter(NewsSettings.cafe_id == cid).delete(**d)

    sections = select(MenuSection.id).where(MenuSection.cafe_id == cid)
    menu_items = select(MenuItem.id).where(MenuItem.section_id.in_(sections))
    q(MenuItemVariant).filter(MenuItemVariant.item_id.in_(menu_items)).delete(**d)
    q(MenuItem).filter(MenuItem.section_id.in_(sections)).delete(**d)
    q(MenuSection).filter(MenuSection.cafe_id == cid).delete(**d)

    orders = select(Order.id).where(Order.cafe_id == cid)
    q(OrderItem).filter(OrderItem.order_id.in_(orders)).delete(**d)
    q(Order).filter(Order.cafe_id == cid).delete(**d)
    q(OrderSettings).filter(OrderSettings.cafe_id == cid).delete(**d)

    q(Reservation).filter(Reservation.cafe_id == cid).delete(**d)
    res_settings = select(ReservationSettings.id).where(ReservationSettings.cafe_id == cid)
    q(DayHours).filter(DayHours.settings_id.in_(res_settings)).delete(**d)
    q(CafeTable).filter(CafeTable.settings_id.in_(res_settings)).delete(**d)
    q(ReservationSettings).filter(ReservationSettings.cafe_id == cid).delete(**d)

    q(LoyaltyTransaction).filter(LoyaltyTransaction.cafe_id == cid).delete(**d)
    q(ClientLoyalty).filter(ClientLoyalty.cafe_id == cid).delete(**d)
    loyalty = select(LoyaltySettings.id).where(LoyaltySettings.cafe_id == cid)
    q(LoyaltyReward).filter(LoyaltyReward.settings_id.in_(loyalty)).delete(**d)
    q(LoyaltySettings).filter(LoyaltySettings.cafe_id == cid).delete(**d)

    q(Review).filter(Review.cafe_id == cid).delete(**d)
    q(AnalyticsDaily).filter(AnalyticsDaily.cafe_id == cid).delete(**d)
    q(AnalyticsVisitorDay).filter(AnalyticsVisitorDay.cafe_id == cid).delete(**d)

    q(PromoRedemption).filter(PromoRedemption.cafe_id == cid).delete(**d)
    # TODO(Stripe): przed usunięciem anulować subskrypcję u operatora płatności (bez zwrotu).
    q(Subscription).filter(Subscription.cafe_id == cid).delete(**d)

    q(CafeTranslation).filter(CafeTranslation.cafe_id == cid).delete(**d)
    q(TranslationPackage).filter(TranslationPackage.cafe_id == cid).delete(**d)
    q(CafeLanguageSettings).filter(CafeLanguageSettings.cafe_id == cid).delete(**d)

    q(CafeSlugHistory).filter(CafeSlugHistory.cafe_id == cid).delete(**d)
    q(CafeSite).filter(CafeSite.cafe_id == cid).delete(**d)
    q(EmailChallenge).filter(EmailChallenge.email == cafe.email.lower()).delete(**d)

    db.delete(cafe)
