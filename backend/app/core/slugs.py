from __future__ import annotations

import hashlib
import re
import unicodedata
import uuid
from datetime import timedelta

from sqlalchemy.orm import Session

from app.core.time import utcnow

try:
    from text_unidecode import unidecode
except ModuleNotFoundError:  # Keep the API importable before optional transliteration deps are installed.
    unidecode = None

MAX_SLUG_LEN = 80
FALLBACK = "lokal"

# Ile dawnych adresów może trzymać jedna kawiarnia i jak długo.
MAX_RESERVED_SLUGS = 2
SLUG_RESERVATION = timedelta(days=365)

# Slugi, które nigdy nie mogą zostać nadane kawiarni (kolizje z trasami / plikami).
RESERVED_SLUGS = frozenset({
    "api", "admin", "kawiarnia", "kawiarnie", "cafe", "cafes", "konto", "preview",
    "assets", "static", "uploads", "sitemap", "robots", "favicon", "docs", "redoc",
    "openapi", "health", "auth", "me", "profile", "site", "billing", "client-auth",
    "employee-auth", "menu", "order", "orders", "review", "reviews", "loyalty",
    "reservation", "reservations", "news", "login", "register", "logout", "panel",
    "www", "app", "null", "undefined",
})

# NFKD nie rozkłada ł/Ł (i kilku innych) — mapujemy jawnie.
_TRANSLIT = str.maketrans({
    "ł": "l", "Ł": "l", "ø": "o", "Ø": "o", "đ": "d", "Đ": "d",
    "ß": "ss", "æ": "ae", "Æ": "ae", "œ": "oe", "Œ": "oe",
})


def _truncate(slug: str, max_len: int) -> str:
    """Ucina na granicy słowa (myślnika), jeśli się da."""
    if len(slug) <= max_len:
        return slug
    cut = slug[:max_len]
    if slug[max_len] != "-" and "-" in cut:
        cut = cut.rsplit("-", 1)[0]
    return cut.strip("-")


def _fold(text: str) -> str:
    """ASCII-fold: łacińskie diakrytyki jak dotąd (NFKD), reszta pism przez transliterację."""
    out: list[str] = []
    for ch in text:
        if ord(ch) < 128:
            out.append(ch)
            continue
        base = "".join(c for c in unicodedata.normalize("NFKD", ch) if ord(c) < 128)
        if base:
            out.append(base)
        elif unidecode and unicodedata.category(ch)[0] in "LNM":
            out.append(unidecode(ch).replace("[?]", ""))
    return "".join(out)


def slugify(text: str, max_len: int = MAX_SLUG_LEN) -> str:
    """'Pod Lipą — Łódź' -> 'pod-lipa-lodz'. Tylko [a-z0-9-], bez podwójnych
    myślników, max `max_len` znaków (ucinane na granicy słowa)."""
    text = (text or "").translate(_TRANSLIT)
    ascii_only = _fold(text).lower()
    slug = re.sub(r"[^a-z0-9]+", "-", ascii_only).strip("-")
    return _truncate(slug, max_len)


def city_slug_of(city: str | None) -> str:
    """Nigdy pusty: transliteracja, a gdy się nie da (same emoji itp.) – stabilny skrót."""
    s = slugify(city or "")
    if s:
        return s
    return "c-" + hashlib.sha1((city or "").strip().lower().encode()).hexdigest()[:8]


def build_cafe_slug(cafe_name: str, city: str) -> str:
    """'Pod Lipą' + 'Warszawa' -> 'pod-lipa-warszawa'.
    Jeśli nazwa już zawiera miasto ('Warszawa Coffee'), nie dubluje go."""
    name_slug = slugify(cafe_name)
    city_slug = slugify(city)

    if not city_slug:
        return name_slug or FALLBACK
    if not name_slug:
        return f"{FALLBACK}-{city_slug}"
    if f"-{city_slug}-" in f"-{name_slug}-":
        return name_slug

    room = MAX_SLUG_LEN - len(city_slug) - 1
    if room < 10:  # absurdalnie długie miasto
        return slugify(f"{name_slug}-{city_slug}")
    return f"{_truncate(name_slug, room)}-{city_slug}"


def _with_suffix(base: str, n: int) -> str:
    suffix = f"-{n}"
    return _truncate(base, MAX_SLUG_LEN - len(suffix)) + suffix


def slug_matches(slug: str | None, cafe_name: str, city: str) -> bool:
    """Czy obecny adres nadal pasuje do nazwy i miasta (także z sufiksem -2, -3…)."""
    if not slug:
        return False
    base = build_cafe_slug(cafe_name, city)
    if slug == base:
        return True
    n = slug.rsplit("-", 1)[-1]
    return n.isdigit() and int(n) >= 2 and slug == _with_suffix(base, int(n))


