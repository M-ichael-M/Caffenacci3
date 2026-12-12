"""Jedyne źródło prawdy o marce dla JSON-LD.
Lustro: caffenacci.company/src/landing/seo.ts (BRAND_SAME_AS, ORG_ID, orgNode)."""
from __future__ import annotations

from app.core.config import settings

BRAND_NAME = "Caffenacci"
BRAND_SAME_AS: tuple[str, ...] = (
    "https://www.instagram.com/caffenacci",
    "https://www.facebook.com/caffenacci",
    "https://www.tiktok.com/@caffenacci",
)


def org_id() -> str:
    return f"{settings.PUBLIC_SITE_URL.rstrip('/')}/#org"


def organization_ld() -> dict:
    base = settings.PUBLIC_SITE_URL.rstrip("/")
    return {
        "@type": "Organization",
        "@id": org_id(),
        "name": BRAND_NAME,
        "alternateName": "Caffenacci Business",
        "url": f"{base}/",
        "logo": f"{base}/1200og.jpg",
        "sameAs": list(BRAND_SAME_AS),
    }