from __future__ import annotations
from pydantic import BaseModel, Field, EmailStr, field_validator, model_validator
from typing import List, Optional
from datetime import datetime

from app.schemas.gallery import GalleryImageOut, PublicGalleryImageOut
from app.schemas.badges import ALLOWED_BADGE_KEYS, MAX_FEATURED_BADGES
from app.core.social_links import normalize_social_url
from app.core.validators import validate_postal_code


# ── Stałe ──────────────────────────────────────────────────────────────────

ALLOWED_PLATFORMS = {"google", "instagram", "facebook", "x", "tiktok", "other"}
MAX_EXCEPTION_DAYS_AHEAD = 21  # 3 tygodnie — egzekwowane też po stronie API


# ── Godziny tygodniowe ───────────────────────────────────────────────────────

class WeeklyHoursIn(BaseModel):
    day_of_week: int = Field(..., ge=0, le=6)
    open_time:   Optional[str] = Field(None, pattern=r"^\d{2}:\d{2}$")
    close_time:  Optional[str] = Field(None, pattern=r"^\d{2}:\d{2}$")


class WeeklyHoursOut(WeeklyHoursIn):
    id: str
    model_config = {"from_attributes": True}


# ── Wyjątki godzinowe (konkretne daty) ───────────────────────────────────────

class HourExceptionIn(BaseModel):
    date:       str  = Field(..., pattern=r"^\d{4}-\d{2}-\d{2}$")
    is_closed:  bool = False
    open_time:  Optional[str] = Field(None, pattern=r"^\d{2}:\d{2}$")
    close_time: Optional[str] = Field(None, pattern=r"^\d{2}:\d{2}$")

    @field_validator("close_time")
    @classmethod
    def validate_hours_pair(cls, v, info):
        # Jeśli nie zamknięte, oba pola godzin muszą być razem podane lub razem puste
        is_closed = info.data.get("is_closed", False)
        open_time = info.data.get("open_time")
        if not is_closed:
            if (open_time is None) != (v is None):
                raise ValueError("open_time i close_time muszą być podane razem (chyba że is_closed=true).")
        return v


class HourExceptionOut(BaseModel):
    id:         str
    date:       str
    is_closed:  bool
    open_time:  Optional[str]
    close_time: Optional[str]
    model_config = {"from_attributes": True}


# ── Social media ──────────────────────────────────────────────────────────

class SocialLinkBase(BaseModel):
    platform: str = Field(..., max_length=30)
    url:      str = Field(..., min_length=3, max_length=500)
    label:    Optional[str] = Field(None, max_length=100)
    visible:  bool = True
    position: int  = Field(0, ge=0)

    @field_validator("platform")
    @classmethod
    def validate_platform(cls, v: str) -> str:
        if v not in ALLOWED_PLATFORMS:
            raise ValueError(f"Nieprawidłowa platforma. Dozwolone: {', '.join(sorted(ALLOWED_PLATFORMS))}")
        return v


class SocialLinkIn(SocialLinkBase):
    @model_validator(mode="after")
    def _normalize_url(self):
        self.url = normalize_social_url(self.platform, self.url)
        return self


class SocialLinkOut(SocialLinkBase):
    id: str
    model_config = {"from_attributes": True}


# ── Pracownicy ───────────────────────────────────────────────────────────────

class EmployeeIn(BaseModel):
    id:        Optional[str] = None
    full_name: str = Field(..., min_length=2, max_length=150)
    role:      str = Field(..., min_length=2, max_length=100)
    bio:       Optional[str] = Field(None, max_length=1000)
    visible:   bool = True
    position:  int  = Field(0, ge=0)
    email:     Optional[str] = Field(None, max_length=255)


class EmployeeOut(EmployeeIn):
    id: str
    invited_at: Optional[datetime] = None
    access_enabled: bool = False
    model_config = {"from_attributes": True}


# ── Plakietki ────────────────────────────────────────────────────────────────
# Katalog etykiet/ikon/opisów żyje na froncie (badges.ts w obu aplikacjach) —
# backend zna wyłącznie zbiór dozwolonych kluczy, do walidacji.

