from sqlalchemy.orm import Session
from models.checkin import DailyCheckIn
from schemas.checkin import CheckInCreate

def create_checkin(db: Session, checkin: CheckInCreate):
    db_checkin = DailyCheckIn(**checkin.model_dump())
    db.add(db_checkin)
    db.commit()
    db.refresh(db_checkin)
    return db_checkin
