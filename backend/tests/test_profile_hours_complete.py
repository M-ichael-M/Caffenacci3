from types import SimpleNamespace

import pytest

from app.routers.cafe_profile import _hours_complete


def make_profile(hours):
    return SimpleNamespace(weekly_hours=[
        SimpleNamespace(day_of_week=day, open_time=opening, close_time=closing)
        for day, (opening, closing) in enumerate(hours)
    ])


@pytest.mark.parametrize(("hours", "complete"), [
    ([(None, None)] * 7, False),
    ([("09:00", None)] + [(None, None)] * 6, False),
    ([(None, "17:00")] + [(None, None)] * 6, False),
    ([("09:00", "17:00")] + [(None, None)] * 6, True),
    ([("09:00", "17:00")] * 6, False),
])
def test_hours_complete(hours, complete):
    assert _hours_complete(make_profile(hours)) is complete


from pydantic import ValidationError

from app.schemas.cafe_profile import CafeProfileIn


def profile_payload(hours):
    return {
        "owner_name": "Jan Nowak",
        "phone": "123456789",
        "cafe_name": "Kawa",
        "city": "Warszawa",
        "street": "Długa",
        "building_number": "1",
        "weekly_hours": [
            {"day_of_week": day, "open_time": opening, "close_time": closing}
            for day, (opening, closing) in enumerate(hours)
        ],
    }


def test_profile_rejects_all_closed():
    with pytest.raises(ValidationError, match="co najmniej jeden dzień"):
        CafeProfileIn.model_validate(profile_payload([(None, None)] * 7))


@pytest.mark.parametrize("partial", [("09:00", None), (None, "17:00")])
def test_profile_rejects_incomplete_day(partial):
    hours = [("09:00", "17:00"), partial] + [(None, None)] * 5
    with pytest.raises(ValidationError, match="godzinę otwarcia i zamknięcia"):
        CafeProfileIn.model_validate(profile_payload(hours))


def test_profile_accepts_one_open_day():
    hours = [("09:00", "17:00")] + [(None, None)] * 6
    assert len(CafeProfileIn.model_validate(profile_payload(hours)).weekly_hours) == 7
