"""Usuwanie wyjątków po zakończeniu ich lokalnego tygodnia."""
from datetime import date, datetime, timedelta, timezone
import logging

from app.core.cafe_time import cafe_today, cafe_tz_names, zone
from app.core.database import SessionLocal
from app.models.cafe_profile import CafeProfile, ProfileHourException

log = logging.getLogger(__name__)


def week_start(day: date) -> date:
    return day - timedelta(days=day.weekday())


def run_hour_exception_cleanup() -> None:
    from app.core.page_cache import invalidate_cafe

    db = SessionLocal()
    try:
        # Lokalna data może wyprzedzać UTC o jeden dzień.
        horizon = (datetime.now(timezone.utc).date() + timedelta(days=1)).isoformat()
        rows = (db.query(ProfileHourException, CafeProfile.cafe_id)
                .join(CafeProfile, ProfileHourException.profile_id == CafeProfile.id)
                .filter(ProfileHourException.date < horizon).all())
        tzs = cafe_tz_names({cafe_id for _, cafe_id in rows}, db)
        cutoffs = {cid: week_start(cafe_today(zone(tz))).isoformat() for cid, tz in tzs.items()}
        changed = set()
        for exc, cafe_id in rows:
            if exc.date < cutoffs[cafe_id]:
                db.delete(exc)
                changed.add(cafe_id)
        if changed:
            db.commit()
            for cafe_id in changed:
                invalidate_cafe(cafe_id, touch=False)
    except Exception:
        db.rollback()
        log.exception("Hour exception cleanup failed")
    finally:
        db.close()
