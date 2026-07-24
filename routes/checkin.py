from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from config.database import get_db
from schemas.checkin import CheckInCreate, CheckInResponse
from services.checkin_service import create_checkin

router = APIRouter()

@router.post("/", response_model=CheckInResponse)
def submit_checkin(checkin: CheckInCreate, db: Session = Depends(get_db)):
    return create_checkin(db, checkin)
