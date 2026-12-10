"""Jedno źródło prawdy o krajach kawiarni: kod ISO -> kanoniczna polska nazwa."""
from __future__ import annotations

from functools import lru_cache

from babel import Locale

from app.core.billing_prices import _norm

# Terytoria CLDR, które nie są krajami do wyboru.
_NOT_COUNTRIES = frozenset({"AC", "CP", "DG", "EA", "EU", "EZ", "IC", "TA", "UN", "XA", "XB", "ZZ", "QO"})

# Skróty i warianty spotykane w starych, wpisywanych ręcznie danych.
_ALIASES = {
    "usa": "US", "stany zjednoczone ameryki": "US", "uk": "GB", "anglia": "GB", "england": "GB",
    "scotland": "GB", "szkocja": "GB", "niderlandy": "NL", "holandia": "NL", "rpa": "ZA",
    "uae": "AE", "czech republic": "CZ", "korea": "KR", "turkiye": "TR",
}


def _valid(code: str) -> bool:
    return len(code) == 2 and code.isalpha() and code.isupper() and code not in _NOT_COUNTRIES


@lru_cache(maxsize=1)
def _pl() -> dict[str, str]:
    return {c: n for c, n in Locale("pl").territories.items() if _valid(c)}


@lru_cache(maxsize=1)
def _en() -> dict[str, str]:
    return {c: n for c, n in Locale("en").territories.items() if _valid(c)}


def country_name(code: str | None) -> str | None:
    """'PL' -> 'Polska'; nieznany kod -> None."""
    return _pl().get((code or "").strip().upper())


@lru_cache(maxsize=1)
def _index() -> dict[str, str]:
    idx: dict[str, str] = {}
    for names in (_en(), _pl()):
        for code, name in names.items():
            idx[_norm(name)] = code
    for code in _pl():
        idx[_norm(code)] = code
    idx.update(_ALIASES)
    return idx


def resolve_country_name(text: str | None) -> str | None:
    """Ręcznie wpisany kraj ('polska', 'Poland', 'PL') -> kanoniczna nazwa albo None."""
    code = _index().get(_norm(text))
    return _pl().get(code) if code else None