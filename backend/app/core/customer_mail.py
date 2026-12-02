"""Maile do klientów: potwierdzenia, zmiany statusu i przypomnienia (zamówienia + rezerwacje).

Funkcje budujące (order_*, reservation_*) odczytują ORM, więc wołaj je póki sesja żyje.
Zwracają gotowy `Mail`, który można bezpiecznie przekazać do BackgroundTasks (`send`)."""
from __future__ import annotations

from dataclasses import dataclass
from html import escape

from app.core.currency import currency_exponent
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


def _val(x) -> str:
    return str(getattr(x, "value", x))


_TABLE_TYPES = {"standard": "Zwykły stolik", "communal": "Stół komunalny", "special": "Stolik specjalny"}


def _render(to: str, subject: str, heading: str, paragraphs: list[str],
            details: list[tuple[str, str]] = (), items: list[str] = (),
            total: str | None = None, note: str | None = None) -> Mail:
    footer = "Godziny podano w czasie lokalnym kawiarni."

    lines = ["Cześć!", "", *paragraphs, ""]
    lines += [f"{l}: {v}" for l, v in details]
    if items:
        lines += ["", "Pozycje:", *[f"  • {i}" for i in items]]
    if total:
        lines.append(f"Razem: {total}")
    if note:
        lines += ["", note]
    lines += ["", footer, "", "Pozdrawiamy,", "Zespół Caffenacci"]

    rows = "".join(
        f'<tr><td style="padding:4px 14px 4px 0;color:#6b5d50;vertical-align:top">{escape(l)}</td>'
        f'<td style="padding:4px 0"><strong>{escape(v)}</strong></td></tr>' for l, v in details
    )
    items_html = ""
    if items:
        items_html = ('<ul style="padding-left:18px;margin:12px 0">'
                      + "".join(f"<li>{escape(i)}</li>" for i in items) + "</ul>")
    total_html = f'<p style="font-size:16px"><strong>Razem: {escape(total)}</strong></p>' if total else ""
    note_html = (f'<p style="background:#f7f4ee;border-radius:6px;padding:10px 12px">{escape(note)}</p>'
                 if note else "")
    html = (
        '<div style="font-family:Arial,sans-serif;max-width:520px;margin:auto;color:#2b2118">'
        f'<h2 style="margin:0 0 12px">{escape(heading)}</h2>'
        + "".join(f"<p>{escape(p)}</p>" for p in paragraphs)
        + f'<table style="border-collapse:collapse;margin:12px 0">{rows}</table>'
        + items_html + total_html + note_html
        + f'<p style="color:#6b5d50;font-size:12px;margin-top:24px">{escape(footer)}<br>Zespół Caffenacci</p></div>'
    )
    return Mail(to, subject, "\n".join(lines), html)


# ══════════════════════════════════════════════════════════════════════════
# ZAMÓWIENIA
# ══════════════════════════════════════════════════════════════════════════

def _order_parts(order, cafe):
    details = [
        ("Kawiarnia", cafe.cafe_name),
        ("Adres", _addr(cafe)),
        ("Odbiór", f"{_date(order.date)} o {order.start_time}"),
    ]
    items = [f"{i.quantity}× {i.name} — {_money(i.price * i.quantity, order.currency)}" for i in order.items]
    return details, items, _money(order.total_value, order.currency)


def order_pending(order, cafe, to: str) -> Mail:
    details, items, total = _order_parts(order, cafe)
    return _render(
        to, f"Zamówienie przyjęte – {cafe.cafe_name}", "Twoje zamówienie oczekuje na realizację",
        ["Dziękujemy! Zamówienie zostało złożone i oczekuje na realizację przez kawiarnię. "
         "Płatność nastąpi na miejscu, przy odbiorze."],
        details, items, total,
        note="Zamówienie możesz anulować na swoim koncie najpóźniej 30 minut przed godziną odbioru.",
    )


def order_completed(order, cafe, to: str, points: int | None = None) -> Mail:
    details, items, total = _order_parts(order, cafe)
    paragraphs = ["Twoje zamówienie zostało zrealizowane. Dziękujemy i zapraszamy ponownie!"]
    if points and points > 0:
        paragraphs.append(f"Za to zamówienie naliczyliśmy Ci automatycznie {points} pkt. "
                          "w programie lojalnościowym kawiarni.")
    return _render(to, f"Zamówienie zrealizowane – {cafe.cafe_name}", "Zamówienie zrealizowane",
                   paragraphs, details, items, total)


