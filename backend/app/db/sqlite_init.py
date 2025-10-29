from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
import os

DB_FILE = "backend/data/bearings.db"
SQLALCHEMY_DATABASE_URL = f"sqlite:///{DB_FILE}"

os.makedirs(os.path.dirname(DB_FILE), exist_ok=True)

engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