def _is_taken(slug: str, db: Session, exclude_cafe_id: str | None) -> bool:
    from app.models.cafe import Cafe
    from app.models.slug_history import CafeSlugHistory

    if slug in RESERVED_SLUGS:
        return True

    q = db.query(Cafe.id).filter(Cafe.slug == slug)
    if exclude_cafe_id:
        q = q.filter(Cafe.id != exclude_cafe_id)
    if q.first():
        return True

    # Dawny slug innej kawiarni jest zajęty tylko do końca rezerwacji.
    h = db.query(CafeSlugHistory.id).filter(
        CafeSlugHistory.slug == slug, CafeSlugHistory.expires_at > utcnow())
    if exclude_cafe_id:
        h = h.filter(CafeSlugHistory.cafe_id != exclude_cafe_id)
    return h.first() is not None


def generate_unique_slug(
    cafe_name: str,
    city: str,
    db: Session,
    exclude_cafe_id: str | None = None,
) -> str:
    """Unikalny slug nazwa-miasto; przy kolizji sufiks -2, -3, ..."""
    base = build_cafe_slug(cafe_name, city)
    if not _is_taken(base, db, exclude_cafe_id):
        return base

    for n in range(2, 1000):
        candidate = _with_suffix(base, n)
        if not _is_taken(candidate, db, exclude_cafe_id):
            return candidate

    # Skrajny przypadek — praktycznie nieosiągalny
    return f"{_truncate(base, MAX_SLUG_LEN - 9)}-{uuid.uuid4().hex[:8]}"


def was_ever_published(cafe_id: str, db: Session) -> bool:
    from app.models.site import CafeSite

    row = db.query(CafeSite.published_at).filter(CafeSite.cafe_id == cafe_id).first()
    return bool(row and row[0])


def apply_slug_change(cafe, db: Session, *, reserve_old: bool = True) -> bool:
    """Przelicza slug z aktualnych cafe_name/city. Stary adres trafia do historii
    tylko, jeśli strona była kiedykolwiek opublikowana i reserve_old=True.
    NIE commituje — robi to wołający. Limity częstotliwości: core/slug_policy.py."""
    from app.models.slug_history import CafeSlugHistory

    old_slug = cafe.slug
    if slug_matches(old_slug, cafe.cafe_name, cafe.city):
        return False
    new_slug = generate_unique_slug(cafe.cafe_name, cafe.city, db, exclude_cafe_id=cafe.id)
    if new_slug == old_slug:
        return False

    # Wpisy dla nowego adresu są własne albo wygasłe; dla starego — nieaktualne.
    db.query(CafeSlugHistory).filter(
        CafeSlugHistory.slug.in_([s for s in (new_slug, old_slug) if s]),
    ).delete(synchronize_session=False)

    cafe.slug = new_slug

    if old_slug and reserve_old and was_ever_published(cafe.id, db):
        now = utcnow()
        db.add(CafeSlugHistory(cafe_id=cafe.id, slug=old_slug,
                               created_at=now, expires_at=now + SLUG_RESERVATION))
    db.flush()

    # Twardy limit: nadmiarowe (najstarsze) adresy wracają do puli.
    extra = (
        db.query(CafeSlugHistory)
        .filter(CafeSlugHistory.cafe_id == cafe.id)
        .order_by(CafeSlugHistory.created_at.desc())
        .offset(MAX_RESERVED_SLUGS)
        .all()
    )
    for row in extra:
        db.delete(row)
    db.flush()
    return True


def purge_expired_slugs(db: Session) -> int:
    from app.models.slug_history import CafeSlugHistory

    n = db.query(CafeSlugHistory).filter(
        CafeSlugHistory.expires_at <= utcnow()).delete(synchronize_session=False)
    db.commit()
    return n


def resolve_slug(slug: str, db: Session):
    """Zwraca (cafe, is_current). is_current=False => slug z historii (-> 301)."""
    from app.models.cafe import Cafe
    from app.models.slug_history import CafeSlugHistory

    cafe = db.query(Cafe).filter(Cafe.slug == slug).first()
    if cafe:
        return cafe, True

    row = db.query(CafeSlugHistory).filter(
        CafeSlugHistory.slug == slug, CafeSlugHistory.expires_at > utcnow()).first()
    if row:
        cafe = db.query(Cafe).filter(Cafe.id == row.cafe_id).first()
        if cafe:
            return cafe, False
    return None, False
