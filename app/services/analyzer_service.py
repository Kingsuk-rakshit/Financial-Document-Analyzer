import os
import uuid
from fastapi import UploadFile
from app.database import SessionLocal
from app.models import AnalysisJob
from app.celery_worker import process_analysis

# Directory for storing uploaded PDFs
UPLOAD_DIR = "data"
os.makedirs(UPLOAD_DIR, exist_ok=True)


def save_uploaded_file(file: UploadFile) -> str:
    """
    Saves uploaded PDF file and returns local file path.
    """

    if not file.filename.lower().endswith(".pdf"):
        raise ValueError("Only PDF files are supported.")

    unique_filename = f"{uuid.uuid4()}_{file.filename}"
    file_path = os.path.join(UPLOAD_DIR, unique_filename)

    with open(file_path, "wb") as buffer:
        buffer.write(file.file.read())

    return file_path


def analyze_document(file: UploadFile, query: str):
    """
    Saves job to DB and sends task to Celery queue.
    """

    # 1. Save file locally
    file_path = save_uploaded_file(file)

    # 2. Create unique job ID
    job_id = str(uuid.uuid4())

    # 3. Save job in DB
    db = SessionLocal()
    job = AnalysisJob(
        id=job_id,
        file_path=file_path,
        query=query,
        status="pending"
    )
    db.add(job)
    db.commit()
    db.close()

    # 4. Send to Celery worker
    process_analysis.delay(job_id, file_path, query)

    return {
        "status": "queued",
        "job_id": job_id
    }