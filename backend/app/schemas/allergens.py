from __future__ import annotations

# ── Katalog alergenów ──────────────────────────────────────────────────────
# 14 alergenów z rozporządzenia UE nr 1169/2011. Klucze muszą być
# zsynchronizowane z katalogami na froncie:
#   caffenacci.company/src/allergens.ts   (wybór przez właściciela w Menu)
#   caffenacci.customer/src/allergens.ts  (wyświetlanie gościom)
# Etykiety i ikony żyją na froncie — backend zna klucze (walidacja) oraz
# etykiety PL/EN do SSR (app/core/seo_i18.py: ALLERGEN_LABELS).
# Kolejność w krotce = kolejność wyświetlania.

ALLERGEN_KEYS: tuple[str, ...] = (
    "gluten",
    "crustaceans",
    "eggs",
    "fish",
    "peanuts",
    "soy",
    "milk",
    "nuts",
    "celery",
    "mustard",
    "sesame",
    "sulphites",
    "lupin",
    "molluscs",
)

ALLOWED_ALLERGEN_KEYS = frozenset(ALLERGEN_KEYS)
_ORDER = {k: i for i, k in enumerate(ALLERGEN_KEYS)}


def normalize_allergens(keys) -> list[str]:
    """Usuwa duplikaty i sortuje wg kolejności katalogu."""
    return sorted(set(keys), key=lambda k: _ORDER.get(k, len(_ORDER)))