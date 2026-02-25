from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class AnalyzeResponse(BaseModel):
    status: str
    job_id: str


class JobResultResponse(BaseModel):
    job_id: str
    status: str
    result: Optional[str] = None

    created_at: datetime
    started_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None