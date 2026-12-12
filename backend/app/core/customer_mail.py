"""Maile do klientów: potwierdzenia, zmiany statusu i przypomnienia (zamówienia + rezerwacje).

Język: wg kraju klienta i języków kawiarni (app/core/mail_i18n). Wygląd: paleta i szablon kawiarni
(app/core/email_branding.py). Funkcje budujące czytają ORM — wołaj je, póki sesja żyje; język i branding
wyliczają się z sesji obiektu `cafe`, więc sygnatury są takie same jak dotąd."""
from __future__ import annotations

from dataclasses import dataclass
from urllib.parse import quote

from sqlalchemy.orm import object_session

from app.core.config import settings
from app.core.country_languages import client_country
from app.core.currency import currency_exponent
from app.core.email_branding import Branding, branding_for_cafe
from app.core.email_layout import render_email
from app.core.emailer import _send_safely
from app.core.languages import DEFAULT_PRIMARY_LANGUAGE
from app.core.mail_i18n import Catalog, get_catalog, pick_mail_language
from app.models.translation import CafeLanguageSettings


@dataclass(frozen=True)
class Mail:
    to: str
    subject: str
    text: str
    html: str


def send(mail: Mail | None) -> None:
    if mail:
        _send_safely(mail.to, mail.subject, mail.text, mail.html)


# ── Kontekst: język + branding ──────────────────────────────────────────────

@dataclass(frozen=True)
class _Ctx:
    t: Catalog
    brand: Branding


def _ctx(cafe, client_id: str | None) -> _Ctx:
    db = object_session(cafe)
    if db is None:                                   # obiekt odłączony od sesji — bezpieczny fallback
        return _Ctx(get_catalog("en"), Branding())
    row = db.query(CafeLanguageSettings.primary_language, CafeLanguageSettings.secondary_language).filter(
        CafeLanguageSettings.cafe_id == cafe.id).first()
    primary, secondary = row if row else (DEFAULT_PRIMARY_LANGUAGE, None)
    lang = pick_mail_language(primary, secondary, client_country(db, client_id))
    return _Ctx(get_catalog(lang), branding_for_cafe(db, cafe.id))


# ── Formatowanie ────────────────────────────────────────────────────────────

def _money(v: float, cur: str, t: Catalog) -> str:
    return f"{v:.{currency_exponent(cur)}f}".replace(".", t["decimal_sep"]) + f" {cur}"


def _date(s: str, t: Catalog) -> str:
    y, m, d = s.split("-")
    return t["date_format"].format(d=d, m=m, y=y)


def _when(date: str, time: str, t: Catalog) -> str:
    return t["datetime_at"].format(date=_date(date, t), time=time)


def _addr(cafe) -> str:
    city = " ".join(p for p in (cafe.postal_code, cafe.city) if p)
    return f"{cafe.street} {cafe.building_number}, {city}"


def _maps_url(cafe) -> str:
    return "https://www.google.com/maps/search/?api=1&query=" + quote(f"{cafe.cafe_name}, {_addr(cafe)}")


def _cafe_cta(cafe, t: Catalog) -> tuple[str, str] | None:
    if not getattr(cafe, "slug", None):
        return None
    return (t["cta_view_cafe"], f"{settings.PUBLIC_SITE_URL.rstrip('/')}/kawiarnia/{quote(cafe.slug, safe='')}")


def _val(x) -> str:
    return str(getattr(x, "value", x))


def _render(c: _Ctx, to: str, subject: str, heading: str, paragraphs: list[str], cafe,
            details: list[tuple] = (), items: list[tuple] = (), total: str | None = None,
            note: str | None = None, *, tone: str = "info", badge: str | None = None,
            preheader: str = "") -> Mail:
    text, html = render_email(
        heading=heading, paragraphs=paragraphs, lang=c.t.lang, tone=tone, badge=badge,
        eyebrow=cafe.cafe_name, preheader=preheader or heading, details=details, items=items,
        total=total, note=note, cta=_cafe_cta(cafe, c.t), footer=[c.t["footer_local_time"]], title=subject,
        l10n=c.t.layout, direction=c.t.direction, branding=c.brand,
    )
    return Mail(to, subject, text, html)


def _by(by: str) -> str:
    return by if by in ("client", "owner", "system") else "owner"


# ══════════════════════════════════════════════════════════════════════════
# ZAMÓWIENIA
# ══════════════════════════════════════════════════════════════════════════

def _order_parts(order, cafe, t: Catalog):
    details = [
        (t["label_cafe"], cafe.cafe_name),
        (t["label_address"], _addr(cafe), _maps_url(cafe)),
        (t["label_pickup"], _when(order.date, order.start_time, t)),
    ]
    items = [(i.quantity, i.name, _money(i.price * i.quantity, order.currency, t)) for i in order.items]
    return details, items, _money(order.total_value, order.currency, t)


def order_pending(order, cafe, to: str) -> Mail:
    c = _ctx(cafe, order.client_id); t = c.t
    details, items, total = _order_parts(order, cafe, t)
    return _render(
        c, to, t["order_pending_subject"].format(cafe=cafe.cafe_name), t["order_pending_heading"],
        [t["order_pending_body"]], cafe, details, items, total, note=t["order_pending_note"],
        tone="pending", badge=t["order_pending_badge"],
        preheader=t["order_pending_preheader"].format(when=_when(order.date, order.start_time, t), total=total),
    )


