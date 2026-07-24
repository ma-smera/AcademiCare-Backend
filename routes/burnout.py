from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from config.database import get_db
from schemas.burnout import BurnoutScoreResponse
from services.burnout_service import calculate_burnout_score
from datetime import datetime

router = APIRouter()

@router.get("/{student_id}", response_model=BurnoutScoreResponse)
def get_burnout_score(student_id: int, db: Session = Depends(get_db)):
    score = calculate_burnout_score(student_id, db)
    return BurnoutScoreResponse(student_id=student_id, score=score, timestamp=datetime.utcnow())
