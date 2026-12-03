"""Wspólny, markowy szablon maili Caffenacci (HTML + wersja tekstowa).

Jedno miejsce na wygląd: nagłówek z marką, karta z treścią, kolorowa plakietka statusu,
ramka ze szczegółami, tabela pozycji, blok z kodem, przycisk, stopka.
Wyłącznie tabele i style inline (kompatybilność z Gmail / Outlook / Apple Mail),
bez zewnętrznych obrazków i czcionek — nic nie może się "nie załadować".
"""
from __future__ import annotations

import re
from html import escape
from typing import Sequence

from app.core.config import settings
from app.core.email_branding import Branding

# ── Paleta (spójna z motywem espresso-gold na stronach kawiarni) ────────────
BG = "#f1ece4"
CARD = "#ffffff"
ESPRESSO = "#2b2118"
COFFEE = "#5a4636"
GOLD = "#c9962b"
PARCHMENT = "#f7f4ee"
BORDER = "#e6dccd"
MUTED = "#6b5d50"

SANS = "-apple-system,'Segoe UI',Roboto,Helvetica,Arial,sans-serif"
SERIF = "Georgia,'Times New Roman',serif"

# ton -> (tło plakietki, kolor tekstu)
TONES: dict[str, tuple[str, str]] = {
    "info":     ("#f3ece0", "#5a4636"),
    "success":  ("#e3f3e7", "#1f6b36"),
    "pending":  ("#fff1d1", "#8a5a00"),
    "danger":   ("#fde6e3", "#a3261b"),
    "reminder": ("#e5eefa", "#1d4f91"),
}

_L10N = {
    "pl": {
        "hello": "Cześć!",
        "signoff": "Pozdrawiamy,\nZespół Caffenacci",
        "total": "Razem",
        "auto": "Ta wiadomość została wysłana automatycznie — prosimy na nią nie odpowiadać.",
        "tagline": "Kawiarnie, menu i rezerwacje w jednym miejscu",
    },
    "en": {
        "hello": "Hi!",
        "signoff": "Best regards,\nThe Caffenacci team",
        "total": "Total",
        "auto": "This message was sent automatically — please do not reply to it.",
        "tagline": "Cafés, menus and reservations in one place",
    },
}


def _p(text: str) -> str:
    return escape(text).replace("\n", "<br>")


def _safe_url(url: str | None) -> str | None:
    return url if url and url.lower().startswith(("http://", "https://")) else None


def _a(url: str) -> str:
    return escape(url, quote=True)


