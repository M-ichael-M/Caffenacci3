"""Maile do klientów: potwierdzenia, zmiany statusu i przypomnienia (zamówienia + rezerwacje).

Funkcje budujące (order_*, reservation_*) odczytują ORM, więc wołaj je póki sesja żyje.
Zwracają gotowy `Mail`, który można bezpiecznie przekazać do BackgroundTasks (`send`).
Wygląd żyje w app/core/email_layout.py."""
from __future__ import annotations

from dataclasses import dataclass
from urllib.parse import quote

from app.core.config import settings
from app.core.currency import currency_exponent
from app.core.email_layout import render_email
from app.core.emailer import _send_safely


@dataclass(frozen=True)
class Mail:
    to: str
    subject: str
    text: str
    html: str


def send(mail: Mail | None) -> None:
    if mail:
        _send_safely(mail.to, mail.subject, mail.text, mail.html)


# ── Formatowanie ────────────────────────────────────────────────────────────

def _money(v: float, cur: str) -> str:
    return f"{v:.{currency_exponent(cur)}f}".replace(".", ",") + f" {cur}"


def _date(s: str) -> str:
    y, m, d = s.split("-")
    return f"{d}.{m}.{y}"


def _addr(cafe) -> str:
    return f"{cafe.street} {cafe.building_number}, {cafe.postal_code} {cafe.city}"


def _maps_url(cafe) -> str:
    return "https://www.google.com/maps/search/?api=1&query=" + quote(f"{cafe.cafe_name}, {_addr(cafe)}")


def _cafe_cta(cafe) -> tuple[str, str] | None:
    if not getattr(cafe, "slug", None):
        return None
    return ("Zobacz kawiarnię", f"{settings.PUBLIC_SITE_URL.rstrip('/')}/kawiarnia/{quote(cafe.slug, safe='')}")


def _val(x) -> str:
    return str(getattr(x, "value", x))


_TABLE_TYPES = {"standard": "Zwykły stolik", "communal": "Stół komunalny", "special": "Stolik specjalny"}

_FOOTER = ["Godziny podano w czasie lokalnym kawiarni."]


def _render(to: str, subject: str, heading: str, paragraphs: list[str], cafe,
            details: list[tuple] = (), items: list[tuple] = (), total: str | None = None,
            note: str | None = None, *, tone: str = "info", badge: str | None = None,
            preheader: str = "") -> Mail:
    text, html = render_email(
        heading=heading, paragraphs=paragraphs, lang="pl", tone=tone, badge=badge,
        eyebrow=cafe.cafe_name, preheader=preheader or heading, details=details, items=items,
        total=total, note=note, cta=_cafe_cta(cafe), footer=_FOOTER, title=subject,
    )
    return Mail(to, subject, text, html)


# ══════════════════════════════════════════════════════════════════════════
# ZAMÓWIENIA
# ══════════════════════════════════════════════════════════════════════════

def _order_parts(order, cafe):
    details = [
        ("Kawiarnia", cafe.cafe_name),
        ("Adres", _addr(cafe), _maps_url(cafe)),
        ("Odbiór", f"{_date(order.date)} o {order.start_time}"),
    ]
    items = [(i.quantity, i.name, _money(i.price * i.quantity, order.currency)) for i in order.items]
    return details, items, _money(order.total_value, order.currency)


def order_pending(order, cafe, to: str) -> Mail:
    details, items, total = _order_parts(order, cafe)
    return _render(
        to, f"Zamówienie przyjęte – {cafe.cafe_name}", "Zamówienie czeka na realizację",
        ["Dziękujemy! Zamówienie zostało złożone i oczekuje na realizację przez kawiarnię. "
         "Płatność nastąpi na miejscu, przy odbiorze."],
        cafe, details, items, total,
        note="Zamówienie możesz anulować na swoim koncie najpóźniej 30 minut przed godziną odbioru.",
        tone="pending", badge="Oczekuje na realizację",
        preheader=f"Odbiór {_date(order.date)} o {order.start_time} · {total}",
    )


def order_completed(order, cafe, to: str, points: int | None = None) -> Mail:
    details, items, total = _order_parts(order, cafe)
    paragraphs = ["Twoje zamówienie zostało zrealizowane. Dziękujemy i zapraszamy ponownie!"]
    note = None
    if points and points > 0:
        note = f"Za to zamówienie naliczyliśmy Ci automatycznie {points} pkt w programie lojalnościowym kawiarni."
    return _render(to, f"Zamówienie zrealizowane – {cafe.cafe_name}", "Smacznego!", paragraphs, cafe,
                   details, items, total, note,
                   tone="success", badge="Zrealizowane",
                   preheader="Twoje zamówienie zostało zrealizowane. Dziękujemy!")


_ORDER_CANCEL = {
    "client": "Anulowałeś to zamówienie.",
    "owner": "Zamówienie zostało anulowane przez kawiarnię.",
    "system": "Zamówienie zostało anulowane automatycznie, ponieważ kawiarnia nie zrealizowała go w terminie.",
}


def order_cancelled(order, cafe, to: str, by: str) -> Mail:
    details, items, total = _order_parts(order, cafe)
    msg = _ORDER_CANCEL.get(by, _ORDER_CANCEL["owner"])
    return _render(to, f"Zamówienie anulowane – {cafe.cafe_name}", "Zamówienie zostało anulowane",
                   [msg], cafe, details, items, total,
                   tone="danger", badge="Anulowane", preheader=msg)


