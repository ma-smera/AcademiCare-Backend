from pydantic import BaseModel
from datetime import datetime

class BurnoutScoreResponse(BaseModel):
    student_id: int
    score: float
    timestamp: datetime
    class Config:
        from_attributes = True
