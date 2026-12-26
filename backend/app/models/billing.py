import uuid
from app.core.time import utcnow

from sqlalchemy import Column, String, Boolean, DateTime, ForeignKey, Integer
from app.core.types import ID

from app.core.database import Base


class Subscription(Base):
    """Symulowana subskrypcja kawiarni — bez prawdziwych płatności (Stripe
    zostanie podpięty później). Jeden wiersz na kawiarnię.

    `kind`:
      - "subscription" — płatna subskrypcja (symulowana), odnawia się co 30 dni
      - "promo"        — darmowy kod promocyjny, wygasa i NIE odnawia się

    Celowo brak osobnego pola "status" — efektywny stan (aktywna / kończy
    się / wygasła) jest wyliczany w locie w routers/billing.py na podstawie
    dat, żeby uniknąć rozjazdu między zapisanym stanem a upływem czasu
    (nie ma tu cron-a ani background jobów — zgodnie z resztą projektu)."""

    __tablename__ = "subscriptions"

    id      = Column(ID, primary_key=True, default=lambda: str(uuid.uuid4()))
    cafe_id = Column(ID, ForeignKey("cafes.id", ondelete="CASCADE"),
                      nullable=False, unique=True, index=True)

    kind       = Column(String(20), nullable=False)   # subscription | promo
    promo_code = Column(String(50), nullable=True)

    # Snapshot z chwili płatności. price_minor NULL = kawiarnia jeszcze nigdy nie płaciła
    # (kod promocyjny nie liczy się) — dopiero wtedy można zmienić walutę rozliczeń.
    billing_currency = Column(String(3), nullable=False, default="PLN", server_default="PLN")
    price_minor      = Column(Integer, nullable=True)   # grosze / centy; stały cennik

    period_start = Column(DateTime, nullable=False)
    period_end   = Column(DateTime, nullable=False)

    # Tylko dla kind="subscription" — właściciel anulował, ale opłacony
    # okres biegnie dalej do period_end.
    cancel_at_period_end = Column(Boolean, nullable=False, default=False)
    cancelled_at          = Column(DateTime, nullable=True)

    # period_end, dla którego ostrzeżenie już wyszło (nowy okres = nowe maile)
    reminder_7d_for = Column(DateTime, nullable=True)
    reminder_1d_for = Column(DateTime, nullable=True)

    created_at = Column(DateTime, nullable=False, default=utcnow)
    updated_at = Column(DateTime, nullable=True, onupdate=utcnow)
