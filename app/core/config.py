import os
from dotenv import load_dotenv
from crewai import LLM

# Load environment variables
load_dotenv()


def get_llm():
    """
    Returns configured CrewAI LLM instance using Groq.
    """

    api_key = os.getenv("GROQ_API_KEY")
    model_name = os.getenv("MODEL_NAME", "groq/llama-3.3-70b-versatile")
    temperature = float(os.getenv("TEMPERATURE", 0.7))

    if not api_key:
        raise ValueError("GROQ_API_KEY is not set in the environment variables.")

    return LLM(
        model=model_name,
        api_key=api_key,
        temperature=temperature
    )