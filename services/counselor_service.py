from sqlalchemy.orm import Session
from models.counselor import CounselorAlert
from schemas.counselor import CounselorAlertCreate

def create_alert(db: Session, alert: CounselorAlertCreate):
    db_alert = CounselorAlert(**alert.model_dump())
    db.add(db_alert)
    db.commit()
    db.refresh(db_alert)
    return db_alert
