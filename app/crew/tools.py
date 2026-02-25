import os
import pdfplumber
from crewai.tools import tool


@tool("read_financial_pdf")
def read_financial_pdf(file_path: str) -> str:
    """
    Reads a financial PDF document and returns extracted text.
    
    Args:
        file_path (str): Path to the uploaded PDF file.

    Returns:
        str: Extracted text content from the PDF.
    """

    if not file_path:
        return "Error: No file path provided."

    if not os.path.exists(file_path):
        return f"Error: File not found at path {file_path}"

    try:
        extracted_text = ""

        with pdfplumber.open(file_path) as pdf:
            for page in pdf.pages:
                text = page.extract_text()
                if text:
                    extracted_text += text + "\n"

        if not extracted_text.strip():
            return "Error: No readable text found in PDF."

        return extracted_text.strip()

    except Exception as e:
        return f"Error while reading PDF: {str(e)}"