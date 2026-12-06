from urllib.parse import urlsplit, urlunsplit


_PLATFORM_HOSTS = {
    "google": {"google.com", "maps.google.com", "g.page"},
    "instagram": {"instagram.com"},
    "facebook": {"facebook.com", "fb.com"},
    "x": {"x.com", "twitter.com"},
    "tiktok": {"tiktok.com"},
}


def normalize_social_url(platform: str, value: str) -> str:
    """Normalize a social URL and reject hosts that do not match its platform."""
    url = value.strip()
    if not url:
        raise ValueError("Adres URL nie może być pusty.")
    if "://" not in url:
        url = f"https://{url}"

    parts = urlsplit(url)
    host = (parts.hostname or "").lower().rstrip(".")
    if parts.scheme.lower() not in {"http", "https"} or not host:
        raise ValueError("Podaj prawidłowy adres URL.")
    if parts.username is not None or parts.password is not None:
        raise ValueError("Adres URL nie może zawierać danych logowania.")

    allowed = _PLATFORM_HOSTS.get(platform)
    if allowed and not any(host == domain or host.endswith(f".{domain}") for domain in allowed):
        raise ValueError(f"Adres URL nie pasuje do platformy {platform}.")

    return urlunsplit(("https", parts.netloc, parts.path, parts.query, parts.fragment))


def public_same_as(links) -> list[str]:
    """Return public profile URLs suitable for Schema.org's ``sameAs``."""
    result: list[str] = []
    seen: set[str] = set()
    for link in links or []:
        # Public API objects omit visibility; ORM rows include it.
        if not isinstance(link, dict) and not getattr(link, "visible", True):
            continue
        url = link.get("url") if isinstance(link, dict) else getattr(link, "url", None)
        if not isinstance(url, str):
            continue
        url = url.strip()
        if url.startswith(("https://", "http://")) and url not in seen:
            seen.add(url)
            result.append(url)
    return result
