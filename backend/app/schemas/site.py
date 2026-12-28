from __future__ import annotations
import re
from pydantic import BaseModel, Field, field_validator
from typing import Dict, List, Optional
from datetime import datetime

from app.schemas.gallery import PublicGalleryImageOut
from app.schemas.cafe_profile import PublicBadgeOut
from app.schemas.translation import PublicI18nOut


ALLOWED_TEMPLATES = {
    "atelier",
    "classic",
    "modern",
    "magic",
    "usa80s",
    "expressive",
    "premium",
    "industrial",
    "glass",
    "futuristic",
    "tiles",
    "bookworm",
}

ALLOWED_PALETTES = {
    "espresso-gold",
    "forest-sage",
    "midnight-berry",
    "ocean-breeze",
    "rose-latte",
    "sunset-amber",
    "graphite-steel",
    "lavender-dream",
    "olive-grove",
    "terracotta-clay",
    "arctic-mint",
    "plum-noir",
}

CUSTOM_PALETTE_VAR_KEYS = {
    "--espresso", "--coffee", "--gold", "--gold-hover",
    "--parchment", "--cream", "--surface",
    "--text-dark", "--text-body", "--text-muted", "--border",
}

HEX_COLOR_RE = re.compile(r"^#[0-9A-Fa-f]{6}$")


class CafeSiteSettingsIn(BaseModel):
    template: str = Field("classic")
    palette:  str = Field("espresso-gold")
    custom_palette: Optional[Dict[str, str]] = None

    @field_validator("template")
    @classmethod
    def validate_template(cls, v: str) -> str:
        if v not in ALLOWED_TEMPLATES:
            raise ValueError(f"Nieprawidłowy szablon. Dozwolone: {', '.join(sorted(ALLOWED_TEMPLATES))}")
        return v

    @field_validator("palette")
    @classmethod
    def validate_palette(cls, v: str) -> str:
        if v != "custom" and v not in ALLOWED_PALETTES:
            raise ValueError(
                f"Nieprawidłowa paleta. Dozwolone: {', '.join(sorted(ALLOWED_PALETTES))}, custom"
            )
        return v

    @field_validator("custom_palette")
    @classmethod
    def validate_custom_palette(cls, v, info):
        palette = info.data.get("palette")
        if palette != "custom":
            return None
        if not v:
            raise ValueError(
                "Aby zapisać niestandardową paletę, najpierw wygeneruj ją na podstawie logo."
            )
        missing = CUSTOM_PALETTE_VAR_KEYS - set(v.keys())
        if missing:
            raise ValueError(f"Brakuje kolorów w niestandardowej palecie: {', '.join(sorted(missing))}")
        for key, val in v.items():
            if key not in CUSTOM_PALETTE_VAR_KEYS:
                raise ValueError(f"Nieznany klucz koloru: {key}")
            if not HEX_COLOR_RE.match(val):
                raise ValueError(f"Nieprawidłowy format koloru dla {key}: {val}")
        return v


class CafeSiteSettingsOut(BaseModel):
    id:       str
    cafe_id:  str
    template: str
    palette:  str
    custom_palette: Optional[Dict[str, str]] = None
    model_config = {"from_attributes": True}


# ── Status publikacji (właściciel) ──────────────────────────────────────────

class PublishStatusOut(BaseModel):
    is_published: bool
    can_publish: bool
    missing_reasons: List[str]
    slug: Optional[str] = None
    public_path: Optional[str] = None       # np. "/luna_cafe"
    published_at: Optional[datetime] = None


# ── Publiczna strona kawiarni — pełny bundle do wyrenderowania ─────────────

class PublicWeeklyHoursOut(BaseModel):
    day_of_week: int
    open_time:   Optional[str]
    close_time:  Optional[str]
    model_config = {"from_attributes": True}


