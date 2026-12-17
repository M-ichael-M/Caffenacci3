import uuid

from sqlalchemy import Boolean, Column, DateTime, Float, Integer, String
from app.core.types import ID

from app.core.database import Base


class Cafe(Base):
    __tablename__ = "cafes"

    id = Column(ID, primary_key=True, default=lambda: str(uuid.uuid4()))

    # Właściciel
    owner_name = Column(String(100), nullable=False)
    email = Column(String(255), nullable=False, unique=True, index=True)
    password_hash = Column(String(255), nullable=False)
    phone = Column(String(30), nullable=False)

    # Kawiarnia
    cafe_name = Column(String(150), nullable=False)

    # Adres URL publicznej strony — generowany automatycznie z nazwy przy
    # rejestracji (patrz app/core/slugs.py). Unikalny w całej bazie.
    slug = Column(String(160), nullable=True, unique=True, index=True)
    slug_changed_at = Column(DateTime, nullable=True)
    slug_correction_used = Column(Boolean, nullable=False, default=False, server_default="false")

    # Adres
    country = Column(String(100), nullable=False)
    city = Column(String(100), nullable=False)
    street = Column(String(150), nullable=False)
    building_number = Column(String(20), nullable=False)
    postal_code = Column(String(20), nullable=True)
    # Stały 8-znakowy kod kawiarni używany przez pracowników do logowania
    # w aplikacji mobilnej (obok ich osobistego kodu z zaproszenia).
    staff_code = Column(String(8), nullable=True, unique=True, index=True)

    # Preferowana waluta rozliczeń z Caffenacci (PLN/EUR/USD). NULL = domyślna z kraju
    # (patrz core/billing_prices.py). Zmiana możliwa tylko do pierwszej płatności.
    billing_currency = Column(String(3), nullable=True)

    # Denormalizowane statystyki opinii (utrzymywane przez core/review_stats.py).
    # Pozwalają wyszukiwarce sortować i filtrować bez agregacji całej tabeli reviews.
    review_count = Column(Integer, nullable=False, default=0, server_default="0")
    review_sum = Column(Integer, nullable=False, default=0, server_default="0")
    avg_rating = Column(Float, nullable=True)
