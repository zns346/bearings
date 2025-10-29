from sqlalchemy.orm import Session
from . import models

def get_bearing_by_unique(db: Session, bearing_type: str, series: str, suffixes: str):
    return db.query(models.Bearing).filter(
        models.Bearing.bearing_type == bearing_type,
        models.Bearing.series == series,
        models.Bearing.suffixes == suffixes
    ).first()

def create_bearing(db: Session, bearing_type: str, series: str, suffixes: str,
                   manufacturer: str, category: str, short_name: str, full_name: str):
    db_bearing = models.Bearing(
        bearing_type=bearing_type,
        series=series,
        suffixes=suffixes,
        manufacturer=manufacturer,
        category=category,
        short_name=short_name,
        full_name=full_name
    )
    db.add(db_bearing)
    db.commit()
    db.refresh(db_bearing)
    return db_bearing

def list_bearings(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Bearing).offset(skip).limit(limit).all()
