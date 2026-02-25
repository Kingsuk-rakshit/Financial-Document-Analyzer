from crewai import Crew, Process

from app.crew.agents import (
    financial_analyst,
    risk_assessor,
    investment_advisor,
    verifier
)

from app.crew.tasks import (
    analyze_financial_document,
    risk_assessment_task,
    investment_recommendation_task,
    verification_task
)


def build_financial_crew():
    """
    Builds and returns the configured financial analysis crew.
    """

    crew = Crew(
        agents=[
            financial_analyst,
            risk_assessor,
            investment_advisor,
            verifier
        ],
        tasks=[
            analyze_financial_document,
            risk_assessment_task,
            investment_recommendation_task,
            verification_task
        ],
        process=Process.sequential,  # Ensures ordered execution
        verbose=True
    )

    return crew


def run_financial_analysis(file_path: str, query: str):
    """
    Executes the crew workflow with dynamic inputs.
    
    Args:
        file_path (str): Path to the uploaded financial PDF.
        query (str): User query regarding the document.

    Returns:
        str: Final crew output.
    """

    crew = build_financial_crew()

    result = crew.kickoff(
        inputs={
            "file_path": file_path,
            "query": query
        }
    )

    return result