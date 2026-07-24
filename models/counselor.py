from sqlalchemy import Column, Integer, String, Boolean, DateTime
from .base import Base
import datetime

class CounselorAlert(Base):
    __tablename__ = "counselor_alerts"
    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, index=True)
    reason = Column(String)
    is_resolved = Column(Boolean, default=False)
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)
