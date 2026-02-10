import re

def extract_years_of_experience(text):
    """Extract years of experience from resume text"""
    # Pattern for "X years", "X+ years", "X-Y years"
    patterns = [
        r'(\d+)\s*\+?\s*years?\s+(?:of\s+)?experience',
        r'(?:experience|worked)(?:\s+for)?.*?(\d+)\s*(?:years?)',
    ]
    
    matches = []
    for pattern in patterns:
        found = re.findall(pattern, text, re.IGNORECASE)
        matches.extend(found)
    
    if matches:
        return max([int(m) for m in matches])
    return 0


def keyword_score(resume_text, required_skills, preferred_skills=None):
    """Calculate keyword match score for a resume"""
    resume_lower = resume_text.lower()
    
    required_matches = sum(1 for skill in required_skills 
                          if skill.lower() in resume_lower)
    
    preferred_matches = 0
    if preferred_skills:
        preferred_matches = sum(1 for skill in preferred_skills 
                               if skill.lower() in resume_lower)
    
    # Score: (required_matches / total_required) * 0.7 + (preferred_matches / total_preferred) * 0.3
    if len(required_skills) == 0:
        return 0
    
    required_score = required_matches / len(required_skills) * 0.7
    
    if preferred_skills and len(preferred_skills) > 0:
        preferred_score = preferred_matches / len(preferred_skills) * 0.3
    else:
        preferred_score = 0
    
    return required_score + preferred_score


class ResumeMatcher:
    def __init__(self, job_config):
        """
        Initialize matcher with job requirements
        job_config: dict with required_skills, preferred_skills, must_have_keywords, etc.
        """
        self.required_skills = job_config.get('required_skills', [])
        self.preferred_skills = job_config.get('preferred_skills', [])
        self.must_have_keywords = job_config.get('must_have_keywords', [])
        self.years_required = job_config.get('years_of_experience_min', 0)
    
    def extract_skills(self, resume_text):
        """Extract skills found in resume"""
        resume_lower = resume_text.lower()
        found_required = [skill for skill in self.required_skills 
                         if skill.lower() in resume_lower]
        found_preferred = [skill for skill in self.preferred_skills 
                          if skill.lower() in resume_lower]
        
        return found_required, found_preferred
    
    def check_must_have(self, resume_text):
        """Check if resume contains all must-have keywords"""
        resume_lower = resume_text.lower()
        return all(keyword.lower() in resume_lower for keyword in self.must_have_keywords)
    
    def check_experience(self, resume_text):
        """Check if resume meets minimum years of experience"""
        years = extract_years_of_experience(resume_text)
        return years >= self.years_required
    
    def calculate_score(self, resume_text, return_details=False):
        """
        Calculate overall resume match score (0-1)
        Returns score or (score, details_dict) if return_details=True
        """
        # Check must-have requirements first
        has_must_have = self.check_must_have(resume_text) if self.must_have_keywords else True
        has_experience = self.check_experience(resume_text)
        
        # Keyword score
        kw_score = keyword_score(resume_text, self.required_skills, self.preferred_skills)
        
        # Final score (only count if must-haves and experience are met)
        if has_must_have and has_experience:
            final_score = kw_score
        else:
            final_score = max(0, kw_score - 0.3)  # Penalize missingmust-haves
        
        if return_details:
            required, preferred = self.extract_skills(resume_text)
            years = extract_years_of_experience(resume_text)
            
            return final_score, {
                'keyword_score': kw_score,
                'has_must_have_keywords': has_must_have,
                'has_required_experience': has_experience,
                'years_found': years,
                'required_skills_found': required,
                'preferred_skills_found': preferred
            }
        
        return final_score
