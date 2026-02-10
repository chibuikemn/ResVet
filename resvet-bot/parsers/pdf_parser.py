import pdfplumber
from pathlib import Path


class PDFParser:
    """Parse PDF resumes"""
    
    @staticmethod
    def extract_text(file_path):
        """Extract text from PDF file"""
        try:
            text = ""
            with pdfplumber.open(file_path) as pdf:
                for page in pdf.pages:
                    text += page.extract_text() or ""
            return text
        except Exception as e:
            raise Exception(f"Error parsing PDF {file_path}: {str(e)}")
    
    @staticmethod
    def is_pdf(file_path):
        """Check if file is a PDF"""
        return file_path.lower().endswith('.pdf')
