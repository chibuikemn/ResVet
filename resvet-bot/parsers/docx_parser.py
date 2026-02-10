from docx import Document
from pathlib import Path


class DocxParser:
    """Parse DOCX resumes"""
    
    @staticmethod
    def extract_text(file_path):
        """Extract text from DOCX file"""
        try:
            doc = Document(file_path)
            text = ""
            for para in doc.paragraphs:
                text += para.text + "\n"
            return text
        except Exception as e:
            raise Exception(f"Error parsing DOCX {file_path}: {str(e)}")
    
    @staticmethod
    def is_docx(file_path):
        """Check if file is a DOCX"""
        return file_path.lower().endswith('.docx')
