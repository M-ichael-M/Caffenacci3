import json
import re
from types import SimpleNamespace

from app.routers import seo
from app.core.security import create_access_token


_MIN_HTML = "<!doctype html><html lang=\"pl\"><head><!--SEO_HEAD--></head><body><!--SEO_BODY--></body></html>"


def _fake_request(cookie_value: str | None = None):
    cookies = {seo.settings.PREVIEW_COOKIE_NAME: cookie_value} if cookie_value is not None else {}
    return SimpleNamespace(cookies=cookies)


def test_preview_requires_preview_cookie(monkeypatch):
    monkeypatch.setattr(seo, "_load_index", lambda: (_MIN_HTML, 1))
    preview_token = create_access_token({"sub": "cafe-1", "role": "preview"})
    for token in (
        None,
        "invalid",
        create_access_token({"sub": "cafe-1"}),
        create_access_token({"sub": "cafe-2", "role": "preview"}),
        create_access_token({"sub": "cafe-1", "role": "employee"}),
        create_access_token({"sub": "cafe-1", "role": "client"}),
    ):
        assert seo.cafe_preview("cafe-1", _fake_request(token)).status_code == 404

    response = seo.cafe_preview("cafe-1", _fake_request(preview_token))
    assert response.status_code == 200
    assert response.headers["cache-control"] == "private, no-store"
    assert "noindex, nofollow" in response.body.decode()


def _extract_jsonld(html: str) -> list[dict]:
    scripts = re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, flags=re.DOTALL)
    return [json.loads(s) for s in scripts]


def test_home_website_search_action(monkeypatch):
    monkeypatch.setattr(seo.listings, "load_cafes", lambda db: [])
    monkeypatch.setattr(seo.listings, "cities", lambda rows: [])
    monkeypatch.setattr(seo.settings, "PUBLIC_SITE_URL", "https://caffenacci.com")

    for lang, expected_prefix in [("pl", "https://caffenacci.com/"), ("en", "https://caffenacci.com/en/")]:
        html = seo._build_home(_MIN_HTML, SimpleNamespace(), lang)
        schemas = _extract_jsonld(html)
        websites = [s for s in schemas if s.get("@type") == "WebSite"]
        assert len(websites) == 1
        ws = websites[0]
        assert ws["@context"] == "https://schema.org"
        assert ws["inLanguage"] == lang
        action = ws["potentialAction"]
        assert action["@type"] == "SearchAction"
        assert action["target"]["@type"] == "EntryPoint"
        assert action["target"]["urlTemplate"] == f"{expected_prefix}?q={{search_term_string}}"
        assert action["query-input"] == "required name=search_term_string"
