from datetime import datetime

import pytest
from fastapi import HTTPException

from app.core.cafe_time import zone
from app.routers import reservation


def test_reservation_date_limit_uses_cafe_calendar(monkeypatch):
    tz = zone("Asia/Tokyo")
    monkeypatch.setattr(reservation, "cafe_now", lambda _: datetime(2026, 12, 27, 23, 30, tzinfo=tz))

    reservation._validate_not_in_past("2026-12-27", "23:45", tz)
    reservation._validate_not_in_past("2027-01-26", "23:59", tz)
    with pytest.raises(HTTPException) as exc:
        reservation._validate_not_in_past("2027-01-27", "00:00", tz)
    assert exc.value.status_code == 400
    assert "30 dni" in exc.value.detail

    with pytest.raises(HTTPException):
        reservation._validate_not_in_past("2026-12-27", "23:30", tz)
    with pytest.raises(HTTPException):
        reservation._validate_not_in_past("2027-02-30", "12:00", tz)
