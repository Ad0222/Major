from sqlalchemy import Column, Integer, String, DateTime, JSON
from datetime import datetime
from .database import Base

class Task(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, index=True)
    description = Column(String)
    structured = Column(JSON, nullable=True)
    due_at = Column(DateTime)
    status = Column(String, default="pending")
    type = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)
