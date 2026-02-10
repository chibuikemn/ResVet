import json
import threading
from pathlib import Path
from parsers.resume_parser import ResumeParser
from matcher.keywords import ResumeMatcher
from sheets.logger import SheetsLogger


def load_config(config_path='config/job_requirements.json'):
    """Load job requirements configuration"""
    try:
        with open(config_path, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"Config file not found: {config_path}")
        return None
    except json.JSONDecodeError:
        print(f"Invalid JSON in config file: {config_path}")
        return None


def process_resume(resume_path, matcher, logger, job_config, stop_flag=None):
    """Process a single resume and log results"""
    if stop_flag and stop_flag.is_set():
        return False
    
    try:
        # Extract text from resume
        resume_text = ResumeParser.extract_text(resume_path)
        
        # Calculate match score
        score, details = matcher.calculate_score(resume_text, return_details=True)
        
        # Check if meets minimum score
        min_score = job_config.get('min_match_score', 0.5)
        if score >= min_score:
            # Extract candidate name (try filename first)
            candidate_name = Path(resume_path).stem.replace('_', ' ')
            
            # Log to sheets
            logger.log_candidate(
                candidate_name=candidate_name,
                file_name=Path(resume_path).name,
                score=score,
                required_skills_found=details['required_skills_found'],
                preferred_skills_found=details['preferred_skills_found'],
                years_of_exp=details['years_found'],
                status="Review" if score >= min_score else "Low Score"
            )
            
            return True
        return False
    
    except Exception as e:
        print(f"Error processing {resume_path}: {str(e)}")
        return False


def process_resumes_from_folder(folder_path, matcher, logger, job_config, 
                               stop_flag=None, max_resumes=None):
    """Process all resumes in a folder"""
    if stop_flag is None:
        stop_flag = threading.Event()
    
    folder_path = Path(folder_path)
    
    if not folder_path.exists():
        print(f"Folder not found: {folder_path}")
        return 0
    
    # Find all supported resume files
    resume_files = []
    for ext in ['*.pdf', '*.docx', '*.txt']:
        resume_files.extend(folder_path.glob(ext))
    
    if not resume_files:
        print(f"No resume files found in {folder_path}")
        return 0
    
    resume_files = sorted(resume_files)
    if max_resumes:
        resume_files = resume_files[:max_resumes]
    
    print(f"Found {len(resume_files)} resume(s) to process")
    
    processed_count = 0
    matched_count = 0
    
    for resume_file in resume_files:
        if stop_flag.is_set():
            print("Stopping resume processing...")
            break
        
        print(f"Processing: {resume_file.name}...", end=" ")
        
        matched = process_resume(resume_file, matcher, logger, job_config, stop_flag)
        processed_count += 1
        
        if matched:
            matched_count += 1
            print("✓ MATCHED")
        else:
            print("✗")
    
    return matched_count, processed_count


def main():
    """Main entry point"""
    print("=" * 60)
    print("ResVet - Resume Vetting System")
    print("=" * 60 + "\n")
    
    # Load configuration
    config = load_config()
    if not config:
        return
    
    print(f"Job Position: {config.get('job_title', 'Unknown')}")
    print(f"Required Skills: {', '.join(config.get('required_skills', []))}")
    print(f"Minimum Match Score: {config.get('min_match_score', 0.5)}\n")
    
    # Initialize matcher
    matcher = ResumeMatcher(config)
    
    # Initialize logger
    try:
        logger = SheetsLogger("credentials.json")
        logger.connect_sheet("Resume Vetting")
        logger.setup_headers()
        print("✓ Connected to Google Sheets\n")
    except Exception as e:
        print(f"✗ Google Sheets Error: {str(e)}")
        print("Proceeding without sheet logging...\n")
        logger = None
    
    # Process resumes
    resume_folder = "resumes"  # Default folder
    
    if Path(resume_folder).exists():
        try:
            matched, processed = process_resumes_from_folder(
                resume_folder,
                matcher,
                logger,
                config,
                max_resumes=config.get('max_resumes_to_process')
            )
            
            print(f"\n{'=' * 60}")
            print(f"Results: {matched} matches out of {processed} resumes")
            print(f"{'=' * 60}")
        except Exception as e:
            print(f"Error during processing: {str(e)}")
    else:
        print(f"Resume folder '{resume_folder}' not found.")
        print("Please create a 'resumes' folder and add resume files (PDF, DOCX, TXT)")


if __name__ == "__main__":
    main()
