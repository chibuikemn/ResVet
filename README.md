# ResVet - Resume Vetting System for Companies

Welcome to **ResVet**! This is an automated resume vetting platform designed for companies to efficiently screen job applicants. It's the complement to **job_scouter** - while job_scouter helps job seekers find jobs, ResVet helps companies find the right candidates.

## 🎯 What is ResVet?

ResVet is an intelligent resume screening system that:
- **Extracts** information from resume files (PDF, DOCX, TXT)
- **Analyzes** resumes for required and preferred skills
- **Scores** each resume based on job requirements
- **Filters** candidates based on minimum match threshold
- **Logs** results to Google Sheets for further review

## ✨ Key Features

- 📄 **Multi-Format Support**: PDF, Word (.docx), and plain text resumes
- 🎯 **Smart Matching**: Weight required skills (70%) vs preferred skills (30%)
- 📊 **Detailed Scoring**: Returns match scores, skills found, experience level
- 💾 **Google Sheets Integration**: Automatically logs results to Google Sheets
- 🖥️ **Easy-to-Use GUI**: Tkinter interface for configuration and monitoring
- ⚡ **Multi-Threaded**: Process multiple resumes efficiently
- 🛑 **Stop/Pause**: Can pause vetting anytime
- 🔍 **Experience Detection**: Automatically extracts years of experience

## 🚀 Quick Start

### Installation

```bash
cd resvet-bot
pip install -r requirements.txt
```

### Run with GUI (Easiest)

```bash
python ui.py
```

### Or Run from Command Line

```bash
python main.py
```

## 📁 Project Structure

```
ResVet/
├── resvet-bot/              # Main application folder
│   ├── main.py              # CLI entry point
│   ├── ui.py                # GUI interface
│   │
│   ├── config/
│   │   └── job_requirements.json      # Job criteria config
│   │
│   ├── parsers/             # Resume text extraction
│   │   ├── resume_parser.py   # Universal parser
│   │   ├── pdf_parser.py      # PDF handler
│   │   └── docx_parser.py     # Word document handler
│   │
│   ├── matcher/             # Resume scoring
│   │   └── keywords.py      # Keyword matching & scoring
│   │
│   ├── sheets/              # Google Sheets integration
│   │   └── logger.py        # Write results to sheets
│   │
│   ├── resumes/             # Put your resumes here
│   │   └── sample_john_doe.txt  # Example resume
│   │
│   ├── requirements.txt
│   ├── README.md
│   └── .gitignore
│
├── SETUP.md                 # Detailed setup guide
└── README.md                # This file
```

## ⚙️ Configuration

Edit `resvet-bot/config/job_requirements.json`:

```json
{
  "job_title": "Software Engineer",
  "required_skills": [
    "Python",
    "JavaScript",
    "SQL",
    "REST APIs"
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

## 🎮 Using the GUI

1. **Configure Job**: Set job title, required/preferred skills
2. **Set Experience**: Minimum years of experience required
3. **Adjust Threshold**: Set minimum match score (0.0-1.0)
4. **Select Folder**: Choose folder containing resumes
5. **Start Vetting**: Click "Start Vetting" button
6. **Monitor Progress**: Watch real-time log of matches
7. **Review Results**: Check Google Sheets (if configured)

## 📊 Scoring System

**Match Score = (Required Skills Match × 0.7) + (Preferred Skills Match × 0.3)**

Example:
- All 4 required skills found: `4/4 × 0.7 = 0.70`
- 2 of 3 preferred skills found: `2/3 × 0.3 = 0.20`
- **Total Match Score: 0.90**

Hard cutoffs:
- Must have ALL "must_have_keywords"
- Must meet minimum years of experience

## 🗂️ Resume Files

Place resume files in `resvet-bot/resumes/` folder:

**Supported formats:**
- ✅ PDF (`*.pdf`)
- ✅ Word documents (`*.docx`)
- ✅ Plain text (`*.txt`)

**Example:**
```
resumes/
├── john_doe_senior_engineer.pdf
├── jane_smith.docx
├── mike_johnson.txt
└── sample_john_doe.txt
```

## 🔗 Google Sheets Integration (Optional)

### Setup
1. Create Google Cloud project
2. Enable Sheets API and Drive API
3. Create service account and download `credentials.json`
4. Place `credentials.json` in `resvet-bot/` folder
5. Create Google Sheet named "Resume Vetting"
6. Share with service account email

See [SETUP.md](SETUP.md) for detailed instructions.

### What Gets Logged
- Timestamp
- Candidate name
- Resume filename
- Match score
- Skills found
- Years of experience
- Status

## 🔄 Comparison with job_scouter

| Feature | job_scouter | ResVet |
|---------|-------------|--------|
| **Purpose** | Job seekers find jobs | Companies vet candidates |
| **Input** | Job requirements | Resume files |
| **Matching** | Jobs to skills | Resumes to job requirements |
| **Output** | Matching jobs | Matching candidates |
| **Scraping** | LinkedIn, Greenhouse, Lever | Local resume files |
| **Integration** | Google Sheets | Google Sheets |
| **UI** | Tkinter | Tkinter |
| **Language** | Python | Python |

## 🛠️ Technical Stack

- **Language**: Python 3.8+
- **UI**: Tkinter (built-in)
- **Resume Parsing**: pdfplumber, python-docx
- **Logging**: gspread + Google Sheets API
- **Async**: Threading
- **Data**: JSON config

## 📦 Dependencies

```
gspread==6.0.0
google-auth-oauthlib==1.2.1
google-auth-httplib2==0.2.0
google-auth==2.35.0
pdfplumber==0.11.0
python-docx==0.8.11
```

Install with: `pip install -r resvet-bot/requirements.txt`

## 🚧 Roadmap

- [ ] Resume embeddings with NLP (semantic matching)
- [ ] Resume parser with CV section detection
- [ ] REST API for integration with other apps
- [ ] Email notifications for HR teams
- [ ] Batch report generation (PDF/Excel)
- [ ] Duplicate resume detection
- [ ] OCR support for scanned PDFs
- [ ] Export to CSV/Excel
- [ ] Web interface

## ❓ FAQ

**Q: Can I use this without Google Sheets?**
A: Yes! The vetting works fine without Google Sheets. Just skip the credentials setup.

**Q: How accurate is the matching?**
A: It's keyword-based, so it depends on exact skill name matching. Consider using similar variations of skill names or convert resumes to standardized format first.

**Q: Can I process hundreds of resumes?**
A: Yes! The `max_resumes_to_process` setting controls how many to process. It can handle as many as your system memory allows.

**Q: What if a resume is a scanned image?**
A: Currently, OCR is not supported. Try converting scanned PDFs to text first.

**Q: How do I get the Google credentials?**
A: See [SETUP.md](SETUP.md) for step-by-step instructions.

## 📄 License

MIT License - Feel free to use and modify for your needs

## 🤝 Contributing

Found a bug or have a feature request? Open an issue!

Want to contribute? Feel free to submit a pull request!

## 📞 Support

For questions or issues:
1. Check [SETUP.md](SETUP.md) for setup issues
2. Review `resvet-bot/README.md` for detailed documentation
3. Check the troubleshooting section

---

**Happy Vetting! 🎉**

*Built as a complement to [job_scouter](https://github.com/chibuikemn/job_scouter) for the complete hiring workflow.*