class BadgeIn(BaseModel):
    key:      str  = Field(..., max_length=50)
    featured: bool = False
    position: int  = Field(0, ge=0)

    @field_validator("key")
    @classmethod
    def validate_key(cls, v: str) -> str:
        if v not in ALLOWED_BADGE_KEYS:
            raise ValueError(f"Nieprawidłowa plakietka: {v}")
        return v


class BadgeOut(BadgeIn):
    id: str
    model_config = {"from_attributes": True}


class PublicBadgeOut(BaseModel):
    key:      str
    featured: bool
    model_config = {"from_attributes": True}


# ── Pełny profil — zapis (PUT) ────────────────────────────────────────────
# Logo i zdjęcia galerii wgrywane są osobnymi endpointami (multipart),
# więc tu nie występują — poza flagą widoczności galerii.

class CafeProfileIn(BaseModel):
    # Dane z rejestracji — edytowalne tu
    owner_name:  str = Field(..., min_length=2, max_length=100)
    phone:       str = Field(..., min_length=7, max_length=30)
    cafe_name:   str = Field(..., min_length=2, max_length=150)
    city:            str = Field(..., min_length=2, max_length=100)
    street:          str = Field(..., min_length=2, max_length=150)
    building_number: str = Field(..., min_length=1, max_length=20)
    postal_code:     Optional[str] = Field(None, max_length=20)

    # Kontakt kawiarni — opcjonalny, widoczność zarządzana
    contact_email:         Optional[str] = Field(None, max_length=255)
    contact_email_visible: bool = False
    contact_phone:         Optional[str] = Field(None, max_length=30)
    contact_phone_visible: bool = False

    # Opis
    description:         Optional[str] = Field(None, max_length=2000)
    description_visible: bool = False

    # Godziny — obowiązkowe (min. jeden dzień otwarty), zawsze publiczne
    weekly_hours: List[WeeklyHoursIn] = Field(..., min_length=7, max_length=7)

    # Social media i pracownicy — opcjonalne listy
    social_links: List[SocialLinkIn] = Field([], max_length=20)
    employees:    List[EmployeeIn]   = Field([], max_length=100)

    # Plakietki — opcjonalne, maks. MAX_FEATURED_BADGES wyróżnionych
    badges: List[BadgeIn] = Field([], max_length=30)

    # ── Lokalizacja ──────────────────────────────────────────────────────
    latitude: Optional[float] = Field(None, ge=-90, le=90)
    longitude: Optional[float] = Field(None, ge=-180, le=180)
    location_visible: bool = False
    location_show_map: bool = True
    location_show_gmaps_link: bool = True

    # ── Galeria zdjęć ────────────────────────────────────────────────────
    # Same zdjęcia zarządzane są osobnymi endpointami
    # (POST/DELETE /profile/gallery) — tu tylko przełącznik widoczności.
    # Backend odrzuci True, jeśli galeria jest pusta (patrz routers/cafe_profile.py).
    gallery_visible: bool = False

    @field_validator("longitude")
    @classmethod
    def validate_lat_lng_pair(cls, v, info):
        lat = info.data.get("latitude")
        if (lat is None) != (v is None):
            raise ValueError("latitude i longitude muszą być podane razem.")
        return v

    @field_validator("postal_code")
    @classmethod
    def _postal(cls, v):
        return validate_postal_code(v)

    @field_validator("location_visible")
    @classmethod
    def validate_location_requires_coords(cls, v, info):
        if v and (info.data.get("latitude") is None or info.data.get("longitude") is None):
            raise ValueError(
                "Aby włączyć widoczność lokalizacji, najpierw zaznacz pinezkę na mapie."
            )
        return v

    @field_validator("weekly_hours")
    @classmethod
    def validate_all_days_present(cls, v: List[WeeklyHoursIn]) -> List[WeeklyHoursIn]:
        days = {h.day_of_week for h in v}
        if days != set(range(7)):
            raise ValueError("Plan tygodniowy musi zawierać dokładnie 7 dni (0-6), po jednym wpisie na dzień.")
        if any((h.open_time is None) != (h.close_time is None) for h in v):
            raise ValueError("Podaj godzinę otwarcia i zamknięcia dla każdego otwartego dnia.")
        if not any(h.open_time and h.close_time for h in v):
            raise ValueError("Kawiarnia musi być czynna co najmniej jeden dzień w tygodniu.")
        return v

    @field_validator("badges")
    @classmethod
    def validate_badges(cls, v: List[BadgeIn]) -> List[BadgeIn]:
        keys = [b.key for b in v]
        if len(keys) != len(set(keys)):
            raise ValueError("Każdą plakietkę można wybrać tylko raz.")
        featured_count = sum(1 for b in v if b.featured)
        if featured_count > MAX_FEATURED_BADGES:
            raise ValueError(f"Można wyróżnić maksymalnie {MAX_FEATURED_BADGES} plakietki.")
        return v


