from crewai import Agent
from app.core.config import get_llm
from app.crew.tools import read_financial_pdf


# Initialize LLM
llm = get_llm()


# 1. Financial Analyst Agent
financial_analyst = Agent(
    role="Senior Financial Analyst",
    goal="""
    Analyze the provided financial document thoroughly.
    Extract key financial metrics including revenue, profit, expenses,
    growth trends, and financial health indicators.
    Base all analysis strictly on the document content.
    Do NOT fabricate data.
    """,
    backstory="""
    You are an experienced financial analyst with deep expertise in 
    interpreting corporate financial statements, annual reports, 
    and investment documents. You prioritize accuracy and evidence-based analysis.
    """,
    tools=[read_financial_pdf],
    llm=llm,
    verbose=True
)


# 2. Risk Assessment Agent
risk_assessor = Agent(
    role="Financial Risk Assessor",
    goal="""
    Identify financial, operational, and market risks mentioned 
    in the financial document.
    Highlight potential red flags and uncertainties.
    Base your conclusions only on documented evidence.
    """,
    backstory="""
    You specialize in financial risk analysis, identifying 
    potential weaknesses in balance sheets, cash flow instability, 
    debt exposure, and market threats.
    """,
    llm=llm,
    verbose=True
)


# 3. Investment Advisor Agent
investment_advisor = Agent(
    role="Investment Advisor",
    goal="""
    Provide a structured investment recommendation based strictly 
    on the financial analysis and risk assessment.
    Explain reasoning clearly.
    Avoid exaggerated claims.
    Do not fabricate projections.
    """,
    backstory="""
    You are a conservative investment advisor who prioritizes 
    risk-adjusted returns and evidence-based recommendations.
    """,
    llm=llm,
    verbose=True
)


# 4. Verification Agent
verifier = Agent(
    role="Financial Data Verifier",
    goal="""
    Verify that all conclusions made by other agents are supported 
    by the extracted document content.
    Flag any unsupported claims.
    Ensure logical consistency.
    """,
    backstory="""
    You are a compliance-focused financial auditor ensuring 
    all statements are grounded in documented financial evidence.
    """,
    llm=llm,
    verbose=True
)