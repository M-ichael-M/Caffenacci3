"""Maile do właściciela o nowym zamówieniu / rezerwacji (tylko gdy włączył notify_email)."""
from __future__ import annotations

from app.core.config import settings
from app.core.currency import currency_exponent
from app.core.customer_mail import Mail
from app.core.email_layout import render_email
from app.core.emailer import email_lang_for_country
from app.models.order import OrderSettings
from app.models.reservation import ReservationSettings

_T = {
    "pl": {
        "o_subject": "Nowe zamówienie online – {who}",
        "o_heading": "Nowe zamówienie",
        "o_body": "Klient {who} złożył zamówienie z odbiorem {when}. Otwórz panel, aby je zrealizować.",
        "o_badge": "Do realizacji",
        "o_note": "Powiadomienia e-mail wyłączysz w panelu: Zamówienia.",
        "r_subject_pending": "Nowa rezerwacja do akceptacji – {who}",
        "r_heading_pending": "Nowa prośba o rezerwację",
        "r_body_pending": "{who} prosi o rezerwację na {when}. Zaakceptuj lub odrzuć ją w panelu.",
        "r_badge_pending": "Czeka na decyzję",
        "r_subject_ok": "Nowa rezerwacja – {who}",
        "r_heading_ok": "Nowa rezerwacja",
        "r_body_ok": "{who} zarezerwował(a) stolik na {when}. Rezerwacja została potwierdzona automatycznie.",
        "r_badge_ok": "Potwierdzona",
        "r_note": "Powiadomienia e-mail wyłączysz w ustawieniach rezerwacji.",
        "client": "Klient", "guest": "Gość", "pickup": "Odbiór", "term": "Termin",
        "guests": "Liczba gości", "table": "Stolik", "phone": "Telefon", "email": "E-mail",
        "comment": "Komentarz", "cta": "Otwórz panel", "eyebrow": "Powiadomienie dla kawiarni",
    },
    "en": {
        "o_subject": "New online order – {who}",
        "o_heading": "New order",
        "o_body": "{who} placed an order for pickup {when}. Open the panel to fulfil it.",
        "o_badge": "To fulfil",
        "o_note": "You can turn e-mail notifications off in the panel: Orders.",
        "r_subject_pending": "New reservation awaiting approval – {who}",
        "r_heading_pending": "New reservation request",
        "r_body_pending": "{who} requests a reservation for {when}. Accept or decline it in the panel.",
        "r_badge_pending": "Awaiting decision",
        "r_subject_ok": "New reservation – {who}",
        "r_heading_ok": "New reservation",
        "r_body_ok": "{who} booked a table for {when}. It was confirmed automatically.",
        "r_badge_ok": "Confirmed",
        "r_note": "You can turn e-mail notifications off in the reservation settings.",
        "client": "Customer", "guest": "Guest", "pickup": "Pickup", "term": "Date and time",
        "guests": "Guests", "table": "Table", "phone": "Phone", "email": "Email",
        "comment": "Comment", "cta": "Open the panel", "eyebrow": "Café notification",
    },
}


def _when(date: str, time: str, lang: str) -> str:
    y, m, d = date.split("-")
    return f"{d}.{m}.{y} {time}" if lang == "pl" else f"{date} {time}"


def _mail(cafe, lang, subject, heading, body, badge, tone, details, note, items=(), total=None) -> Mail:
    x = _T[lang]
    text, html = render_email(
        heading=heading, paragraphs=[body], lang=lang, tone=tone, badge=badge,
        eyebrow=x["eyebrow"], preheader=body, details=details, items=items, total=total,
        note=note, cta=(x["cta"], settings.COMPANY_APP_URL), title=subject,
    )
    return Mail(cafe.email, subject, text, html)


def new_order_mail(order, cafe, db) -> Mail | None:
    if not cafe.email:
        return None
    if not db.query(OrderSettings.notify_email).filter(OrderSettings.cafe_id == cafe.id).scalar():
        return None
    lang = email_lang_for_country(cafe.country)
    x = _T[lang]
    when = _when(order.date, order.start_time, lang)
    exp = currency_exponent(order.currency)
    items = [(i.quantity, i.name, f"{i.price * i.quantity:.{exp}f} {order.currency}") for i in order.items]
    details = [(x["client"], order.client_nick), (x["pickup"], when)]
    if order.comment:
        details.append((x["comment"], order.comment))
    return _mail(
        cafe, lang, x["o_subject"].format(who=order.client_nick), x["o_heading"],
        x["o_body"].format(who=order.client_nick, when=when), x["o_badge"], "pending",
        details, x["o_note"],
        items, f"{order.total_value:.{exp}f} {order.currency}",
    )


def new_reservation_mail(r, cafe, db) -> Mail | None:
    if not cafe.email:
        return None
    if not db.query(ReservationSettings.notify_email).filter(
            ReservationSettings.cafe_id == cafe.id).scalar():
        return None
    lang = email_lang_for_country(cafe.country)
    x = _T[lang]
    pending = str(getattr(r.status, "value", r.status)) == "pending"
    k = "pending" if pending else "ok"
    when = _when(r.date, r.start_time, lang)
    details = [(x["guest"], r.guest_name), (x["term"], when), (x["guests"], str(r.guests))]
    if r.table is not None:
        details.append((x["table"], f"{r.table.seats}" + (f" ({r.table.label})" if r.table.label else "")))
    if r.guest_phone:
        details.append((x["phone"], r.guest_phone))
    if r.guest_email:
        details.append((x["email"], r.guest_email))
    if r.comment:
        details.append((x["comment"], r.comment))
    return _mail(
        cafe, lang, x[f"r_subject_{k}"].format(who=r.guest_name), x[f"r_heading_{k}"],
        x[f"r_body_{k}"].format(who=r.guest_name, when=when), x[f"r_badge_{k}"],
        "pending" if pending else "success", details, x["r_note"],
    )