from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey
from .base import Base
import datetime

class DailyCheckIn(Base):
    __tablename__ = "daily_checkins"
    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, index=True)
    mood_score = Column(Float)
    sleep_hours = Column(Float)
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)
