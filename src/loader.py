import os
from PyPDF2 import PdfReader

def load_pdf_content(file_path: str) -> str:
    """
    Reads a PDF file and extracts text from all pages.
    
    Args:
        file_path (str): The path to the PDF file.
        
    Returns:
        str: The extracted text content or an error message.
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")

    try:
        with open(file_path, "rb") as file:
            reader = PdfReader(file)
            study_material = ""
            for page in reader.pages:
                text = page.extract_text()
                if text:
                    study_material += text
            return study_material
    except Exception as e:
        raise Exception(f"Error reading PDF: {e}")