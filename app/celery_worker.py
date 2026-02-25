from celery import Celery
from datetime import datetime
from app.database import SessionLocal
from app.models import AnalysisJob
from app.crew.crew_builder import run_financial_analysis

celery_app = Celery(
    "financial_worker",
    broker="redis://localhost:6379/0",
    backend="redis://localhost:6379/0"
)


@celery_app.task
def process_analysis(job_id: str, file_path: str, query: str):
    db = SessionLocal()

    try:
        job = db.query(AnalysisJob).filter(AnalysisJob.id == job_id).first()

        # Mark as running
        job.status = "running"
        job.started_at = datetime.utcnow()
        db.commit()

        result = run_financial_analysis(file_path, query)

        # Mark as completed
        job.status = "completed"
        job.result = str(result)
        job.completed_at = datetime.utcnow()
        db.commit()

    except Exception as e:
        job.status = "failed"
        job.result = str(e)
        job.completed_at = datetime.utcnow()
        db.commit()

    finally:
        db.close()