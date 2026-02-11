"""
Skill Matching Model
Extracts and matches skills between job postings and resumes
"""

import re
from utils.text_processor import TextProcessor
from utils.feature_extractor import FeatureExtractor
from config import SKILL_CATEGORIES


from models.roadmap_generator import RoadmapGenerator

class SkillMatcher:
    """Match skills between job postings and resumes"""
    
    def __init__(self):
        self.text_processor = TextProcessor()
        self.feature_extractor = FeatureExtractor()
        self.roadmap_generator = RoadmapGenerator()
        
    def extract_skills(self, text):
        """Extract skills from text"""
        if not text:
            return {'all_skills': [], 'total_count': 0, 'by_category': {cat: [] for cat in SKILL_CATEGORIES}}
            
        # Extract skills using feature extractor
        skills = self.feature_extractor.extract_skills(text)
        
        # Categorize skills
        categorized_skills = {cat: [] for cat in SKILL_CATEGORIES}
        all_skill_objects = []
        
        for skill in skills:
            # Find category for skill
            category = 'other'
            for cat, cat_skills in SKILL_CATEGORIES.items():
                if any(s.lower() == skill.lower() for s in cat_skills):
                    category = cat
                    break
            
            skill_obj = {'name': skill, 'category': category}
            all_skill_objects.append(skill_obj)
            if category in categorized_skills:
                categorized_skills[category].append(skill)
                
        return {
            'all_skills': all_skill_objects,
            'total_count': len(all_skill_objects),
            'by_category': categorized_skills
        }
        
    def match_skills(self, job_posting, resume):
        """
        Match skills between job posting and resume
        
        Returns:
            dict: Matching results with scores and gaps
        """
        # Extract skills from both
        job_skills = self.extract_skills(job_posting)
        resume_skills = self.extract_skills(resume)
        
        # Find matches and gaps
        matched_skills = []
        missing_skills = []
        
        job_skill_names = set(s['name'].lower() for s in job_skills['all_skills'])
        resume_skill_names = set(s['name'].lower() for s in resume_skills['all_skills'])
        
        # Find matched skills
        for skill in job_skills['all_skills']:
            if skill['name'].lower() in resume_skill_names:
                matched_skills.append(skill)
            else:
                missing_skills.append(skill)
        
        # Calculate match percentage
        if job_skills['total_count'] > 0:
            match_percentage = (len(matched_skills) / job_skills['total_count']) * 100
        else:
            match_percentage = 0
            
        # Calculate category-wise matches
        category_breakdown = {}
        for category in SKILL_CATEGORIES.keys():
            job_cat_skills = set(s['name'] for s in job_skills['all_skills'] if s['category'] == category)
            resume_cat_skills = set(s['name'] for s in resume_skills['all_skills'] if s['category'] == category)
            
            # Case-insensitive matching
            job_cat_lower = {s.lower(): s for s in job_cat_skills}
            resume_cat_lower = {s.lower() for s in resume_cat_skills}
            
            matched_skills_cat = []
            missing_skills_cat = []
            
            for s_lower, s_original in job_cat_lower.items():
                if s_lower in resume_cat_lower:
                    matched_skills_cat.append(s_original)
                else:
                    missing_skills_cat.append(s_original)
            
            if job_cat_skills:
                category_match_pct = (len(matched_skills_cat) / len(job_cat_skills)) * 100
            else:
                category_match_pct = 0
            
            category_breakdown[category] = {
                'required': list(job_cat_skills),
                'matched': matched_skills_cat,
                'missing': missing_skills_cat,
                'percentage': round(category_match_pct, 2)
            }
        
        # Determine match level
        match_level = self._get_match_level(match_percentage)
        
        # Generate recommendation
        recommendation = self._generate_recommendation(match_level, match_percentage, missing_skills)
        
        # Generate career roadmap using missing skill names
        missing_skill_names = [s['name'] for s in missing_skills]
        career_roadmap = self.roadmap_generator.generate_roadmap(missing_skill_names)
        
        return {
            'match_percentage': round(match_percentage, 2),
            'match_level': match_level,
            'matched_skills': [s['name'] for s in matched_skills],
            'missing_skills': [s['name'] for s in missing_skills],
            'job_skills_count': job_skills['total_count'],
            'resume_skills_count': resume_skills['total_count'],
            'category_breakdown': category_breakdown,
            'recommendation': recommendation,
            'career_roadmap': career_roadmap # New field
        }
    
    def analyze_job_requirements(self, job_posting):
        """Analyze skill requirements in a job posting"""
        skills = self.extract_skills(job_posting)
        
        # Categorize by importance (required vs preferred)
        # Look for keywords indicating requirement level
        required_indicators = ['required', 'must have', 'essential', 'mandatory']
        preferred_indicators = ['preferred', 'nice to have', 'bonus', 'plus']
        
        text_lower = job_posting.lower()
        
        analysis = {
            'total_skills': skills['total_count'],
            'skills_by_category': skills['by_category'],
            'all_skills': skills['all_skills'],
            'has_clear_requirements': any(ind in text_lower for ind in required_indicators),
            'has_preferred_skills': any(ind in text_lower for ind in preferred_indicators)
        }
        
        return analysis
    
    def _get_match_level(self, percentage):
        """Determine match level from percentage"""
        if percentage >= 80:
            return 'excellent'
        elif percentage >= 60:
            return 'good'
        elif percentage >= 40:
            return 'fair'
        elif percentage >= 20:
            return 'poor'
        else:
            return 'very_poor'
    
    def _generate_recommendation(self, match_level, percentage, missing_skills):
        """Generate recommendation based on match"""
        recommendations = {
            'excellent': f'🎯 Excellent match ({percentage:.0f}%)! Your skills align very well with this position. You should definitely apply.',
            'good': f'✅ Good match ({percentage:.0f}%). You meet most requirements. Consider highlighting relevant experience.',
            'fair': f'⚠️ Fair match ({percentage:.0f}%). You may want to acquire some missing skills or emphasize transferable skills.',
            'poor': f'⚠️ Limited match ({percentage:.0f}%). Consider developing more required skills before applying.',
            'very_poor': f'❌ Poor match ({percentage:.0f}%). This position requires skills you may not currently have.'
        }
        
        base_rec = recommendations.get(match_level, '')
        
        if missing_skills and len(missing_skills) <= 5:
            top_missing = ', '.join([s['name'] for s in missing_skills[:5]])
            base_rec += f"\n\n**Key skills to develop:** {top_missing}"
        
        return base_rec