def order_reminder(order, cafe, to: str) -> Mail:
    details, items, total = _order_parts(order, cafe)
    return _render(
        to, f"Przypomnienie o odbiorze zamówienia – {cafe.cafe_name}",
        "Twoje zamówienie czeka na odbiór",
        [f"Przypominamy, że Twoje zamówienie jest do odbioru już o {order.start_time} (za około 15 minut)."],
        cafe, details, items, total,
        tone="reminder", badge="Przypomnienie",
        preheader=f"Odbiór dziś o {order.start_time} – {cafe.cafe_name}",
    )


# ══════════════════════════════════════════════════════════════════════════
# REZERWACJE
# ══════════════════════════════════════════════════════════════════════════

def _res_details(r, cafe, with_status: bool = False) -> list[tuple]:
    d: list[tuple] = [
        ("Kawiarnia", cafe.cafe_name),
        ("Adres", _addr(cafe), _maps_url(cafe)),
        ("Termin", f"{_date(r.date)} o {r.start_time}"),
        ("Liczba gości", str(r.guests)),
    ]
    if r.table is not None:
        label = _TABLE_TYPES.get(_val(r.table.table_type), "Stolik")
        label += f", {r.table.seats} os."
        if r.table.label:
            label += f" ({r.table.label})"
        d.append(("Stolik", label))
    if r.comment:
        d.append(("Twój komentarz", r.comment))
    if with_status:
        d.append(("Status", "Oczekuje na potwierdzenie"))
    return d


def _owner_note(r) -> str | None:
    return f"Wiadomość od kawiarni: {r.owner_note}" if r.owner_note else None


def reservation_received(r, cafe, to: str) -> Mail:
    """Zaawansowana (od razu confirmed) albo prosta (pending) — treść zależy od statusu."""
    when = f"{_date(r.date)} o {r.start_time}"
    if _val(r.status) == "confirmed":
        return _render(
            to, f"Rezerwacja potwierdzona – {cafe.cafe_name}", "Rezerwacja potwierdzona",
            ["Twoja rezerwacja stolika została od razu potwierdzona. Do zobaczenia!"],
            cafe, _res_details(r, cafe),
            note="Rezerwację możesz anulować na swoim koncie najpóźniej 30 minut przed terminem.",
            tone="success", badge="Potwierdzona", preheader=f"Stolik czeka: {when}",
        )
    return _render(
        to, f"Rezerwacja wysłana – oczekuje na potwierdzenie – {cafe.cafe_name}",
        "Prośba o rezerwację wysłana",
        ["Twoja prośba o rezerwację trafiła do kawiarni. "
         "Gdy kawiarnia podejmie decyzję, poinformujemy Cię o niej e-mailem."],
        cafe, _res_details(r, cafe, with_status=True),
        note="Rezerwację możesz anulować na swoim koncie najpóźniej 30 minut przed terminem.",
        tone="pending", badge="Oczekuje na potwierdzenie", preheader=f"Termin: {when}",
    )


def reservation_confirmed(r, cafe, to: str) -> Mail:
    return _render(to, f"Rezerwacja potwierdzona – {cafe.cafe_name}", "Rezerwacja potwierdzona",
                   ["Kawiarnia potwierdziła Twoją rezerwację. Do zobaczenia!"],
                   cafe, _res_details(r, cafe), note=_owner_note(r),
                   tone="success", badge="Potwierdzona",
                   preheader=f"Stolik czeka: {_date(r.date)} o {r.start_time}")


def reservation_declined(r, cafe, to: str) -> Mail:
    return _render(to, f"Rezerwacja odrzucona – {cafe.cafe_name}", "Rezerwacja została odrzucona",
                   ["Niestety kawiarnia nie mogła przyjąć Twojej rezerwacji w tym terminie. "
                    "Zapraszamy do wyboru innego terminu."],
                   cafe, _res_details(r, cafe), note=_owner_note(r),
                   tone="danger", badge="Odrzucona",
                   preheader="Kawiarnia nie mogła przyjąć rezerwacji w tym terminie.")


_RES_CANCEL = {
    "client": "Anulowałeś tę rezerwację.",
    "owner": "Rezerwacja została anulowana przez kawiarnię.",
    "system": "Rezerwacja wygasła — kawiarnia nie odpowiedziała przed terminem.",
}


def reservation_cancelled(r, cafe, to: str, by: str) -> Mail:
    msg = _RES_CANCEL.get(by, _RES_CANCEL["owner"])
    return _render(to, f"Rezerwacja anulowana – {cafe.cafe_name}", "Rezerwacja została anulowana",
                   [msg], cafe, _res_details(r, cafe), note=_owner_note(r) if by != "client" else None,
                   tone="danger", badge="Anulowana", preheader=msg)


def reservation_reminder(r, cafe, to: str) -> Mail:
    return _render(to, f"Przypomnienie o rezerwacji – {cafe.cafe_name}, {r.start_time}",
                   "Za chwilę Twoja rezerwacja",
                   [f"Przypominamy o Twojej rezerwacji stolika dziś o {r.start_time} — odbędzie się już wkrótce."],
                   cafe, _res_details(r, cafe),
                   tone="reminder", badge="Przypomnienie",
                   preheader=f"Rezerwacja dziś o {r.start_time} – {cafe.cafe_name}")
