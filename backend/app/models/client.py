import uuid
from app.core.time import utcnow

from sqlalchemy import Column, String, Boolean, DateTime
from app.core.types import ID

from app.core.database import Base


class Client(Base):
    """Konto użytkownika (gościa kawiarni) — osobne od konta właściciela (Cafe).

    `id` tego modelu jest wartością zapisywaną w polach `client_id`,
    które zostały wcześniej przygotowane w rezerwacjach, opiniach
    i zamówieniach (dotąd zawsze puste — od teraz mogą być wypełniane
    przez zalogowanych użytkowników)."""

    __tablename__ = "clients"

    id = Column(ID, primary_key=True, default=lambda: str(uuid.uuid4()))

    full_name = Column(String(150), nullable=False)
    nick      = Column(String(40), nullable=False, unique=True, index=True)
    email     = Column(String(255), nullable=False, unique=True, index=True)
    phone     = Column(String(30), nullable=True)

    password_hash = Column(String(255), nullable=False)

    accepted_terms   = Column(Boolean, nullable=False, default=False)
    accepted_privacy = Column(Boolean, nullable=False, default=False)

    # Unikalny 8-znakowy kod (litery + cyfry), całkowicie niezależny od `id`.
    # Generowany raz przy rejestracji — służy jako identyfikator klienta
    # w systemach lojalnościowych poszczególnych kawiarni (kod QR / wpisywany
    # ręcznie przy kasie). Nigdy nie ujawnia się poprzez niego `id` klienta.
    loyalty_code = Column(String(8), nullable=False, unique=True, index=True)

    created_at = Column(DateTime, nullable=False, default=utcnow)

    # ISO 3166-1 alpha-2, ustawiany z CF-IPCountry (rejestracja/logowanie); steruje językiem maili.
    country_code = Column(String(2), nullable=True)
