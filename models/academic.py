from sqlalchemy import Column, Integer, Float, String
from .base import Base

class AcademicData(Base):
    __tablename__ = "academic_data"
    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, index=True)
    attendance_percentage = Column(Float)
    recent_marks = Column(Float)
    exam_stress_factor = Column(Float)