class PublicHourExceptionOut(BaseModel):
    date:       str
    is_closed:  bool
    open_time:  Optional[str]
    close_time: Optional[str]
    model_config = {"from_attributes": True}


class PublicSocialLinkOut(BaseModel):
    platform: str
    url:      str
    label:    Optional[str]
    model_config = {"from_attributes": True}


class PublicEmployeeOut(BaseModel):
    full_name: str
    role:      str
    bio:       Optional[str]
    model_config = {"from_attributes": True}


class SiteMenuVariantOut(BaseModel):
    id:    str
    name:  str
    price: float
    model_config = {"from_attributes": True}


class SiteMenuItemOut(BaseModel):
    id:             str
    name:           str
    description:    Optional[str]
    price:          float
    is_vege:        bool
    is_hot:         bool
    is_unavailable: bool
    allergens:      List[str] = []
    variants:       List[SiteMenuVariantOut] = []
    model_config = {"from_attributes": True}


class SiteMenuSectionOut(BaseModel):
    id:    str
    name:  str
    items: List[SiteMenuItemOut]
    model_config = {"from_attributes": True}


class SiteReviewOut(BaseModel):
    id:             str
    nick:           str
    rating:         int
    comment:        Optional[str]
    verified_visit: bool = False
    owner_reply:    Optional[str] = None
    owner_reply_at: Optional[datetime] = None
    created_at:     datetime
    model_config = {"from_attributes": True}

class SiteLoyaltyRewardOut(BaseModel):
    id: str
    name: str
    cost_points: int
    model_config = {"from_attributes": True}

class SiteNewsPostOut(BaseModel):
    id: str
    title: str
    content: str
    image_url: Optional[str] = None
    image_width: Optional[int] = None
    image_height: Optional[int] = None
    created_at: datetime


class NearbyCafeOut(BaseModel):
    slug: str
    cafe_name: str
    model_config = {"from_attributes": True}


class PublicSiteOut(BaseModel):
    cafe_id:   str
    slug:      Optional[str] = None
    cafe_name: str
    template:  str
    palette:   str
    custom_palette: Optional[Dict[str, str]] = None

    country:         str
    city:            str
    street:          str
    building_number: str
    postal_code:     Optional[str] = None

    contact_email: Optional[str] = None
    contact_phone: Optional[str] = None
    description:   Optional[str] = None
    logo_url:      Optional[str] = None

    latitude:  Optional[float] = None
    longitude: Optional[float] = None
    location_show_map:        bool = False
    location_show_gmaps_link: bool = False

    weekly_hours:    List[PublicWeeklyHoursOut]
    hour_exceptions: List[PublicHourExceptionOut]
    social_links:    List[PublicSocialLinkOut]
    employees:       List[PublicEmployeeOut]

    menu_sections: List[SiteMenuSectionOut]

    orders_enabled:       bool
    reservations_enabled: bool
    reservations_mode:    str

    reviews_average: float
    reviews_count:   int
    reviews:         List[SiteReviewOut]

    loyalty_enabled: bool = False
    loyalty_mode: str = "points"
    loyalty_stamps_max: int = 10
    loyalty_stamps_earn_desc: Optional[str] = None
    loyalty_stamps_reward_desc: Optional[str] = None
    loyalty_points_per_amount: int = 30
    loyalty_points_amount_unit: int = 1
    loyalty_rewards: List[SiteLoyaltyRewardOut] = []

    gallery_images: List[PublicGalleryImageOut] = []
    news_enabled: bool = False
    news_posts: List[SiteNewsPostOut] = []
    badges: List[PublicBadgeOut] = []
    i18n: Optional[PublicI18nOut] = None
    # SEO / dane dla SSR i klienta
    og_site_name: str = ""
    icon_url: Optional[str] = None
    # SEO: linkowanie wewnętrzne (breadcrumbs + "Inne kawiarnie w mieście")
    city_slug: str = ""
    nearby_cafes: List[NearbyCafeOut] = []
