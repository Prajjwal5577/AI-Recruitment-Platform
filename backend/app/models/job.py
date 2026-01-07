from sqlalchemy import Column, Integer, String, Text, ForeignKey
from app.db.database import Base

class Job(Base):
    __tablename__ = "jobs"

    id = Column(Integer, primary_key=True)
    title = Column(String, nullable=False)
    description = Column(Text, nullable=False)
    company = Column(String, nullable=False)
    created_by = Column(Integer, ForeignKey("users.id"), nullable=False)
