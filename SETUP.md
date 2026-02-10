# Setup Guide - ResVet Resume Vetting System

## Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

## Installation Steps

### 1. Install Dependencies

```bash
cd resvet-bot
pip install -r requirements.txt
```

### 2. Set Up Google Sheets (Optional but Recommended)

If you want to log vetting results to Google Sheets:

#### Step A: Create Google Cloud Project
1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project
3. Enable these APIs:
   - Google Sheets API
   - Google Drive API

#### Step B: Create Service Account
1. Go to "Service Accounts" in Google Cloud Console
2. Click "Create Service Account"
3. Fill in the name and description
4. Click "Create and Continue"
5. Grant Editor role for Google Sheets and Drive
6. Click "Continue" then "Done"

#### Step C: Download Credentials
1. Click on the service account you created
2. Go to "Keys" tab
3. Click "Add Key" → "Create new key"
4. Select JSON format
5. Download the file and **rename it to `credentials.json`**
6. Place it in the `resvet-bot` folder

#### Step D: Share Google Sheet
1. Create a new Google Sheet named **"Resume Vetting"**
2. Copy the sheet URL
3. Go back to Google Cloud Console → Service Accounts
4. Copy the service account email (looks like `xxx@xxx.iam.gserviceaccount.com`)
5. In the Google Sheet, click "Share" and add the service account email
6. Give it Editor permissions

### 3. Prepare Resume Folder

```bash
mkdir resumes
```

Add your resume files (PDF, DOCX, or TXT) to the `resumes` folder.

### 4. Configure Job Requirements

Edit `config/job_requirements.json`:

```json
{
  "job_title": "Your Job Title",
  "required_skills": [
    "Skill1",
    "Skill2",
    "Skill3"
  ],
  "preferred_skills": [
    "PrefSkill1",
    "PrefSkill2"
  ],
  "years_of_experience_min": 2,
  "must_have_keywords": [
    "keyword1",
    "keyword2"
  ],
  "min_match_score": 0.5,
  "max_resumes_to_process": 50
}
```

## Running ResVet

### Option 1: GUI Mode (Recommended for most users)

```bash
python ui.py
```

This launches a graphical interface where you can:
- Configure job requirements interactively
- Select resume folder with file browser
- Adjust minimum match score
- See real-time vetting progress
- Stop/pause anytime

### Option 2: Command Line Mode

```bash
python main.py
```

This runs vetting based on current config file settings and logs output to console.

## Example Usage

1. Add sample resume: `resumes/sample_john_doe.txt` (already included)
2. Configure job for "Software Engineer" in `config/job_requirements.json`
3. Run: `python ui.py`
4. Click "Start Vetting"
5. Check results in terminal or Google Sheets

## Troubleshooting

### Google Sheets Connection Error
- Verify `credentials.json` exists in resvet-bot folder
- Check service account email is shared with the sheet
- Confirm sheet is named exactly "Resume Vetting"

### Resumes Not Found
- Ensure resumes are in the `resumes/` folder
- Check file extensions: `.pdf`, `.docx`, or `.txt`

### Low Match Scores
- Lower the `min_match_score` setting
- Check skill names match exactly (case-insensitive, but must be present)
- Review skills in resume vs config

## Next Steps

1. Replace sample resume with your actual resumes
2. Configure job requirements
3. Run the vetting system
4. Check Google Sheets for results (optional)

## Support

For issues or questions, check the main README.md file.