def order_completed(order, cafe, to: str, points: int | None = None) -> Mail:
    c = _ctx(cafe, order.client_id); t = c.t
    details, items, total = _order_parts(order, cafe, t)
    note = t["order_completed_points"].format(points=points) if points and points > 0 else None
    return _render(
        c, to, t["order_completed_subject"].format(cafe=cafe.cafe_name), t["order_completed_heading"],
        [t["order_completed_body"]], cafe, details, items, total, note,
        tone="success", badge=t["order_completed_badge"], preheader=t["order_completed_preheader"],
    )


def order_cancelled(order, cafe, to: str, by: str) -> Mail:
    c = _ctx(cafe, order.client_id); t = c.t
    details, items, total = _order_parts(order, cafe, t)
    msg = t[f"order_cancelled_by_{_by(by)}"]
    return _render(
        c, to, t["order_cancelled_subject"].format(cafe=cafe.cafe_name), t["order_cancelled_heading"],
        [msg], cafe, details, items, total, tone="danger", badge=t["order_cancelled_badge"], preheader=msg,
    )


def order_reminder(order, cafe, to: str) -> Mail:
    c = _ctx(cafe, order.client_id); t = c.t
    details, items, total = _order_parts(order, cafe, t)
    return _render(
        c, to, t["order_reminder_subject"].format(cafe=cafe.cafe_name), t["order_reminder_heading"],
        [t["order_reminder_body"].format(time=order.start_time)], cafe, details, items, total,
        tone="reminder", badge=t["badge_reminder"],
        preheader=t["order_reminder_preheader"].format(time=order.start_time, cafe=cafe.cafe_name),
    )


# ══════════════════════════════════════════════════════════════════════════
# REZERWACJE
# ══════════════════════════════════════════════════════════════════════════

def _res_details(r, cafe, t: Catalog, with_status: bool = False) -> list[tuple]:
    d: list[tuple] = [
        (t["label_cafe"], cafe.cafe_name),
        (t["label_address"], _addr(cafe), _maps_url(cafe)),
        (t["label_term"], _when(r.date, r.start_time, t)),
        (t["label_guests"], str(r.guests)),
    ]
    if r.table is not None:
        kind = t.strings.get(f"table_{_val(r.table.table_type)}") or t["table_default"]
        label = t["table_desc"].format(type=kind, seats=r.table.seats)
        if r.table.label:
            label += f" ({r.table.label})"
        d.append((t["label_table"], label))
    if r.comment:
        d.append((t["label_comment"], r.comment))
    if with_status:
        d.append((t["label_status"], t["status_awaiting"]))
    return d


def _owner_note(r, t: Catalog) -> str | None:
    return t["owner_note"].format(note=r.owner_note) if r.owner_note else None


def reservation_received(r, cafe, to: str) -> Mail:
    """Zaawansowana (od razu confirmed) albo prosta (pending) — treść zależy od statusu."""
    c = _ctx(cafe, r.client_id); t = c.t
    when = _when(r.date, r.start_time, t)
    if _val(r.status) == "confirmed":
        return _render(
            c, to, t["res_confirmed_subject"].format(cafe=cafe.cafe_name), t["res_confirmed_heading"],
            [t["res_instant_body"]], cafe, _res_details(r, cafe, t), note=t["res_cancel_note"],
            tone="success", badge=t["res_confirmed_badge"],
            preheader=t["res_confirmed_preheader"].format(when=when),
        )
    return _render(
        c, to, t["res_pending_subject"].format(cafe=cafe.cafe_name), t["res_pending_heading"],
        [t["res_pending_body"]], cafe, _res_details(r, cafe, t, with_status=True), note=t["res_cancel_note"],
        tone="pending", badge=t["status_awaiting"], preheader=t["res_pending_preheader"].format(when=when),
    )


def reservation_confirmed(r, cafe, to: str) -> Mail:
    c = _ctx(cafe, r.client_id); t = c.t
    return _render(
        c, to, t["res_confirmed_subject"].format(cafe=cafe.cafe_name), t["res_confirmed_heading"],
        [t["res_confirmed_by_cafe_body"]], cafe, _res_details(r, cafe, t), note=_owner_note(r, t),
        tone="success", badge=t["res_confirmed_badge"],
        preheader=t["res_confirmed_preheader"].format(when=_when(r.date, r.start_time, t)),
    )


def reservation_declined(r, cafe, to: str) -> Mail:
    c = _ctx(cafe, r.client_id); t = c.t
    return _render(
        c, to, t["res_declined_subject"].format(cafe=cafe.cafe_name), t["res_declined_heading"],
        [t["res_declined_body"]], cafe, _res_details(r, cafe, t), note=_owner_note(r, t),
        tone="danger", badge=t["res_declined_badge"], preheader=t["res_declined_preheader"],
    )


def reservation_cancelled(r, cafe, to: str, by: str) -> Mail:
    c = _ctx(cafe, r.client_id); t = c.t
    msg = t[f"res_cancelled_by_{_by(by)}"]
    return _render(
        c, to, t["res_cancelled_subject"].format(cafe=cafe.cafe_name), t["res_cancelled_heading"],
        [msg], cafe, _res_details(r, cafe, t), note=_owner_note(r, t) if by != "client" else None,
        tone="danger", badge=t["res_cancelled_badge"], preheader=msg,
    )


def reservation_reminder(r, cafe, to: str) -> Mail:
    c = _ctx(cafe, r.client_id); t = c.t
    return _render(
        c, to, t["res_reminder_subject"].format(cafe=cafe.cafe_name, time=r.start_time),
        t["res_reminder_heading"], [t["res_reminder_body"].format(time=r.start_time)],
        cafe, _res_details(r, cafe, t),
        tone="reminder", badge=t["badge_reminder"],
        preheader=t["res_reminder_preheader"].format(time=r.start_time, cafe=cafe.cafe_name),
    )
