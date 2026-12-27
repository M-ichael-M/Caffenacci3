from sqlalchemy import BigInteger, Column, Integer, String

from app.core.database import Base


class AuthRateLimit(Base):
    __tablename__ = "auth_rate_limits"

    key = Column(String(64), primary_key=True)
    count = Column(Integer, nullable=False)
    reset_at = Column(BigInteger, nullable=False, index=True)
