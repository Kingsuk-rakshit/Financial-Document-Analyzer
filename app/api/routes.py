from fastapi import APIRouter, UploadFile, File, Form, HTTPException
from app.services.analyzer_service import analyze_document
from app.schemas.request_schema import AnalyzeResponse, JobResultResponse
from app.database import SessionLocal
from app.models import AnalysisJob

router = APIRouter()


@router.post("/analyze", response_model=AnalyzeResponse)
async def analyze_financial_document(
    file: UploadFile = File(...),
    query: str = Form(...)
):
    """
    Analyze a financial PDF document using CrewAI multi-agent system.

    - Upload a PDF file
    - Provide a query related to the document
    - Returns a job_id for tracking status
    """

    if not file:
        raise HTTPException(status_code=400, detail="PDF file is required.")

    if not query:
        raise HTTPException(status_code=400, detail="Query is required.")

    result = analyze_document(file, query)

    if result.get("status") == "error":
        raise HTTPException(status_code=500, detail=result.get("message"))

    return result


@router.get("/result/{job_id}", response_model=JobResultResponse)
def get_result(job_id: str):
    """
    Get analysis result by job_id.
    """

    db = SessionLocal()
    job = db.query(AnalysisJob).filter(AnalysisJob.id == job_id).first()
    db.close()

    if not job:
        raise HTTPException(status_code=404, detail="Job not found")

    return {
        "job_id": job.id,
        "status": job.status,
        "result": job.result,
        "created_at": job.created_at,
        "started_at": job.started_at,
        "completed_at": job.completed_at
    }