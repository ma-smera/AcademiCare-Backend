from sqlalchemy import Column, Integer, Float, DateTime
from .base import Base
import datetime

class BurnoutScore(Base):
    __tablename__ = "burnout_scores"
    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, index=True)
    score = Column(Float)
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)
