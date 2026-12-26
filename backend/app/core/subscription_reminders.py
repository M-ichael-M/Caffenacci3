"""Ostrzeżenia właścicieli o kończącym się dostępie."""
from __future__ import annotations

import logging
from datetime import timedelta

from sqlalchemy import or_, update

from app.core.access import ACCESS_ENDS
from app.core.database import SessionLocal
from app.core.email_layout import render_email
from app.core.emailer import email_lang_for_country, get_email_provider
from app.core.time import utcnow
from app.models.billing import Subscription
from app.models.cafe import Cafe

log = logging.getLogger(__name__)


def _reminder_mail(cafe: Cafe, end, days: int):
    lang = email_lang_for_country(cafe.country)
    date = end.strftime("%Y-%m-%d")
    if lang == "pl":
        subject = f"Dostęp do Caffenacci wkrótce wygaśnie — {cafe.cafe_name}"
        heading = "Twój dostęp wkrótce wygaśnie"
        paragraph = (f"Dostęp kawiarni {cafe.cafe_name} kończy się {date} (UTC). "
                     f"Do końca pozostało nie więcej niż {days} dni. "
                     "Aktywuj subskrypcję w panelu, aby zachować dostęp do strony.")
    else:
        subject = f"Your Caffenacci access expires soon — {cafe.cafe_name}"
        heading = "Your access expires soon"
        paragraph = (f"Access for {cafe.cafe_name} ends on {date} (UTC). "
                     f"At most {days} days remain. Activate a subscription in your dashboard "
                     "to keep access to your page.")
    text, html = render_email(heading=heading, paragraphs=[paragraph], lang=lang,
                              tone="reminder", title=subject)
    return subject, text, html


def run_subscription_reminder_job() -> int:
    db = SessionLocal()
    sent = 0
    try:
        now = utcnow()
        rows = (db.query(Subscription, Cafe)
                .join(Cafe, Cafe.id == Subscription.cafe_id)
                .filter(ACCESS_ENDS, Subscription.period_end > now,
                        Subscription.period_end <= now + timedelta(days=7))
                .all())
        # Zachowujemy dane przed commitami, które wygaszają obiekty ORM.
        jobs = []
        for sub, cafe in rows:
            days = 1 if sub.period_end <= now + timedelta(days=1) else 7
            marker = getattr(sub, f"reminder_{days}d_for")
            if marker == sub.period_end:
                continue
            jobs.append((sub.id, sub.period_end, days, cafe.email, _reminder_mail(cafe, sub.period_end, days)))
        for sub_id, end, days, email, mail in jobs:
            field = getattr(Subscription, f"reminder_{days}d_for")
            claimed = db.execute(
                update(Subscription).where(
                    Subscription.id == sub_id, Subscription.period_end == end, ACCESS_ENDS,
                    or_(field.is_(None), field != end),
                ).values({field: end}).execution_options(synchronize_session=False)
            ).rowcount
            db.commit()
            if claimed != 1:
                continue
            try:
                get_email_provider().send(email, *mail)
                sent += 1
            except Exception:
                log.exception("Subscription reminder failed for subscription %s", sub_id)
                # Zwolnij znacznik po błędzie wysyłki, aby kolejny przebieg mógł ponowić próbę.
                db.execute(update(Subscription).where(Subscription.id == sub_id, field == end)
                           .values({field: None}).execution_options(synchronize_session=False))
                db.commit()
    except Exception:
        log.exception("Subscription reminder job failed")
        db.rollback()
    finally:
        db.close()
    return sent
