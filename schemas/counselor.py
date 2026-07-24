from pydantic import BaseModel
from datetime import datetime

class CounselorAlertCreate(BaseModel):
    student_id: int
    reason: str

class CounselorAlertResponse(CounselorAlertCreate):
    id: int
    is_resolved: bool
    timestamp: datetime
    class Config:
        from_attributes = True
