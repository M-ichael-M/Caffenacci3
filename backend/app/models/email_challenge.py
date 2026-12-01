import uuid

from sqlalchemy import Column, DateTime, Index, Integer, String, Text, UniqueConstraint

from app.core.database import Base
from app.core.time import utcnow
from app.core.types import ID


class EmailChallenge(Base):
    """Jednorazowy kod wysłany emailem. Jeden aktywny wiersz na (cel, email).

    purpose: register_cafe | register_client | reset_cafe | reset_client
    payload: dla rejestracji — dane formularza z już zahashowanym hasłem (JSON).
    Konto powstaje dopiero po poprawnym kodzie."""
    __tablename__ = "email_challenges"
    __table_args__ = (
        UniqueConstraint("purpose", "email", name="uq_email_challenge_purpose_email"),
        Index("ix_email_challenges_expires_at", "expires_at"),
    )

    id = Column(ID, primary_key=True, default=lambda: str(uuid.uuid4()))
    purpose = Column(String(30), nullable=False)
    email = Column(String(255), nullable=False)
    code_hash = Column(String(64), nullable=False)
    payload = Column(Text, nullable=True)
    attempts = Column(Integer, nullable=False, default=0)
    created_at = Column(DateTime, nullable=False, default=utcnow)
    last_sent_at = Column(DateTime, nullable=False, default=utcnow)
    expires_at = Column(DateTime, nullable=False)