"""Kraj użytkownika -> języki, w których można do niego pisać (wybór języka maili)."""
from __future__ import annotations

import re

_RAW: dict[str, str] = {
    "PL": "pl", "GB": "en", "IE": "en ga", "US": "en es", "CA": "en fr", "AU": "en", "NZ": "en mi",
    "ZA": "en af zu xh st", "MT": "mt en", "SG": "en zh ms ta", "PH": "tl en", "NG": "en ha yo ig",
    "KE": "sw en", "TZ": "sw en", "UG": "sw en", "GH": "en", "ZW": "en sn", "MW": "en ny", "RW": "rw en fr",
    "DE": "de", "AT": "de", "LI": "de", "CH": "de fr it", "LU": "lb fr de", "FR": "fr", "SN": "fr",
    "BE": "nl fr de", "NL": "nl fy", "IT": "it", "ES": "es ca eu gl", "PT": "pt", "BR": "pt",
    "AR": "es", "MX": "es", "CL": "es", "CO": "es", "PE": "es", "VE": "es", "UY": "es", "BO": "es",
    "PY": "es", "EC": "es", "CR": "es", "PA": "es", "GT": "es", "HN": "es", "SV": "es", "NI": "es",
    "DO": "es", "CU": "es", "PR": "es en",
    "CZ": "cs", "SK": "sk", "HU": "hu", "RO": "ro", "MD": "ro", "BG": "bg", "HR": "hr", "SI": "sl",
    "RS": "sr", "BA": "bs hr sr", "ME": "sr", "MK": "mk", "AL": "sq", "GR": "el", "CY": "el tr",
    "TR": "tr", "UA": "uk", "BY": "be ru", "RU": "ru", "LT": "lt", "LV": "lv", "EE": "et",
    "FI": "fi sv", "SE": "sv", "NO": "no", "DK": "da", "IS": "is",
    "GE": "ka", "AM": "hy", "AZ": "az", "KZ": "kk ru", "KG": "ky ru", "UZ": "uz", "TJ": "tg",
    "TM": "tk", "MN": "mn",
    "JP": "ja", "KR": "ko", "CN": "zh", "HK": "zh en", "TW": "zh", "MY": "ms en zh ta", "ID": "id",
    "TH": "th", "VN": "vi", "KH": "km", "LA": "lo", "MM": "my",
    "IN": "hi en bn ta te mr gu kn ml pa or ur", "PK": "ur en pa sd ps", "BD": "bn", "LK": "si ta",
    "NP": "ne", "AF": "ps fa", "IR": "fa", "IQ": "ar ku", "IL": "he ar", "ET": "am", "SO": "so",
    "MG": "mg fr",
}
_ARABIC = ("SA", "AE", "QA", "KW", "BH", "OM", "YE", "JO", "LB", "SY", "EG", "LY", "TN", "DZ", "MA", "SD", "PS")
_RAW.update(dict.fromkeys(_ARABIC, "ar"))

COUNTRY_LANGUAGES: dict[str, frozenset[str]] = {c: frozenset(v.split()) for c, v in _RAW.items()}

# Prefiksy telefoniczne (bez "+") -> kraj. Dopasowanie po najdłuższym prefiksie.
_DIAL = {
    "48": "PL", "49": "DE", "44": "GB", "33": "FR", "39": "IT", "34": "ES", "351": "PT", "31": "NL",
    "32": "BE", "352": "LU", "41": "CH", "43": "AT", "420": "CZ", "421": "SK", "36": "HU", "40": "RO",
    "359": "BG", "385": "HR", "386": "SI", "381": "RS", "30": "GR", "90": "TR", "380": "UA", "375": "BY",
    "7": "RU", "370": "LT", "371": "LV", "372": "EE", "358": "FI", "46": "SE", "47": "NO", "45": "DK",
    "354": "IS", "353": "IE", "1": "US", "52": "MX", "55": "BR", "54": "AR", "56": "CL", "57": "CO",
    "81": "JP", "82": "KR", "86": "CN", "852": "HK", "65": "SG", "60": "MY", "62": "ID", "66": "TH",
    "84": "VN", "855": "KH", "63": "PH", "91": "IN", "92": "PK", "880": "BD", "971": "AE", "966": "SA",
    "972": "IL", "20": "EG", "27": "ZA", "61": "AU", "64": "NZ", "995": "GE", "374": "AM", "994": "AZ",
    "356": "MT", "357": "CY", "355": "AL", "389": "MK", "387": "BA", "382": "ME", "373": "MD",
}


def languages_for_country(code: str | None) -> frozenset[str]:
    return COUNTRY_LANGUAGES.get((code or "").upper(), frozenset())


def country_from_phone(phone: str | None) -> str | None:
    p = (phone or "").strip()
    if not p.startswith("+"):
        return None
    digits = p[1:]
    for n in (4, 3, 2, 1):
        hit = _DIAL.get(digits[:n])
        if hit:
            return hit
    return None


def country_from_request(request) -> str | None:
    """Kraj z nagłówka Cloudflare (tak samo jak w cafe_search.py)."""
    code = (request.headers.get("cf-ipcountry") or "").strip().upper()
    return code if re.fullmatch(r"[A-Z]{2}", code) and code not in ("XX", "T1") else None


def remember_country(client, request, db) -> None:
    """Odświeża kraj klienta, jeśli CDN go podaje i się zmienił."""
    code = country_from_request(request)
    if code and client.country_code != code:
        client.country_code = code
        db.commit()


def client_country(db, client_id: str | None) -> str | None:
    if not client_id:
        return None
    from app.models.client import Client
    row = db.query(Client.country_code, Client.phone).filter(Client.id == client_id).first()
    if not row:
        return None
    return row[0] or country_from_phone(row[1])