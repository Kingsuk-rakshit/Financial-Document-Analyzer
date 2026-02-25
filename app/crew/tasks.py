from crewai import Task
from app.crew.agents import (
    financial_analyst,
    risk_assessor,
    investment_advisor,
    verifier
)


# 1. Financial Analysis Task
analyze_financial_document = Task(
    description="""
    Use the provided tool to read the financial document located at:
    {file_path}

    Then analyze the document based on the user query:
    "{query}"

    Extract:
    - Revenue figures
    - Profit/loss data
    - Expenses
    - Growth trends
    - Financial ratios (if available)
    - Cash flow insights

    Base your analysis strictly on the document content.
    Do not fabricate information.
    """,
    expected_output="""
    Structured Financial Analysis Report:

    1. Executive Summary
    2. Revenue & Profit Analysis
    3. Cost Structure Insights
    4. Financial Health Indicators
    5. Key Observations
    """,
    agent=financial_analyst
)


# 2. Risk Assessment Task
risk_assessment_task = Task(
    description="""
    Based on the financial analysis report produced earlier,
    identify key financial and operational risks.

    Focus on:
    - Debt exposure
    - Liquidity risks
    - Revenue instability
    - Market risks
    - Regulatory or compliance risks (if mentioned)

    Use only documented evidence.
    """,
    expected_output="""
    Structured Risk Assessment:

    1. Major Financial Risks
    2. Operational Risks
    3. Market/Industry Risks
    4. Overall Risk Level (Low/Medium/High) with justification
    """,
    agent=risk_assessor
)


# 3. Investment Recommendation Task
investment_recommendation_task = Task(
    description="""
    Based on the financial analysis and risk assessment,
    provide an investment recommendation.

    Consider:
    - Risk-adjusted return potential
    - Financial stability
    - Growth outlook
    - Long-term sustainability

    Do not exaggerate projections.
    Provide evidence-backed reasoning.
    """,
    expected_output="""
    Structured Investment Recommendation:

    1. Investment Thesis
    2. Strengths
    3. Weaknesses
    4. Final Recommendation (Buy / Hold / Avoid)
    5. Justification
    """,
    agent=investment_advisor
)


# 4. Verification Task
verification_task = Task(
    description="""
    Review all previous outputs (financial analysis, risk assessment,
    and investment recommendation).

    Ensure:
    - No unsupported claims are made.
    - All conclusions are consistent.
    - Recommendations are grounded in documented data.
    - No hallucinated financial metrics exist.

    Flag any inconsistencies if found.
    """,
    expected_output="""
    Verification Report:

    1. Consistency Check
    2. Unsupported Claims (if any)
    3. Final Validation Status (Valid / Needs Revision)
    """,
    agent=verifier
)