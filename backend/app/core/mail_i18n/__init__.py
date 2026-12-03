"""Katalogi tekstów maili do klientów. Jeden plik = jeden język (<kod ISO 639-1>.py z dict STRINGS).
Język jest 'dostępny' dopiero, gdy ma WSZYSTKIE klucze angielskiego katalogu niepuste."""
from __future__ import annotations

import pkgutil
import re
from dataclasses import dataclass
from functools import lru_cache
from importlib import import_module

from app.core.country_languages import languages_for_country
from app.core.languages import get_language

FALLBACK = "en"
LAYOUT_KEYS = ("hello", "signoff", "total", "auto", "tagline")


@lru_cache(maxsize=None)
def load_strings(code: str) -> dict[str, str] | None:
    if not re.fullmatch(r"[a-z]{2,3}", code or ""):
        return None
    try:
        mod = import_module(f"{__name__}.{code}")
    except ModuleNotFoundError:
        return None
    return dict(getattr(mod, "STRINGS", {}))


@lru_cache(maxsize=None)
def available_languages() -> frozenset[str]:
    base = load_strings(FALLBACK) or {}
    out = {FALLBACK}
    for m in pkgutil.iter_modules(__path__):
        s = load_strings(m.name)
        if s is not None and all(s.get(k) for k in base):
            out.add(m.name)
    return frozenset(out)


@dataclass(frozen=True)
class Catalog:
    lang: str
    strings: dict

    def __getitem__(self, key: str) -> str:
        return self.strings[key]

    @property
    def layout(self) -> dict:
        return {k: self.strings[k] for k in LAYOUT_KEYS}

    @property
    def direction(self) -> str:
        return get_language(self.lang).direction


def get_catalog(code: str) -> Catalog:
    code = code if code in available_languages() else FALLBACK
    return Catalog(code, load_strings(code))


def pick_mail_language(primary: str | None, secondary: str | None, country: str | None) -> str:
    """1) język podstawowy kawiarni = język kraju klienta, 2) język dodatkowy = język kraju klienta,
    3) angielski. Pomijamy języki bez kompletnego katalogu."""
    spoken = languages_for_country(country)
    ready = available_languages()
    for cand in (primary, secondary):
        if cand and cand in spoken and cand in ready:
            return cand
    return FALLBACK