"""
Feature Extraction for ML Models
Extracts numerical and categorical features from text
"""

import re
import numpy as np
from utils.text_processor import TextProcessor, extract_contact_info, extract_salary_info
from config import FRAUD_KEYWORDS, SUSPICIOUS_PATTERNS, SKILL_CATEGORIES


class FeatureExtractor:
    """Extract features from job postings and resumes"""
    
    def __init__(self):
        self.text_processor = TextProcessor()

    def extract_skills(self, text):
        """Extract specific skills from text"""
        found_skills = set()
        text_lower = text.lower()
        
        # Iterate through all configured skills
        for category, skills in SKILL_CATEGORIES.items():
            for skill in skills:
                # Simple case-insensitive matching
                # Use regex for word boundary to avoid partial matches
                if len(skill) < 3: # Short skills like 'R', 'Go' need strict boundaries
                     pattern = r'\b' + re.escape(skill.lower()) + r'\b'
                     if re.search(pattern, text_lower):
                         found_skills.add(skill)
                else:
                    if skill.lower() in text_lower:
                        found_skills.add(skill)
                    
        return list(found_skills)
    
    def extract_job_posting_features(self, text):
        """Extract features from a job posting"""
        features = {}
        
        # Basic text features
        features['text_length'] = len(text)
        features['word_count'] = len(text.split())
        features['sentence_count'] = len(self.text_processor.get_sentences(text))
        
        # Readability metrics
        readability = self.text_processor.calculate_readability(text)
        features.update(readability)
        
        # Contact information
        contact_info = extract_contact_info(text)
        features['has_email'] = len(contact_info['emails']) > 0
        features['has_phone'] = len(contact_info['phones']) > 0
        features['has_url'] = len(contact_info['urls']) > 0
        features['email_count'] = len(contact_info['emails'])
        
        # Check for personal email domains
        personal_domains = ['gmail', 'yahoo', 'hotmail', 'outlook', 'aol']
        features['has_personal_email'] = any(
            any(domain in email.lower() for domain in personal_domains)
            for email in contact_info['emails']
        )
        
        # Salary information
        salary_info = extract_salary_info(text)
        features['has_salary'] = salary_info is not None
        
        # Fraud indicators
        features['fraud_keyword_count'] = sum(
            1 for keyword in FRAUD_KEYWORDS if keyword.lower() in text.lower()
        )
        
        # Suspicious patterns
        for pattern_name, pattern in SUSPICIOUS_PATTERNS.items():
            matches = re.findall(pattern, text, re.IGNORECASE)
            features[f'has_{pattern_name}'] = len(matches) > 0
            features[f'{pattern_name}_count'] = len(matches)
        
        # Punctuation analysis
        features['exclamation_count'] = text.count('!')
        features['question_count'] = text.count('?')
        features['caps_ratio'] = sum(1 for c in text if c.isupper()) / len(text) if text else 0
        
        # Urgency indicators
        urgency_words = ['urgent', 'immediate', 'asap', 'now', 'today', 'limited time']
        features['urgency_score'] = sum(
            1 for word in urgency_words if word.lower() in text.lower()
        )
        
        return features
    
    def extract_resume_features(self, text):
        """Extract features from a resume"""
        features = {}
        
        # Basic text features
        features['text_length'] = len(text)
        features['word_count'] = len(text.split())
        features['sentence_count'] = len(self.text_processor.get_sentences(text))
        
        # Contact information
        contact_info = extract_contact_info(text)
        features['has_email'] = len(contact_info['emails']) > 0
        features['has_phone'] = len(contact_info['phones']) > 0
        
        # Section detection (common resume sections)
        sections = [
            'education', 'experience', 'skills', 'projects',
            'certifications', 'awards', 'summary', 'objective'
        ]
        
        for section in sections:
            features[f'has_{section}_section'] = section.lower() in text.lower()
        
        # Date patterns (for experience timeline)
        date_pattern = r'\b(19|20)\d{2}\b'
        features['year_mentions'] = len(re.findall(date_pattern, text))
        
        # Bullet points (indicates structured format)
        features['bullet_points'] = text.count('•') + text.count('*') + text.count('-')
        
        return features
    
    def extract_skill_features(self, text, skill_list):
        """Extract skill-related features"""
        text_lower = text.lower()
        
        features = {
            'total_skills': 0,
            'skill_categories': {}
        }
        
        for category, skills in skill_list.items():
            category_count = sum(1 for skill in skills if skill.lower() in text_lower)
            features['skill_categories'][category] = category_count
            features['total_skills'] += category_count
        
        return features
    
    def calculate_text_similarity(self, text1, text2):
        """Calculate similarity between two texts"""
        # Preprocess both texts
        tokens1 = set(self.text_processor.preprocess(text1))
        tokens2 = set(self.text_processor.preprocess(text2))
        
        if not tokens1 or not tokens2:
            return 0.0
        
        # Jaccard similarity
        intersection = tokens1.intersection(tokens2)
        union = tokens1.union(tokens2)
        
        similarity = len(intersection) / len(union) if union else 0.0
        
        return round(similarity * 100, 2)