# ── Pełny profil — odczyt (GET, dla właściciela) ────────────────────────────

class CafeProfileOut(BaseModel):
    id:      str
    cafe_id: str

    # Z rejestracji
    owner_name: str
    email:      EmailStr           # logowania — niezmienne tutaj, zawsze prywatny
    phone:      str
    cafe_name:  str
    country:         str
    city:            str
    street:          str
    building_number: str
    postal_code:     Optional[str] = None

    contact_email:         Optional[str]
    contact_email_visible: bool
    contact_phone:         Optional[str]
    contact_phone_visible: bool

    description: Optional[str]
    description_visible: bool

    latitude: Optional[float]
    longitude: Optional[float]
    location_visible: bool
    location_show_map: bool
    location_show_gmaps_link: bool

    logo_url: Optional[str]
    logo_complete: bool

    weekly_hours:    List[WeeklyHoursOut]
    hour_exceptions: List[HourExceptionOut]
    social_links:    List[SocialLinkOut]
    employees:       List[EmployeeOut]
    badges:          List[BadgeOut] = []

    gallery_visible: bool
    gallery_images:  List[GalleryImageOut] = []
    profile_complete: bool   # True jeśli logo + godziny są uzupełnione (wymogi obowiązkowe)

    updated_at: Optional[datetime]
    rename_locked_until: Optional[datetime] = None


# ── Publiczny widok "wizytówki" ──────────────────────────────────────────────
# Zwraca WYŁĄCZNIE pola oznaczone jako widoczne / zawsze publiczne.
# Używane przez przyszłą stronę-wizytówkę kawiarni.

class PublicEmployeeOut(BaseModel):
    full_name: str
    role:      str
    bio:       Optional[str]


class PublicSocialLinkOut(BaseModel):
    platform: str
    url:      str
    label:    Optional[str]


class PublicWeeklyHoursOut(BaseModel):
    day_of_week: int
    open_time:   Optional[str]
    close_time:  Optional[str]


class PublicHourExceptionOut(BaseModel):
    date:       str
    is_closed:  bool
    open_time:  Optional[str]
    close_time: Optional[str]


class PublicCafeProfileOut(BaseModel):
    cafe_id:   str
    cafe_name: str

    country:         str
    city:            str
    street:          str
    building_number: str
    postal_code:     Optional[str] = None

    contact_email: Optional[str] = None
    contact_phone: Optional[str] = None
    description:   Optional[str] = None

    logo_url: Optional[str]

    # ── Lokalizacja (tylko jeśli właściciel włączył widoczność) ────────
    latitude:  Optional[float] = None
    longitude: Optional[float] = None
    location_show_map:        bool = False
    location_show_gmaps_link: bool = False

    weekly_hours:    List[PublicWeeklyHoursOut]
    hour_exceptions: List[PublicHourExceptionOut]

    social_links: List[PublicSocialLinkOut]
    employees:    List[PublicEmployeeOut]
    badges:       List[PublicBadgeOut] = []

    # Pusta lista, jeśli galeria jest wyłączona lub bez zdjęć.
    gallery_images: List[PublicGalleryImageOut] = []
