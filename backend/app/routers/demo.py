"""Demo kawiarni dla landingu company. Dane istnieją WYŁĄCZNIE w tym pliku (nie w bazie),
więc kawiarnia nie trafia do wyszukiwarki, sitemapy ani stron miast.
ID ma postać demo--{szablon}--{paleta}; router musi być podpięty PRZED pozostałymi."""
from __future__ import annotations

from datetime import datetime

from fastapi import APIRouter, HTTPException
from fastapi.responses import Response

from app.core.translations import language_out, normalize_text
from app.routers import seo
from app.schemas.cafe_profile import PublicBadgeOut
from app.schemas.gallery import PublicGalleryImageOut
from app.schemas.reservation import CafeTableOut, DayHoursOut, ReservationInfoOut
from app.schemas.review import ReviewListOut, ReviewOut
from app.schemas.site import ALLOWED_PALETTES, ALLOWED_TEMPLATES, PublicSiteOut, SiteReviewOut
from app.schemas.translation import PublicI18nOut, PublicTranslationOut

router = APIRouter(tags=["demo"], include_in_schema=False)
NOINDEX = {"X-Robots-Tag": "noindex, nofollow"}
ADDRESS = dict(country="Polska", city="Warszawa", street="Marszałkowska",
               building_number="84/92", postal_code="00-517")
DESC = ("Naszą pasją jest kawa oraz astronomia. Zapraszamy do podziwiania piękna naszej galaktyki, "
        "a w poniedziałki i soboty na obserwacje nieba przez nasze teleskopy (udział wiąże się z zamówieniem).")
TABLE_LABEL = "Stolik znajduje się pod kopułą gwiazd"
CREATED = datetime(2026, 12, 22, 17, 37)


def _hours(sunday_closed: bool = False) -> list[dict]:
    pairs = [("08:00", "23:00"), *[("08:00", "20:00")] * 4, ("09:00", "23:00"), ("08:00", "20:00")]
    if sunday_closed:
        pairs[6] = (None, None)
    return [dict(day_of_week=i, open_time=o, close_time=c) for i, (o, c) in enumerate(pairs)]


def _item(i, name, desc, price, allergens=(), vege=False, hot=False):
    return dict(id=f"demo-item-{i}", name=name, description=desc, price=price, is_vege=vege,
                is_hot=hot, is_unavailable=False, allergens=list(allergens))


MENU = [
    dict(id="demo-s1", name="Kawy", items=[
        _item(1, "Flat White", "Mleko do wyboru: kokosowe, migdałowe, sojowe", 18, ("soy", "milk", "nuts"), True),
        _item(2, "Americano", None, 16, vege=True),
        _item(3, "Matcha", "Japońska zielona herbata ubijana na aksamitną piankę", 21, vege=True),
        _item(4, "Latte star art", "Wybrany gwiazdozbiór w formie latte art", 33, ("soy", "milk", "nuts"), True)]),
    dict(id="demo-s2", name="Ciasta", items=[
        _item(5, "Lunar Cake", "Ciasto borówkowe", 28, ("gluten", "eggs", "milk")),
        _item(6, "Dark matter", "Ciasto czekoladowe", 25, ("gluten", "eggs", "milk"))]),
    dict(id="demo-s3", name="Alkohole", items=[
        _item(7, "Andromeda", "Wódka borówkowa, sprite, rum, brokat jadalny", 45),
        _item(8, "Starship", "Tequila, pieprz cayenne, owoce", 40, hot=True)]),
]

