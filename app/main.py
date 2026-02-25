from fastapi import FastAPI
from app.api.routes import router
from app.database import engine
from app.models import Base

Base.metadata.create_all(bind=engine)


app = FastAPI(
    title="Financial Document Analyzer API",
    description="""
    Multi-Agent Financial Analysis System built using CrewAI.

    Upload a financial PDF and provide a query.
    The system will:
    - Extract document content
    - Perform financial analysis
    - Assess risks
    - Provide investment recommendation
    - Verify conclusions
    """,
    version="1.0.0"
)


# Register API routes
app.include_router(router)


@app.get("/")
def root():
    return {
        "message": "Financial Document Analyzer API is running.",
        "docs": "/docs"
    }