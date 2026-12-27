from sqlalchemy import BigInteger, Column, String
from app.core.database import Base


class ContactRateLimit(Base):
    __tablename__ = "contact_rate_limits"

    key = Column(String(64), primary_key=True)
    oldest = Column(BigInteger, nullable=False)
    newest = Column(BigInteger, nullable=True, index=True)