EN = {
    DESC: "We are passionate about coffee and astronomy. Come and admire our galaxy, and join us on "
          "Mondays and Saturdays for stargazing through our telescopes (an order is required).",
    "Kawy": "Coffees", "Ciasta": "Cakes", "Alkohole": "Drinks",
    "Mleko do wyboru: kokosowe, migdałowe, sojowe": "Milk options: coconut, almond, soy",
    "Japońska zielona herbata ubijana na aksamitną piankę": "Japanese green tea whisked to a velvety foam",
    "Wybrany gwiazdozbiór w formie latte art": "A constellation of your choice as latte art",
    "Ciasto borówkowe": "Blueberry cake", "Ciasto czekoladowe": "Chocolate cake",
    "Wódka borówkowa, sprite, rum, brokat jadalny": "Blueberry vodka, Sprite, rum, edible glitter",
    "Tequila, pieprz cayenne, owoce": "Tequila, cayenne pepper, fruit",
    "Dowolna kawa (z wyjątkiem latte art)": "Any coffee (except latte art)",
    "Torba firmowa": "Branded tote bag", "Prezes": "CEO", "Piekarz": "Baker", "Kelner": "Waiter",
    TABLE_LABEL: "A table under a dome of stars",
}


def _parse(variant: str) -> tuple[str, str]:
    template, _, palette = variant.partition("--")
    if template not in ALLOWED_TEMPLATES or palette not in ALLOWED_PALETTES:
        raise HTTPException(404, detail="Not Found")
    return template, palette


@router.get("/site/preview/demo--{variant}", response_model=PublicSiteOut)
def demo_site(variant: str):
    template, palette = _parse(variant)
    return PublicSiteOut(
        cafe_id=f"demo--{variant}", slug=None, cafe_name="Andromeda Cafe",
        template=template, palette=palette, **ADDRESS,
        contact_email="kontakt@example.com", contact_phone="+48 000 000 000", description=DESC,
        logo_url="/demo-assets/logo.svg?v=1", latitude=52.2285028, longitude=21.0132524,
        location_show_map=True, location_show_gmaps_link=False,
        weekly_hours=_hours(), hour_exceptions=[], social_links=[],
        employees=[dict(full_name=n, role=r, bio=b) for n, r, b in (
            ("Bartłomiej Nowakowski", "Prezes", None), ("Artur Brze", "Barista", None),
            ("Ania Galareta", "Piekarz", None), ("Julian Tum", "Kelner", None))],
        menu_sections=MENU, orders_enabled=True, reservations_enabled=True, reservations_mode="advanced",
        reviews_average=5.0, reviews_count=1,
        reviews=[SiteReviewOut(id="demo-r1", nick="Michael", rating=5, comment="Polecam", created_at=CREATED)],
        loyalty_enabled=True, loyalty_points_per_amount=30, loyalty_points_amount_unit=1,
        loyalty_rewards=[dict(id="demo-w1", name="Dowolna kawa (z wyjątkiem latte art)", cost_points=300),
                         dict(id="demo-w2", name="Torba firmowa", cost_points=10000)],
        gallery_images=[PublicGalleryImageOut(url=f"/demo-assets/g{n}.svg?v=1", width=1600, height=1200)
                        for n in (1, 2, 3)],
        badges=[PublicBadgeOut(key=k, featured=i < 3) for i, k in enumerate(
            ("date_spot", "garden", "extra_activities", "specialty_coffee", "air_conditioning",
             "free_wifi", "board_games", "power_outlets", "bookshelf"))],
        i18n=PublicI18nOut(primary=language_out("pl"), secondary=language_out("en"),
                           translation_version=1, currency="PLN", time_zone="Europe/Warsaw"),
        og_site_name="Andromeda Cafe", city_slug="", nearby_cafes=[],
    )


@router.get("/site/preview/demo--{variant}/translations/{language}", response_model=PublicTranslationOut)
def demo_translation(variant: str, language: str):
    _parse(variant)
    if language != "en":
        raise HTTPException(404, detail="Not Found")
    return PublicTranslationOut(language=language_out("en"), version=1,
                                texts={normalize_text(k): v for k, v in EN.items()})


