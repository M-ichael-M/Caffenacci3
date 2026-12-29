from sqlalchemy import BigInteger, Column, String

from app.core.database import Base


class RevokedSession(Base):
    __tablename__ = "revoked_sessions"

    session_id = Column(String(64), primary_key=True)
    expires_at = Column(BigInteger, nullable=False, index=True)
