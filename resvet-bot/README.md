# ResVet - Resume Vetting System

Automated resume vetting and matching system for companies to screen job applicants. Similar to job_scouter but in reverse - instead of matching jobs to candidate skills, it matches resumes to job requirements.

## Setup (one-time)

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Set up Google Sheets (Optional but recommended):
   - Create a Google Cloud project
   - Enable Google Sheets API and Drive API
   - Download service account credentials as `credentials.json`
   - Create a sheet named "Resume Vetting"
   - Share the sheet with the service account email (looks like `xxx@xxx.iam.gserviceaccount.com`)

3. Create resume folder structure:
```bash
mkdir resumes
```

4. Add resume files (PDF, DOCX, or TXT) to the `resumes` folder

5. Configure job requirements in `config/job_requirements.json`

## Quick Start

### Using the GUI (Easy)
```bash
python ui.py
```

Features:
- Configure job requirements in real-time
- Select resume folder with file browser
- Adjust match threshold
- View detailed vetting log
- Stop/pause vetting anytime

### Using Command Line
```bash
python main.py
```

## Configuration

Edit `config/job_requirements.json`:

```json
{
  "job_title": "Software Engineer",
  "required_skills": [
    "Python",
    "JavaScript",
    "SQL"
  ],
  "preferred_skills": [
    "React",
    "Docker",
    "AWS"
  ],
  "years_of_experience_min": 2,
  "must_have_keywords": [
    "backend",
    "full-stack"
  ],
  "min_match_score": 0.5,
  "max_resumes_to_process": 50
}
```

## Scoring Details

**Match Score Calculation:**
- Required Skills: 70% weight
- Preferred Skills: 30% weight
- Score Range: 0.0 - 1.0

**Hard Requirements:**
- Minimum years of experience
- Must-have keywords (all must be present)

Resumes missing hard requirements are penalized but can still pass if keyword score is high enough.

## Supported Resume Formats

- ✅ PDF (`.pdf`)
- ✅ Word (.docx`)
- ✅ Plain Text (`.txt`)

## Project Structure

```
resvet-bot/
│
├── main.py                  # Entry point (CLI mode)
├── ui.py                    # GUI interface
│
├── config/
│   └── job_requirements.json # Job criteria configuration
│
├── parsers/
│   ├── resume_parser.py     # Universal resume parser
│   ├── pdf_parser.py        # PDF extraction
│   └── docx_parser.py       # Word document extraction
│
├── matcher/
│   └── keywords.py          # Scoring algorithm
│
├── sheets/
│   └── logger.py            # Google Sheets integration
│
├── resumes/                 # Resume files (create this folder)
├── credentials.json         # Google API credentials (DO NOT COMMIT)
├── requirements.txt
└── README.md
```

## Features Implemented

✅ Resume text extraction (PDF, DOCX, TXT)  
✅ Keyword matching and scoring  
✅ Years of experience detection  
✅ Required/preferred skills weighting  
✅ Google Sheets logging  
✅ Tkinter GUI  
✅ Multi-threaded processing  
✅ Stop/pause functionality  

## Features Coming Soon

🔄 Resume embeddings with NLP  
🔄 Resume parser with CV segments detection  
🔄 REST API for integration  
🔄 Email notifications  
🔄 Batch report generation  
🔄 Duplicate resume detection  

## Troubleshooting

**Google Sheets Connection Error:**
- Ensure `credentials.json` exists in the project root
- Check that you've shared the sheet with the service account email
- Verify the sheet is named "Resume Vetting"

**PDF Parsing Issues:**
- Some PDFs may be scanned images. OCR support coming soon
- Convert image PDFs to text before uploading

**No matches found:**
- Lower the minimum match score
- Check that skills in resumes match exactly with config (case-insensitive match used)
- Review the vetting log for details

## License

MIT

## Author

Created as an adaptation of job_scouter for companies vetting applicants
