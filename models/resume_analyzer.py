"""
Resume Analyzer Model
Analyzes resume quality, completeness, and ATS compatibility
"""

from utils.text_processor import TextProcessor, extract_contact_info
from utils.feature_extractor import FeatureExtractor
from models.skill_matcher import SkillMatcher


class ResumeAnalyzer:
    """Analyze resume quality and provide improvement suggestions"""
    
    def __init__(self):
        self.text_processor = TextProcessor()
        self.feature_extractor = FeatureExtractor()
        self.skill_matcher = SkillMatcher()
        
    def analyze(self, resume_text):
        """
        Analyze a resume comprehensively
        
        Returns:
            dict: Analysis results with scores and suggestions
        """
        # Extract features
        features = self.feature_extractor.extract_resume_features(resume_text)
        
        # Check completeness
        completeness = self._check_completeness(features, resume_text)
        
        # Calculate quality score
        quality_score = self._calculate_quality_score(features, completeness)
        
        # Extract skills
        skills = self.skill_matcher.extract_skills(resume_text)
        
        # Check ATS compatibility
        ats_score = self._check_ats_compatibility(resume_text, features)
        
        # Generate suggestions
        suggestions = self._generate_suggestions(features, completeness, ats_score)
        
        # Determine overall rating
        rating = self._get_rating(quality_score)
        
        return {
            'quality_score': round(quality_score, 2),
            'ats_score': round(ats_score, 2),
            'rating': rating,
            'completeness': completeness,
            'skills': skills,
            'suggestions': suggestions,
            'features': features
        }
    
    def _check_completeness(self, features, text):
        """Check if resume has all essential sections"""
        sections = {
            'contact_info': features.get('has_email', False) and features.get('has_phone', False),
            'education': features.get('has_education_section', False),
            'experience': features.get('has_experience_section', False),
            'skills': features.get('has_skills_section', False),
            'summary': features.get('has_summary_section', False) or features.get('has_objective_section', False)
        }
        
        completeness_score = (sum(sections.values()) / len(sections)) * 100
        
        return {
            'score': round(completeness_score, 2),
            'sections': sections,
            'missing_sections': [name for name, present in sections.items() if not present]
        }
    
    def _calculate_quality_score(self, features, completeness):
        """Calculate overall quality score (0-100)"""
        score = 0
        
        # Completeness (40 points)
        score += (completeness['score'] / 100) * 40
        
        # Appropriate length (20 points)
        word_count = features.get('word_count', 0)
        if 300 <= word_count <= 1000:
            score += 20
        elif 200 <= word_count < 300 or 1000 < word_count <= 1500:
            score += 15
        elif word_count < 200:
            score += 5
        else:
            score += 10
        
        # Has structured format (15 points)
        if features.get('bullet_points', 0) >= 5:
            score += 15
        elif features.get('bullet_points', 0) >= 3:
            score += 10
        
        # Has timeline/dates (10 points)
        if features.get('year_mentions', 0) >= 2:
            score += 10
        elif features.get('year_mentions', 0) >= 1:
            score += 5
        
        # Contact information (10 points)
        if features.get('has_email', False):
            score += 5
        if features.get('has_phone', False):
            score += 5
        
        # Additional sections (5 points)
        bonus_sections = ['has_projects_section', 'has_certifications_section', 'has_awards_section']
        score += min(5, sum(1 for section in bonus_sections if features.get(section, False)) * 2)
        
        return min(100, score)
    
    def _check_ats_compatibility(self, text, features):
        """Check Applicant Tracking System compatibility"""
        score = 100  # Start with perfect score and deduct
        
        # Check for common ATS issues
        
        # Too short
        word_count = features.get('word_count', 0)
        if word_count < 200:
            score -= 20
        
        # Missing key sections
        required_sections = ['education', 'experience', 'skills']
        for section in required_sections:
            if not features.get(f'has_{section}_section', False):
                score -= 15
        
        # Check for special characters that might confuse ATS
        special_chars = ['•', '→', '★', '◆', '▪']
        special_char_count = sum(text.count(char) for char in special_chars)
        if special_char_count > 20:
            score -= 10
        
        # Check for tables/columns (hard to detect in plain text, but check for excessive tabs)
        if text.count('\t') > 10:
            score -= 10
        
        # Bonus for standard formatting
        if features.get('bullet_points', 0) >= 5:
            score += 5
        
        return max(0, min(100, score))
    
    def _generate_suggestions(self, features, completeness, ats_score):
        """Generate improvement suggestions"""
        suggestions = []
        
        # Missing sections
        if completeness['missing_sections']:
            for section in completeness['missing_sections']:
                suggestions.append({
                    'category': 'Completeness',
                    'priority': 'high',
                    'title': f'Add {section.replace("_", " ").title()} Section',
                    'description': f'Your resume is missing a {section.replace("_", " ")} section, which is important for most positions.'
                })
        
        # Length issues
        word_count = features.get('word_count', 0)
        if word_count < 200:
            suggestions.append({
                'category': 'Length',
                'priority': 'high',
                'title': 'Resume Too Short',
                'description': f'Your resume is only {word_count} words. Aim for 300-1000 words to provide sufficient detail.'
            })
        elif word_count > 1500:
            suggestions.append({
                'category': 'Length',
                'priority': 'medium',
                'title': 'Resume Too Long',
                'description': f'Your resume is {word_count} words. Consider condensing to 1000 words or less for better readability.'
            })
        
        # Formatting
        if features.get('bullet_points', 0) < 5:
            suggestions.append({
                'category': 'Formatting',
                'priority': 'medium',
                'title': 'Use More Bullet Points',
                'description': 'Use bullet points to make your experience and achievements easier to scan.'
            })
        
        # Timeline
        if features.get('year_mentions', 0) < 2:
            suggestions.append({
                'category': 'Content',
                'priority': 'medium',
                'title': 'Add Dates to Experience',
                'description': 'Include dates for your education and work experience to show your career timeline.'
            })
        
        # ATS compatibility
        if ats_score < 70:
            suggestions.append({
                'category': 'ATS Compatibility',
                'priority': 'high',
                'title': 'Improve ATS Compatibility',
                'description': 'Your resume may not be optimized for Applicant Tracking Systems. Use standard section headings and avoid complex formatting.'
            })
        
        # Additional sections
        if not features.get('has_projects_section', False):
            suggestions.append({
                'category': 'Enhancement',
                'priority': 'low',
                'title': 'Consider Adding Projects',
                'description': 'A projects section can showcase your practical skills and initiative.'
            })
        
        return suggestions
    
    def _get_rating(self, score):
        """Determine rating from score"""
        if score >= 90:
            return 'excellent'
        elif score >= 75:
            return 'good'
        elif score >= 60:
            return 'fair'
        elif score >= 40:
            return 'needs_improvement'
        else:
            return 'poor'
