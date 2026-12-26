from app.core.seo_i18 import ui


def test_polish_cafe_templates_use_city_without_preposition():
    templates = ui("pl")
    values = dict(name="Miła", city="Warszawa", street="Długa", no="1", n=2)
    assert templates["title_cafe"].format(**values).startswith("Miła – kawiarnia, Warszawa")
    assert templates["title_cafe_short"].format(**values).startswith("Miła – kawiarnia, Warszawa")
    assert templates["desc_default"].format(**values).startswith("Miła – kawiarnia, Warszawa")
    assert templates["gallery_alt"].format(**values) == "Miła – kawiarnia, Warszawa, zdjęcie 2"
    assert templates["cafe_alt"].format(**values) == "Miła – kawiarnia, Warszawa"
