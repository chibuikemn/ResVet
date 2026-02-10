from pathlib import Path
from parsers.pdf_parser import PDFParser
from .docx_parser import DocxParser


class ResumeParser:
    """Universal resume parser supporting multiple formats"""
    
    @staticmethod
    def extract_text(file_path):
        """Extract text from resume file (PDF, DOCX, TXT)"""
        file_path = Path(file_path)
        
        if not file_path.exists():
            raise FileNotFoundError(f"Resume file not found: {file_path}")
        
        file_ext = file_path.suffix.lower()
        
        if file_ext == '.pdf':
            return PDFParser.extract_text(file_path)
        elif file_ext == '.docx':
            return DocxParser.extract_text(file_path)
        elif file_ext == '.txt':
            with open(file_path, 'r', encoding='utf-8') as f:
                return f.read()
        else:
            raise ValueError(f"Unsupported file format: {file_ext}")
    
    @staticmethod
    def is_supported(file_path):
        """Check if file format is supported"""
        supported = ['.pdf', '.docx', '.txt']
        return Path(file_path).suffix.lower() in supported
