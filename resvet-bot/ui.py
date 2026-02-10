import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext, filedialog
import json
import threading
from pathlib import Path
from main import process_resumes_from_folder
from matcher.keywords import ResumeMatcher
from sheets.logger import SheetsLogger


class ResVetUI:
    def __init__(self, root):
        self.root = root
        self.root.title("ResVet - Resume Vetting System")
        self.root.geometry("900x800")
        self.root.minsize(800, 700)
        
        # Stop mechanism
        self.stop_vetting_flag = threading.Event()
        self.vetting_thread = None
        
        # Load config for defaults
        self.config = self.load_config()
        
        # Create main scrollable frame
        main_frame = ttk.Frame(root)
        main_frame.pack(fill="both", expand=True)
        
        # Create canvas with scrollbar
        canvas = tk.Canvas(main_frame, highlightthickness=0)
        scrollbar = ttk.Scrollbar(main_frame, orient="vertical", command=canvas.yview)
        scrollable_frame = ttk.Frame(canvas)
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # Pack canvas and scrollbar
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # Enable mouse wheel scrolling
        def _on_mousewheel(event):
            canvas.yview_scroll(int(-1*(event.delta/120)), "units")
        canvas.bind_all("<MouseWheel>", _on_mousewheel)
        
        # --- Job Requirements Section ---
        job_frame = ttk.LabelFrame(scrollable_frame, text="Job Requirements", padding=10)
        job_frame.pack(fill="x", padx=10, pady=5)
        
        ttk.Label(job_frame, text="Job Title:").pack(anchor="w")
        self.job_title_entry = ttk.Entry(job_frame)
        self.job_title_entry.pack(fill="x", pady=2)
        self.job_title_entry.insert(0, self.config.get('job_title', 'Software Engineer'))
        
        ttk.Label(job_frame, text="Required Skills (comma-separated):").pack(anchor="w", pady=(10, 0))
        self.required_skills_entry = scrolledtext.ScrolledText(job_frame, height=3)
        self.required_skills_entry.pack(fill="x", pady=2)
        self.required_skills_entry.insert("1.0", ", ".join(self.config.get('required_skills', [])))
        
        ttk.Label(job_frame, text="Preferred Skills (comma-separated):").pack(anchor="w", pady=(10, 0))
        self.preferred_skills_entry = scrolledtext.ScrolledText(job_frame, height=3)
        self.preferred_skills_entry.pack(fill="x", pady=2)
        self.preferred_skills_entry.insert("1.0", ", ".join(self.config.get('preferred_skills', [])))
        
        ttk.Label(job_frame, text="Must-Have Keywords (comma-separated):").pack(anchor="w", pady=(10, 0))
        self.must_have_entry = scrolledtext.ScrolledText(job_frame, height=2)
        self.must_have_entry.pack(fill="x", pady=2)
        self.must_have_entry.insert("1.0", ", ".join(self.config.get('must_have_keywords', [])))
        
        # Experience requirement
        exp_frame = ttk.Frame(job_frame)
        exp_frame.pack(fill="x", pady=(10, 0))
        ttk.Label(exp_frame, text="Min Years of Experience:").pack(side="left")
        self.exp_var = tk.IntVar(value=self.config.get('years_of_experience_min', 2))
        ttk.Spinbox(exp_frame, from_=0, to=30, textvariable=self.exp_var, width=5).pack(side="left", padx=5)
        
        # Min match score
        score_frame = ttk.LabelFrame(scrollable_frame, text="Matching Settings", padding=10)
        score_frame.pack(fill="x", padx=10, pady=5)
        
        ttk.Label(score_frame, text="Minimum Match Score:").pack(anchor="w")
        self.score_var = tk.DoubleVar(value=self.config.get('min_match_score', 0.5))
        ttk.Scale(score_frame, from_=0.0, to=1.0, variable=self.score_var, orient="horizontal").pack(fill="x")
        self.score_label = ttk.Label(score_frame, text="0.50")
        self.score_label.pack()
        self.score_var.trace_add("write", lambda *args: self.score_label.config(text=f"{self.score_var.get():.2f}"))
        
        # Resume folder selection
        folder_frame = ttk.LabelFrame(scrollable_frame, text="Resume Folder", padding=10)
        folder_frame.pack(fill="x", padx=10, pady=5)
        
        self.folder_var = tk.StringVar(value="resumes")
        ttk.Entry(folder_frame, textvariable=self.folder_var).pack(fill="x", side="left", padx=(0, 5))
        ttk.Button(folder_frame, text="Browse...", command=self.browse_folder).pack(side="left")
        
        # Max resumes limit
        limit_frame = ttk.LabelFrame(scrollable_frame, text="Process Limit", padding=10)
        limit_frame.pack(fill="x", padx=10, pady=5)
        ttk.Label(limit_frame, text="Max Resumes to Process:").pack(anchor="w")
        self.max_resumes_var = tk.IntVar(value=self.config.get('max_resumes_to_process', 50))
        ttk.Scale(limit_frame, from_=5, to=200, variable=self.max_resumes_var, orient="horizontal").pack(fill="x")
        self.limit_label = ttk.Label(limit_frame, text="50 resumes")
        self.limit_label.pack()
        self.max_resumes_var.trace_add("write", lambda *args: self.limit_label.config(text=f"{int(self.max_resumes_var.get())} resumes"))
        
        # Control buttons
        button_frame = ttk.Frame(scrollable_frame)
        button_frame.pack(pady=10)
        self.start_button = ttk.Button(button_frame, text="Start Vetting", command=self.start_vetting_thread)
        self.start_button.pack(side="left", padx=5)
        self.stop_button = ttk.Button(button_frame, text="Stop", command=self.stop_vetting, state="disabled")
        self.stop_button.pack(side="left", padx=5)
        
        # Output log
        log_frame = ttk.LabelFrame(scrollable_frame, text="Vetting Log", padding=10)
        log_frame.pack(fill="both", expand=True, padx=10, pady=5)
        self.log_text = scrolledtext.ScrolledText(log_frame, height=12, state="disabled")
        self.log_text.pack(fill="both", expand=True)
    
    def load_config(self):
        """Load config with defaults"""
        try:
            with open('config/job_requirements.json', 'r') as f:
                return json.load(f)
        except:
            return {
                'job_title': 'Software Engineer',
                'required_skills': [],
                'preferred_skills': [],
                'must_have_keywords': [],
                'years_of_experience_min': 2,
                'min_match_score': 0.5,
                'max_resumes_to_process': 50
            }
    
    def log(self, message):
        """Add message to log"""
        self.log_text.config(state="normal")
        self.log_text.insert("end", message + "\n")
        self.log_text.see("end")
        self.log_text.config(state="disabled")
        self.root.update()
    
    def browse_folder(self):
        """Browse for resume folder"""
        folder = filedialog.askdirectory(title="Select Resume Folder")
        if folder:
            self.folder_var.set(folder)
    
    def start_vetting_thread(self):
        """Start vetting in background thread"""
        self.stop_vetting_flag.clear()
        self.start_button.config(state="disabled")
        self.stop_button.config(state="normal")
        
        self.vetting_thread = threading.Thread(target=self.run_vetting, daemon=True)
        self.vetting_thread.start()
    
    def stop_vetting(self):
        """Stop the vetting process"""
        self.log("\n⏹ Stopping vetting...")
        self.stop_vetting_flag.set()
        self.stop_button.config(state="disabled")
    
    def run_vetting(self):
        """Run the vetting process"""
        try:
            # Clear log
            self.log_text.config(state="normal")
            self.log_text.delete("1.0", "end")
            self.log_text.config(state="disabled")
            
            # Build config from UI
            config = {
                "job_title": self.job_title_entry.get(),
                "required_skills": [s.strip() for s in self.required_skills_entry.get("1.0", "end").split(",")],
                "preferred_skills": [s.strip() for s in self.preferred_skills_entry.get("1.0", "end").split(",")],
                "must_have_keywords": [k.strip() for k in self.must_have_entry.get("1.0", "end").split(",")],
                "years_of_experience_min": self.exp_var.get(),
                "min_match_score": self.score_var.get(),
                "max_resumes_to_process": int(self.max_resumes_var.get())
            }
            
            self.log("=" * 60)
            self.log(f"Position: {config['job_title']}")
            self.log(f"Required Skills: {', '.join(config['required_skills'])}")
            self.log(f"Min Experience: {config['years_of_experience_min']} years")
            self.log(f"Min Match Score: {config['min_match_score']:.2f}")
            self.log("=" * 60 + "\n")
            
            # Initialize matcher
            matcher = ResumeMatcher(config)
            self.log("Matcher initialized...")
            
            # Initialize logger
            logger = None
            try:
                logger = SheetsLogger("credentials.json")
                logger.connect_sheet("Resume Vetting")
                logger.setup_headers()
                self.log("✓ Connected to Google Sheets\n")
            except Exception as e:
                self.log(f"⚠ Sheet logging unavailable: {str(e)}\n")
            
            # Process resumes
            resume_folder = self.folder_var.get()
            self.log(f"Processing resumes from: {resume_folder}\n")
            
            matched, processed = process_resumes_from_folder(
                resume_folder,
                matcher,
                logger,
                config,
                self.stop_vetting_flag,
                max_resumes=config.get('max_resumes_to_process')
            )
            
            self.log("\n" + "=" * 60)
            self.log(f"✓ Vetting Complete!")
            self.log(f"Matched: {matched}/{processed} resumes")
            self.log("=" * 60)
            
            messagebox.showinfo("Success", f"Vetting complete!\n{matched} matches found out of {processed} resumes")
        
        except Exception as e:
            self.log(f"\n✗ Error: {str(e)}")
            messagebox.showerror("Error", str(e))
        
        finally:
            self.root.after(0, lambda: self.start_button.config(state="normal"))
            self.root.after(0, lambda: self.stop_button.config(state="disabled"))


def main():
    root = tk.Tk()
    app = ResVetUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
