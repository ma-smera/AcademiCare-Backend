from pydantic import BaseModel
from datetime import datetime

class CheckInCreate(BaseModel):
    student_id: int
    mood_score: float
    sleep_hours: float

class CheckInResponse(CheckInCreate):
    id: int
    timestamp: datetime
    class Config:
        from_attributes = True
