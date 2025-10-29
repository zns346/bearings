from sqlalchemy.orm import Session
from .models import Bearing

def create_bearing(db: Session, bearing_data: dict) -> Bearing:
    b = Bearing(**bearing_data)
    db.add(b)
    db.commit()
    db.refresh(b)
    return b

def get_bearing_by_code(db: Session, code: str):
    return db.query(Bearing).filter(Bearing.code == code).all()
