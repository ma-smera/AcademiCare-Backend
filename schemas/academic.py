from pydantic import BaseModel

class AcademicDataCreate(BaseModel):
    student_id: int
    attendance_percentage: float
    recent_marks: float
    exam_stress_factor: float
