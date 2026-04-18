from sqlalchemy import Column, String, Float
from app.database import Base
import uuid

class Commit(Base):
    __tablename__ = "commits"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    description = Column(String)
    bpm = Column(Float)
    key = Column(String)
    mood = Column(String)