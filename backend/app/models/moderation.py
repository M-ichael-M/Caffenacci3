import uuid
from sqlalchemy import Column, DateTime, String, Text
from app.core.database import Base
from app.core.time import utcnow
from app.core.types import ID

def _id(): return str(uuid.uuid4())

class Block(Base):
    __tablename__ = "blocks"
    kind = Column(String(10), primary_key=True)       # cafe | client | publish
    target_id = Column(ID, primary_key=True)
    reason = Column(Text, nullable=False)
    created_at = Column(DateTime, nullable=False, default=utcnow)

class Report(Base):
    __tablename__ = "reports"
    id = Column(ID, primary_key=True, default=_id)
    reporter_kind = Column(String(10), nullable=False)
    reporter_id = Column(ID, nullable=False, index=True)
    target_kind = Column(String(10), nullable=False)  # cafe | client | review | reply
    target_id = Column(ID, nullable=False)
    category = Column(String(30), nullable=False)
    description = Column(Text, nullable=False)
    snapshot = Column(Text, nullable=True)
    status = Column(String(10), nullable=False, default="open", index=True)
    decision = Column(Text, nullable=True)
    created_at = Column(DateTime, nullable=False, default=utcnow)
    resolved_at = Column(DateTime, nullable=True)

class AdminLog(Base):
    __tablename__ = "admin_log"
    id = Column(ID, primary_key=True, default=_id)
    action = Column(String(30), nullable=False)
    target = Column(String(80), nullable=False)
    reason = Column(Text, nullable=False)
    created_at = Column(DateTime, nullable=False, default=utcnow)
