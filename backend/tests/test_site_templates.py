from types import SimpleNamespace

import pytest
from pydantic import ValidationError

from app.core.email_branding import THEMES, branding_for_cafe
from app.schemas.site import ALLOWED_TEMPLATES, CafeSiteSettingsIn


def test_bookworm_is_accepted_and_has_email_branding():
    settings = CafeSiteSettingsIn(template="bookworm", palette="forest-sage")
    assert settings.template == "bookworm"
    assert ALLOWED_TEMPLATES <= THEMES.keys()

    class Query:
        def filter(self, *_args):
            return self

        def first(self):
            return (settings.template, settings.palette, None)

    db = SimpleNamespace(query=lambda *_args: Query())
    branding = branding_for_cafe(db, "cafe-1")
    assert "Georgia" in branding.heading
    assert branding.gold == "#5B8C5A"


def test_unknown_template_is_rejected():
    with pytest.raises(ValidationError):
        CafeSiteSettingsIn(template="unknown")


def test_atelier_is_accepted_and_has_email_branding():
    settings = CafeSiteSettingsIn(template="atelier", palette="forest-sage")
    assert settings.template == "atelier"
    assert "Cormorant Garamond" in THEMES[settings.template][0]
    assert ALLOWED_TEMPLATES <= THEMES.keys()

    class Query:
        def filter(self, *_args):
            return self

        def first(self):
            return (settings.template, settings.palette, None)

    db = SimpleNamespace(query=lambda *_args: Query())
    branding = branding_for_cafe(db, "cafe-1")
    assert "Georgia" in branding.heading
    assert branding.gold == "#5B8C5A"
