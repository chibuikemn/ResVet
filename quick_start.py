#!/usr/bin/env python3
"""
ResVet - Resume Vetting System
Quick start script for testing the system
"""

import sys
from pathlib import Path

def main():
    print("=" * 70)
    print("  ResVet - Resume Vetting System for Companies")
    print("=" * 70)
    print()
    
    print("📖 QUICK START GUIDE")
    print("-" * 70)
    print()
    
    print("1️⃣  INSTALL DEPENDENCIES")
    print("   cd resvet-bot")
    print("   pip install -r requirements.txt")
    print()
    
    print("2️⃣  TRY IT OUT (with sample resume)")
    print("   python ui.py")
    print()
    print("   Wait, it will use the sample resume:")
    print("   resvet-bot/resumes/sample_john_doe.txt")
    print()
    
    print("3️⃣  CONFIGURE JOB REQUIREMENTS")
    print("   Edit: resvet-bot/config/job_requirements.json")
    print("   Set your job title, required skills, etc.")
    print()
    
    print("4️⃣  ADD YOUR RESUME FILES")
    print("   Copy resume files to: resvet-bot/resumes/")
    print("   Supported: PDF, DOCX, TXT")
    print()
    
    print("5️⃣  OPTIONAL: SETUP GOOGLE SHEETS")
    print("   See SETUP.md for detailed Google Sheets integration")
    print("   Without it, results are shown in the GUI and console")
    print()
    
    print("=" * 70)
    print()
    print("📚 DOCUMENTATION")
    print("-" * 70)
    print("  • README.md      - Full project documentation")
    print("  • SETUP.md       - Detailed setup instructions")
    print("  • resvet-bot/README.md - Technical documentation")
    print()
    
    print("🎯 KEY FEATURES")
    print("-" * 70)
    print("  ✓ Multi-format resume parsing (PDF, DOCX, TXT)")
    print("  ✓ Intelligent keyword matching with skill weighting")
    print("  ✓ Years of experience detection")
    print("  ✓ Google Sheets integration (optional)")
    print("  ✓ User-friendly GUI interface")
    print("  ✓ Command-line interface available")
    print()
    
    print("🚀 RUN THE SYSTEM")
    print("-" * 70)
    print("  GUI Mode:     python ui.py")
    print("  CLI Mode:     python main.py")
    print()
    
    print("=" * 70)

if __name__ == "__main__":
    main()