@router.get("/reservations/info/demo--{variant}", response_model=ReservationInfoOut)
def demo_reservations(variant: str):
    _parse(variant)
    tables = [("standard", 2, 4, None), ("standard", 4, 2, None), ("standard", 5, 1, None),
              ("communal", 10, 1, None), ("special", 2, 1, TABLE_LABEL)]
    return ReservationInfoOut(
        cafe_id=f"demo--{variant}", enabled=True, mode="advanced", slot_duration_minutes=60,
        tables=[CafeTableOut(id=f"demo-t{i}", table_type=t, seats=s, quantity=q, label=l)
                for i, (t, s, q, l) in enumerate(tables)],
        hours=[DayHoursOut(id=f"demo-h{h['day_of_week']}", **h) for h in _hours(sunday_closed=True)],
    )


@router.get("/reviews/public/demo--{variant}", response_model=ReviewListOut)
def demo_reviews(variant: str, offset: int = 0):
    _parse(variant)
    rows = [ReviewOut(id="demo-r1", nick="Michael", rating=5, comment="Polecam", created_at=CREATED)]
    return ReviewListOut(reviews=rows[max(offset, 0):], average_rating=5.0, count=1)


@router.get("/preview/demo--{variant}")
def demo_page(variant: str):
    """HTML dla iframe (bez ciasteczka właściciela, zawsze noindex)."""
    _parse(variant)
    loaded = seo._load_index()
    if loaded is None:
        return seo._no_template()
    head = seo._head(title="Demo strony kawiarni | Caffenacci", description="Przykładowa strona.",
                     robots="noindex, nofollow")
    return Response(seo._inject(loaded[0], head, ""), media_type="text/html; charset=utf-8", headers=NOINDEX)


def _svg(body: str, size: str) -> Response:
    return Response(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {size}">{body}</svg>',
                    media_type="image/svg+xml", headers={**NOINDEX, "Cache-Control": "public, max-age=86400"})


def _stars(n: int, seed: int) -> str:
    return "".join(f'<circle cx="{(i * 397 + seed) % 1600}" cy="{(i * 211 + seed * 7) % 620}" '
                   f'r="{2 + i % 4}" fill="#fff" opacity=".{4 + i % 6}"/>' for i in range(n))


@router.get("/demo-assets/{name}.svg")
def demo_asset(name: str):
    if name == "logo":
        return _svg('<rect width="512" height="512" fill="#14181C"/><ellipse cx="256" cy="256" rx="200" ry="70" '
                    'fill="none" stroke="#8FB0CF" stroke-width="10" transform="rotate(-24 256 256)"/>'
                    '<path d="M166 200h180v70a90 90 0 0 1-180 0z" fill="#F7F9FA"/>'
                    '<path d="M346 215h15a35 35 0 0 1 0 70h-22" fill="none" stroke="#F7F9FA" stroke-width="18"/>'
                    '<circle cx="380" cy="120" r="14" fill="#fff"/>', "512 512")
    scenes = {
        # teleskop, filiżanka z latte art, ciasto
        "g1": '<path d="M620 720l430-270 70 110-430 270z" fill="#C9D6E2"/><path d="M800 760l-130 380h40l110-340 110 340h40l-120-390z" fill="#8FB0CF"/>',
        "g2": '<ellipse cx="800" cy="850" rx="430" ry="90" fill="#8FB0CF"/><path d="M500 560h600v100a300 240 0 0 1-600 0z" fill="#F7F9FA"/><ellipse cx="800" cy="560" rx="300" ry="70" fill="#8A5A36"/><path d="M700 560l60-30 80 45 70-25" fill="none" stroke="#F3E7D8" stroke-width="10"/>',
        "g3": '<ellipse cx="800" cy="900" rx="480" ry="80" fill="#C9D6E2"/><path d="M460 620l600-130 80 140v250H460z" fill="#4B3A6B"/><path d="M460 620l600-130 80 140z" fill="#B9A7D9"/><circle cx="820" cy="545" r="38" fill="#2E3F7F"/>',
    }
    if name not in scenes:
        raise HTTPException(404, detail="Not Found")
    return _svg(f'<rect width="1600" height="1200" fill="#14181C"/>{_stars(70, int(name[1]) * 131)}{scenes[name]}', "1600 1200")
