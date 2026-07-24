from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from config.database import get_db
from schemas.counselor import CounselorAlertCreate, CounselorAlertResponse
from services.counselor_service import create_alert

router = APIRouter()

@router.post("/alert", response_model=CounselorAlertResponse)
def raise_alert(alert: CounselorAlertCreate, db: Session = Depends(get_db)):
    return create_alert(db, alert)
