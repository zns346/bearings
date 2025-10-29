from sqlalchemy import Column, Integer, String
from .base import Base

class Bearing(Base):
    __tablename__ = "bearings"

    id = Column(Integer, primary_key=True, index=True)
    bearing_type = Column(String, nullable=False)
    series = Column(String, nullable=False)
    suffixes = Column(String, default="")
    manufacturer = Column(String, default="")
    category = Column(String, default="Main")
    short_name = Column(String(40), nullable=False)
    full_name = Column(String, nullable=False)
