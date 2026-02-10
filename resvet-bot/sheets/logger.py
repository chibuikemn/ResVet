import gspread
from google.oauth2.service_account import Credentials
from datetime import datetime
import time


class SheetsLogger:
    """Log resume vetting results to Google Sheets"""
    
    def __init__(self, credentials_path):
        """
        Initialize Google Sheets logger
        credentials_path: path to Google service account credentials JSON
        """
        scopes = [
            "https://www.googleapis.com/auth/spreadsheets",
            "https://www.googleapis.com/auth/drive"
        ]
        creds = Credentials.from_service_account_file(credentials_path, scopes=scopes)
        self.client = gspread.authorize(creds)
        self.sheet = None
    
    def connect_sheet(self, sheet_name):
        """Connect to a Google Sheet by name"""
        try:
            self.sheet = self.client.open(sheet_name).sheet1
        except Exception as e:
            raise Exception(f"Error connecting to sheet '{sheet_name}': {str(e)}")
    
    def log_candidate(self, candidate_name, file_name, score, 
                     required_skills_found, preferred_skills_found,
                     years_of_exp, status="Review"):
        """
        Log a candidate resume vetting result
        
        candidate_name: Name of the candidate (extracted from resume or filename)
        file_name: Original resume filename
        score: Match score (0-1)
        required_skills_found: List of required skills found
        preferred_skills_found: List of preferred skills found
        years_of_exp: Years of experience found in resume
        status: Status (Review, Passed, Rejected, etc.)
        """
        if self.sheet is None:
            raise Exception("Not connected to sheet. Call connect_sheet() first.")
        
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        required_skills_str = ", ".join(required_skills_found) if required_skills_found else "None"
        preferred_skills_str = ", ".join(preferred_skills_found) if preferred_skills_found else "None"
        
        try:
            self.sheet.append_row([
                timestamp,
                candidate_name,
                file_name,
                f"{score:.2f}",
                required_skills_str,
                preferred_skills_str,
                years_of_exp,
                status
            ])
        except Exception as e:
            raise Exception(f"Error logging to sheet: {str(e)}")
    
    def setup_headers(self):
        """Setup headers in the sheet"""
        headers = [
            "Timestamp",
            "Candidate Name",
            "Resume File",
            "Match Score",
            "Required Skills Found",
            "Preferred Skills Found",
            "Years of Experience",
            "Status"
        ]
        
        # Clear existing headers
        try:
            self.sheet.delete_rows(1, 1)
        except:
            pass
        
        # Add new headers
        self.sheet.insert_row(headers, 1)
