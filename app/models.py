from sqlalchemy import Column, String, Text, DateTime
from datetime import datetime
from app.database import Base


class AnalysisJob(Base):
    __tablename__ = "analysis_jobs"

    id = Column(String, primary_key=True, index=True)
    file_path = Column(String, nullable=False)
    query = Column(String, nullable=False)
    status = Column(String, default="pending")
    result = Column(Text, nullable=True)

    created_at = Column(DateTime, default=datetime.utcnow)
    started_at = Column(DateTime, nullable=True)
    completed_at = Column(DateTime, nullable=True)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)