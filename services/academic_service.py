from sqlalchemy.orm import Session
from models.academic import AcademicData
from schemas.academic import AcademicDataCreate

def sync_academic_data(db: Session, data: AcademicDataCreate):
    db_data = AcademicData(**data.model_dump())
    db.add(db_data)
    db.commit()
    db.refresh(db_data)
    return db_data
