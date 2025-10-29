from sqlalchemy import Column, Integer, String, Text
from .base import Base

class Bearing(Base):
    __tablename__ = "bearings"
    id = Column(Integer, primary_key=True, index=True)
    code = Column(String(64), index=True, nullable=True)  # e.g., 6205
    bearing_type = Column(String(128), nullable=False)    # e.g., DEEP GROOVE BALL BEARING
    seals = Column(String(32), nullable=True)            # e.g., ZZ, 2RS
    clearance = Column(String(16), nullable=True)        # e.g., C3
    other_suffix = Column(String(64), nullable=True)     # P5, TN9 etc.
    sap_name = Column(String(40), nullable=False)        # SAP-limited
    full_description = Column(Text, nullable=True)
    qdrant_id = Column(String(128), nullable=True)       # qdrant vector id mapping
