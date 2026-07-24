from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from config.database import get_db
from schemas.academic import AcademicDataCreate
from services.academic_service import sync_academic_data

router = APIRouter()

@router.post("/sync")
def sync_data(data: AcademicDataCreate, db: Session = Depends(get_db)):
    sync_academic_data(db, data)
    return {"message": "Academic data synced successfully"}