_ORDER_CANCEL = {
    "client": "Anulowałeś to zamówienie.",
    "owner": "Zamówienie zostało anulowane przez kawiarnię.",
    "system": "Zamówienie zostało anulowane automatycznie, ponieważ kawiarnia nie zrealizowała go w terminie.",
}


def order_cancelled(order, cafe, to: str, by: str) -> Mail:
    details, items, total = _order_parts(order, cafe)
    return _render(to, f"Zamówienie anulowane – {cafe.cafe_name}", "Zamówienie zostało anulowane",
                   [_ORDER_CANCEL.get(by, _ORDER_CANCEL["owner"])], details, items, total)


def order_reminder(order, cafe, to: str) -> Mail:
    details, items, total = _order_parts(order, cafe)
    return _render(
        to, f"Przypomnienie o odbiorze zamówienia – {cafe.cafe_name}",
        "Twoje zamówienie czeka na odbiór",
        [f"Przypominamy, że Twoje zamówienie jest do odbioru już o {order.start_time} (za około 15 minut)."],
        details, items, total,
    )


# ══════════════════════════════════════════════════════════════════════════
# REZERWACJE
# ══════════════════════════════════════════════════════════════════════════

def _res_details(r, cafe, with_status: bool = False) -> list[tuple[str, str]]:
    d = [
        ("Kawiarnia", cafe.cafe_name),
        ("Adres", _addr(cafe)),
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
        d.append(("Status", "Oczekuje na potwierdzenie przez kawiarnię"))
    return d


def _owner_note(r) -> str | None:
    return f"Wiadomość od kawiarni: {r.owner_note}" if r.owner_note else None


def reservation_received(r, cafe, to: str) -> Mail:
    """Zaawansowana (od razu confirmed) albo prosta (pending) — treść zależy od statusu."""
    if _val(r.status) == "confirmed":
        return _render(
            to, f"Rezerwacja potwierdzona – {cafe.cafe_name}", "Rezerwacja potwierdzona",
            ["Twoja rezerwacja stolika została od razu potwierdzona. Do zobaczenia!"],
            _res_details(r, cafe),
            note="Rezerwację możesz anulować na swoim koncie najpóźniej 30 minut przed terminem.",
        )
    return _render(
        to, f"Rezerwacja wysłana – oczekuje na potwierdzenie – {cafe.cafe_name}",
        "Twoja rezerwacja oczekuje na potwierdzenie",
        ["Twoja prośba o rezerwację została wysłana do kawiarni. "
         "Gdy kawiarnia podejmie decyzję, poinformujemy Cię o niej e-mailem."],
        _res_details(r, cafe, with_status=True),
        note="Rezerwację możesz anulować na swoim koncie najpóźniej 30 minut przed terminem.",
    )


def reservation_confirmed(r, cafe, to: str) -> Mail:
    return _render(to, f"Rezerwacja potwierdzona – {cafe.cafe_name}", "Rezerwacja potwierdzona",
                   ["Kawiarnia potwierdziła Twoją rezerwację. Do zobaczenia!"],
                   _res_details(r, cafe), note=_owner_note(r))


def reservation_declined(r, cafe, to: str) -> Mail:
    return _render(to, f"Rezerwacja odrzucona – {cafe.cafe_name}", "Rezerwacja została odrzucona",
                   ["Niestety kawiarnia nie mogła przyjąć Twojej rezerwacji w tym terminie. "
                    "Zapraszamy do wyboru innego terminu."],
                   _res_details(r, cafe), note=_owner_note(r))


_RES_CANCEL = {
    "client": "Anulowałeś tę rezerwację.",
    "owner": "Rezerwacja została anulowana przez kawiarnię.",
    "system": "Rezerwacja wygasła — kawiarnia nie odpowiedziała przed terminem.",
}


def reservation_cancelled(r, cafe, to: str, by: str) -> Mail:
    return _render(to, f"Rezerwacja anulowana – {cafe.cafe_name}", "Rezerwacja została anulowana",
                   [_RES_CANCEL.get(by, _RES_CANCEL["owner"])],
                   _res_details(r, cafe), note=_owner_note(r) if by != "client" else None)


def reservation_reminder(r, cafe, to: str) -> Mail:
    return _render(to, f"Przypomnienie o rezerwacji – {cafe.cafe_name}, {r.start_time}",
                   "Przypomnienie o rezerwacji",
                   [f"Przypominamy o Twojej rezerwacji stolika dziś o {r.start_time} — odbędzie się już wkrótce."],
                   _res_details(r, cafe))