def render_email(
    *,
    heading: str,
    paragraphs: Sequence[str] = (),
    lang: str = "pl",
    tone: str = "info",
    badge: str | None = None,
    eyebrow: str | None = None,
    preheader: str = "",
    details: Sequence[tuple] = (),          # (etykieta, wartość) lub (etykieta, wartość, href)
    items: Sequence[tuple] = (),            # (ilość, nazwa, cena_linii)
    total: str | None = None,
    steps: Sequence[str] = (),
    code: str | None = None,
    code_label: str = "Kod",
    note: str | None = None,
    cta: tuple[str, str] | None = None,     # (tekst, url)
    footer: Sequence[str] = (),
    l10n: dict | None = None,
    direction: str = "ltr",
    branding: Branding | None = None,
    title: str | None = None,
) -> tuple[str, str]:
    """Zwraca (text, html)."""
    l10n = l10n or _L10N.get(lang) or _L10N["en"]
    b = branding or Branding()
    BG, CARD, ESPRESSO, COFFEE = b.bg, b.card, b.espresso, b.coffee
    GOLD, PARCHMENT, BORDER, MUTED = b.gold, b.parchment, b.border, b.muted
    SANS, SERIF = b.sans, b.heading
    tone_bg, tone_fg = TONES.get(tone, TONES["info"])
    cta = (cta[0], _safe_url(cta[1])) if cta and _safe_url(cta[1]) else None
    site = _safe_url(settings.PUBLIC_SITE_URL) or ""

    # ── Wersja tekstowa ────────────────────────────────────────────────────
    t: list[str] = [l10n["hello"], "", heading, "", *paragraphs]
    if code:
        t += ["", f"{code_label}: {code}"]
    if steps:
        t += [""] + [f"{i}. {s}" for i, s in enumerate(steps, 1)]
    if details:
        t.append("")
        t += [f"{d[0]}: {d[1]}" for d in details]
    if items:
        t += ["", *[f"  • {q}× {n} — {p}" for q, n, p in items]]
    if total:
        t.append(f"{l10n['total']}: {total}")
    if note:
        t += ["", note]
    if cta:
        t += ["", f"{cta[0]}: {cta[1]}"]
    t += ["", *footer, "", l10n["signoff"], "", "—", l10n["auto"]]
    text = "\n".join(t)

    # ── HTML ───────────────────────────────────────────────────────────────
    h: list[str] = []

    # plakietka statusu
    if badge:
        h.append(
            f'<div style="text-align:center;margin:0 0 14px"><span style="display:inline-block;padding:5px 14px;'
            f'border-radius:999px;background:{tone_bg};color:{tone_fg};font:700 12px {SANS};'
            f'letter-spacing:.6px;text-transform:uppercase">{escape(badge)}</span></div>'
        )
    if eyebrow:
        h.append(
            f'<div style="text-align:center;font:600 13px {SANS};color:{MUTED};letter-spacing:.4px;'
            f'margin:0 0 6px">{escape(eyebrow)}</div>'
        )
    h.append(
        f'<h1 style="margin:0 0 18px;text-align:center;font:700 26px/1.25 {SERIF};color:{ESPRESSO}">{escape(heading)}</h1>'
    )
    for para in paragraphs:
        h.append(f'<p style="margin:0 0 14px;font:400 15px/1.6 {SANS};color:{COFFEE}">{_p(para)}</p>')

    # kod
    if code:
        h.append(
            f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="margin:22px 0">'
            f'<tr><td align="center" style="background:{PARCHMENT};border:2px dashed {GOLD};border-radius:12px;padding:20px 12px">'
            f'<div style="font:600 11px {SANS};color:{MUTED};letter-spacing:1.5px;text-transform:uppercase;margin-bottom:8px">'
            f'{escape(code_label)}</div>'
            f'<div style="font:700 34px/1.1 \'SFMono-Regular\',Menlo,Consolas,monospace;letter-spacing:8px;color:{ESPRESSO};'
            f'padding-left:8px">{escape(code)}</div></td></tr></table>'
        )

    # kroki
    if steps:
        rows = "".join(
            f'<tr><td valign="top" width="34" style="padding:7px 0"><div style="width:24px;height:24px;border-radius:12px;'
            f'background:{GOLD};color:#fff;font:700 13px/24px {SANS};text-align:center">{i}</div></td>'
            f'<td style="padding:7px 0;font:400 14px/1.55 {SANS};color:{COFFEE}">{_p(s)}</td></tr>'
            for i, s in enumerate(steps, 1)
        )
        h.append(f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="margin:14px 0">{rows}</table>')

    # szczegóły
    if details:
        rows = []
        for n, d in enumerate(details):
            label, value = d[0], d[1]
            href = _safe_url(d[2]) if len(d) > 2 else None
            val = escape(value)
            if href:
                val = f'<a href="{_a(href)}" style="color:{ESPRESSO};text-decoration:underline">{val}</a>'
            border = f"border-top:1px solid {BORDER};" if n else ""
            rows.append(
                f'<tr><td valign="top" style="{border}padding:10px 14px 10px 0;font:400 13px/1.4 {SANS};color:{MUTED};'
                f'white-space:nowrap">{escape(label)}</td>'
                f'<td valign="top" align="right" style="{border}padding:10px 0;font:600 14px/1.4 {SANS};color:{ESPRESSO};'
                f'text-align:right">{val}</td></tr>'
            )
        h.append(
            f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" '
            f'style="margin:18px 0;background:{PARCHMENT};border-radius:12px"><tr><td style="padding:6px 18px">'
            f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0">{"".join(rows)}</table>'
            f'</td></tr></table>'
        )

    # pozycje + suma
    if items:
        rows = "".join(
            f'<tr><td valign="top" width="44" style="padding:9px 0;border-bottom:1px solid {BORDER};'
            f'font:700 14px {SANS};color:{GOLD}">{escape(str(q))}×</td>'
            f'<td valign="top" style="padding:9px 8px 9px 0;border-bottom:1px solid {BORDER};font:400 14px/1.4 {SANS};'
            f'color:{ESPRESSO}">{escape(n)}</td>'
            f'<td valign="top" align="right" style="padding:9px 0;border-bottom:1px solid {BORDER};font:600 14px {SANS};'
            f'color:{ESPRESSO};white-space:nowrap;text-align:right">{escape(p)}</td></tr>'
            for q, n, p in items
        )
        if total:
            rows += (
                f'<tr><td colspan="2" style="padding:14px 0 0;font:700 15px {SANS};color:{ESPRESSO}">{escape(l10n["total"])}</td>'
                f'<td align="right" style="padding:14px 0 0;font:700 18px {SERIF};color:{ESPRESSO};white-space:nowrap;'
                f'text-align:right">{escape(total)}</td></tr>'
            )
        h.append(f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="margin:18px 0">{rows}</table>')
    elif total:
        h.append(f'<p style="text-align:right;margin:0 0 14px;font:700 18px {SERIF};color:{ESPRESSO}">'
                 f'{escape(l10n["total"])}: {escape(total)}</p>')

    # notatka
    if note:
        h.append(
            f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="margin:18px 0">'
            f'<tr><td style="background:#fffaf0;border-left:4px solid {GOLD};border-radius:6px;padding:12px 16px;'
            f'font:400 13px/1.55 {SANS};color:{COFFEE}">{_p(note)}</td></tr></table>'
        )

    # przycisk
    if cta:
        h.append(
            f'<table role="presentation" align="center" cellpadding="0" cellspacing="0" style="margin:26px auto 4px">'
            f'<tr><td align="center" bgcolor="{ESPRESSO}" style="border-radius:10px">'
            f'<a href="{_a(cta[1])}" style="display:inline-block;padding:14px 30px;font:700 15px {SANS};color:#ffffff;'
            f'text-decoration:none;border-radius:10px">{escape(cta[0])}</a></td></tr></table>'
        )

    if footer:
        h.append(
            f'<p style="margin:22px 0 0;font:400 12px/1.5 {SANS};color:{MUTED};text-align:center">'
            f'{"<br>".join(escape(f) for f in footer)}</p>'
        )

    signoff = _p(l10n["signoff"])
    brand_link = (f'<a href="{_a(site)}" style="color:{ESPRESSO};text-decoration:none">Caffenacci</a>'
                  if site else "Caffenacci")
    preheader_html = (
        f'<div style="display:none;max-height:0;overflow:hidden;opacity:0;color:transparent;mso-hide:all">'
        f'{escape(preheader or heading)}{"&#8199;&zwnj;" * 40}</div>'
    )

    html = (
        '<!doctype html><html lang="' + lang + '" dir="' + direction + '"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1">'
        '<meta name="color-scheme" content="light"><meta name="supported-color-schemes" content="light">'
        f'<title>{escape(title or heading)}</title></head>'
        f'<body style="margin:0;padding:0;background:{BG}">{preheader_html}'
        f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" bgcolor="{BG}" style="background:{BG}">'
        f'<tr><td align="center" style="padding:28px 12px">'
        f'<table role="presentation" width="600" cellpadding="0" cellspacing="0" style="width:100%;max-width:600px">'
        # nagłówek marki
        f'<tr><td align="center" style="padding:0 0 18px">'
        f'<div style="font:700 24px {SERIF};color:{ESPRESSO};letter-spacing:.5px">{brand_link}</div>'
        f'<div style="font:400 12px {SANS};color:{MUTED};margin-top:4px">{escape(l10n["tagline"])}</div></td></tr>'
        # karta
        f'<tr><td style="background:{CARD};border:1px solid {BORDER};border-radius:18px;overflow:hidden">'
        f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0">'
        f'<tr><td style="height:6px;line-height:6px;font-size:0;background:{GOLD}">&nbsp;</td></tr>'
        f'<tr><td style="padding:34px 32px 30px">{"".join(h)}'
        f'<p style="margin:26px 0 0;font:400 14px/1.6 {SANS};color:{COFFEE}">{signoff}</p>'
        f'</td></tr></table></td></tr>'
        # stopka
        f'<tr><td align="center" style="padding:20px 16px 0;font:400 12px/1.6 {SANS};color:{MUTED}">'
        f'{escape(l10n["auto"])}<br>© Caffenacci</td></tr>'
        f'</table></td></tr></table></body></html>'
    )
    radii = {"18": b.r_card, "12": b.r_box, "10": b.r_btn}
    html = re.sub(r"border-radius:(18|12|10)px", lambda m: f"border-radius:{radii[m.group(1)]}px", html)
    return text, html
