# Expose the key functions from inner modules so they are easy to import
from .loader import load_pdf_content
from .chains import get_summarize_chain, get_quiz_chain

# Optional: Define what is available when runs 'from src import *'
__all__ = ["load_pdf_content", "get_summarize_chain", "get_quiz_chain"]