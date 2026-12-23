"""Branding maili kawiarni: kolory z palety strony + styl z szablonu strony."""
from __future__ import annotations

import json
import re
from dataclasses import dataclass, replace

HEX = re.compile(r"^#[0-9A-Fa-f]{6}$")

_SANS = "-apple-system,'Segoe UI',Roboto,Helvetica,Arial,sans-serif"
_SERIF = "Georgia,'Times New Roman',serif"


@dataclass(frozen=True)
class Branding:
    # wartości domyślne = dotychczasowy wygląd maili (espresso-gold / classic)
    bg: str = "#f1ece4"
    card: str = "#ffffff"
    espresso: str = "#2b2118"
    coffee: str = "#5a4636"
    gold: str = "#c9962b"
    parchment: str = "#f7f4ee"
    border: str = "#e6dccd"
    muted: str = "#6b5d50"
    sans: str = _SANS
    heading: str = _SERIF
    r_card: int = 18
    r_box: int = 12
    r_btn: int = 10


# Kolejność: espresso, gold, parchment, cream, surface, text-body, text-muted, border
# (te same zmienne CSS co w custom_palette).
# Lustro caffenacci.customer/src/components/CafePage/palettes.ts — zmieniasz tam, zmień tu.
_KEYS = ("--espresso", "--gold", "--parchment", "--cream", "--surface", "--text-body", "--text-muted", "--border")
PALETTES: dict[str, tuple[str, ...]] = {
    "espresso-gold":   ("#110A04", "#B5720A", "#F0E4CC", "#FAFAF7", "#FFFFFF", "#3D2B1A", "#7A6050", "#E5D9CC"),
    "forest-sage":     ("#132018", "#5B8C5A", "#E7EFE1", "#F6F8F4", "#FFFFFF", "#2E3E32", "#6B7C6F", "#DCE5D6"),
    "midnight-berry":  ("#170B1F", "#B0559C", "#EFE1EC", "#F9F5F8", "#FFFFFF", "#3A2440", "#7C6B81", "#E4D6E1"),
    "ocean-breeze":    ("#0B1B24", "#2C8FA8", "#DFEEF2", "#F4FAFB", "#FFFFFF", "#233E46", "#6C848C", "#D4E6EA"),
    "rose-latte":      ("#2A1319", "#C97183", "#F6E2E6", "#FCF6F7", "#FFFFFF", "#4A2B31", "#8A6B70", "#EEDBDF"),
    "sunset-amber":    ("#26140A", "#D97A2E", "#F7E6D4", "#FDF7F0", "#FFFFFF", "#4A2C18", "#8A6E58", "#EEDCC6"),
    "graphite-steel":  ("#14181C", "#5C7A99", "#E4E9ED", "#F7F9FA", "#FFFFFF", "#2E363D", "#6C7780", "#DCE3E8"),
    "lavender-dream":  ("#1E1526", "#8B6FB0", "#EDE4F5", "#FAF7FC", "#FFFFFF", "#3E2E50", "#82749A", "#E3D9EE"),
    "olive-grove":     ("#1B1F0F", "#7A8C3F", "#E9EBD8", "#F8F9F2", "#FFFFFF", "#37401F", "#7A805F", "#DFE3CC"),
    "terracotta-clay": ("#26140D", "#C1602F", "#F3DFCF", "#FCF4EE", "#FFFFFF", "#4C2A1C", "#8C6C5B", "#EED9C9"),
    "arctic-mint":     ("#0B1F1B", "#2FA394", "#DAF0EA", "#F2FBF9", "#FFFFFF", "#20413A", "#638B83", "#CFE9E2"),
    "plum-noir":       ("#1C0B14", "#9C3B6B", "#EEDCE5", "#FAF3F6", "#FFFFFF", "#3E1E30", "#836274", "#E7D4DD"),
}

# template -> (krój nagłówków, zaokrąglenie karty, ramek, przycisku). Tylko fonty bezpieczne w mailach.
THEMES: dict[str, tuple[str, int, int, int]] = {
    "atelier":    ("'Cormorant Garamond',Georgia,'Times New Roman',serif", 22, 16, 999),
    "classic":    (_SERIF, 18, 12, 10),
    "modern":     (_SANS, 14, 10, 8),
    "magic":      ("Palatino,'Palatino Linotype',Georgia,serif", 24, 16, 999),
    "usa80s":     ("'Arial Black',Impact,sans-serif", 0, 0, 0),
    "expressive": ("'Trebuchet MS',Verdana,sans-serif", 28, 18, 999),
    "premium":    (_SERIF, 4, 4, 2),
    "industrial": ("'Courier New',Courier,monospace", 0, 0, 0),
    "glass":      (_SANS, 22, 16, 14),
    "futuristic": ("'Trebuchet MS',Verdana,sans-serif", 6, 4, 2),
    "tiles":      (_SANS, 8, 0, 0),
    "bookworm":   ("Georgia,'Times New Roman',serif", 4, 4, 4),
}


def _with_colors(b: Branding, v: dict) -> Branding:
    def pick(key: str, default: str) -> str:
        val = v.get(key)
        return val if isinstance(val, str) and HEX.match(val) else default   # walidacja = brak wstrzyknięć w CSS

    return replace(
        b,
        bg=pick("--cream", b.bg), card=pick("--surface", b.card),
        espresso=pick("--espresso", b.espresso), coffee=pick("--text-body", b.coffee),
        gold=pick("--gold", b.gold), parchment=pick("--parchment", b.parchment),
        border=pick("--border", b.border), muted=pick("--text-muted", b.muted),
    )


def branding_for_cafe(db, cafe_id: str) -> Branding:
    from app.models.site import CafeSite
    row = db.query(CafeSite.template, CafeSite.palette, CafeSite.custom_palette_colors).filter(
        CafeSite.cafe_id == cafe_id).first()
    b = Branding()
    if row is None:
        return b
    template, palette, custom_raw = row

    theme = THEMES.get(template)
    if theme:
        b = replace(b, heading=theme[0], r_card=theme[1], r_box=theme[2], r_btn=theme[3])

    colors = None
    if palette == "custom":
        try:
            colors = json.loads(custom_raw or "{}")
        except ValueError:
            colors = None
    elif palette in PALETTES:
        colors = dict(zip(_KEYS, PALETTES[palette]))
    return _with_colors(b, colors) if isinstance(colors, dict) else b
