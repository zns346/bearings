from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..db import crud, models, sqlite_init
from typing import List

router = APIRouter(prefix="/bearings")

def get_db():
    from sqlalchemy.orm import sessionmaker
    SessionLocal = sessionmaker(bind=sqlite_init.engine)
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/", response_model=List[dict])
def list_bearings(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.list_bearings(db, skip, limit)
