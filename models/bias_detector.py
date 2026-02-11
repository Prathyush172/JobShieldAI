"""
Bias Detection Model
Detects discriminatory language and bias in job postings using ML + rule-based ensemble
"""

import re
import os
from utils.text_processor import TextProcessor
from config import BIAS_PATTERNS, BIAS_SEVERITY_THRESHOLDS


class BiasDetector:
    """Detect bias and discriminatory language in job postings using ML + rules"""
    
    def __init__(self):
        self.text_processor = TextProcessor()
        
        # Try to load trained ML model
        self.ml_model = None
        self.vectorizer = None
        self._load_ml_model()
    
    def _load_ml_model(self):
        """Load trained ML model if available"""
        try:
            import joblib
            model_path = 'models/trained/bias_detector.pkl'
            vectorizer_path = 'models/trained/bias_vectorizer.pkl'
            
            if os.path.exists(model_path) and os.path.exists(vectorizer_path):
                self.ml_model = joblib.load(model_path)
                self.vectorizer = joblib.load(vectorizer_path)
                print("[OK] Loaded trained bias detection model")
            else:
                print("[WARN] Trained model not found, using rule-based detection")
        except Exception as e:
            print(f"[WARN] Could not load ML model: {e}")
            self.ml_model = None
            self.vectorizer = None
        
    def analyze(self, job_posting_text):
        """
        Analyze a job posting for bias using ensemble approach
        
        Returns:
            dict: Analysis results with bias score and details
        """
        # Detect bias by category (rule-based)
        bias_findings = self._detect_bias_by_category(job_posting_text)
        
        # Calculate rule-based bias score
        rule_based_score = self._calculate_bias_score(bias_findings)
        
        # Get ML prediction if model is available
        ml_score = 0
        if self.ml_model is not None and self.vectorizer is not None:
            try:
                X = self.vectorizer.transform([job_posting_text])
                ml_prediction = self.ml_model.predict_proba(X)[0]
                ml_score = ml_prediction[1] * 100  # Probability of bias * 100
            except Exception as e:
                print(f"⚠ ML prediction failed: {e}")
                ml_score = 0
        
        # Ensemble: weighted average (70% ML, 30% rule-based if ML available)
        if ml_score > 0:
            bias_score = (ml_score * 0.7) + (rule_based_score * 0.3)
        else:
            bias_score = rule_based_score
        
        # Determine severity level
        severity_level = self._get_severity_level(bias_score)
        
        # Generate recommendations
        recommendations = self._generate_recommendations(bias_findings)
        
        # Format bias categories for frontend
        bias_categories = {}
        for category, data in bias_findings.items():
            if data['detected']:
                # Extract just the keywords/contexts for frontend display
                bias_categories[category] = [instance['keyword'] for instance in data['instances']]
        
        # Generate summary
        summary = self._generate_summary(severity_level, bias_findings)
        
        # Format recommendations as simple strings for frontend
        recommendation_strings = [rec['suggestion'] for rec in recommendations]
        
        return {
            'bias_score': round(bias_score, 2),
            'has_bias': bias_score >= BIAS_SEVERITY_THRESHOLDS['low'],
            'bias_categories': bias_categories,  # Frontend expects this
            'recommendations': recommendation_strings,  # Frontend expects list of strings
            'severity_level': severity_level,
            'bias_findings': bias_findings,  # Keep for detailed analysis
            'ml_enabled': self.ml_model is not None
        }
    
    def _detect_bias_by_category(self, text):
        """Detect bias in each category"""
        findings = {}
        text_lower = text.lower()
        
        for category, patterns in BIAS_PATTERNS.items():
            category_findings = {
                'detected': False,
                'instances': [],
                'count': 0,
                'severity': 'none'
            }
            
            # Check keywords
            for keyword in patterns['keywords']:
                if keyword.lower() in text_lower:
                    # Find actual instances with context
                    pattern = re.compile(r'.{0,30}\b' + re.escape(keyword) + r'\b.{0,30}', re.IGNORECASE)
                    matches = pattern.findall(text)
                    
                    for match in matches:
                        category_findings['instances'].append({
                            'keyword': keyword,
                            'context': match.strip(),
                            'type': category
                        })
                    
                    category_findings['detected'] = True
                    category_findings['count'] += len(matches)
            
            # Check regex patterns
            for pattern in patterns['patterns']:
                matches = re.finditer(pattern, text, re.IGNORECASE)
                for match in matches:
                    start = max(0, match.start() - 30)
                    end = min(len(text), match.end() + 30)
                    context = text[start:end].strip()
                    
                    category_findings['instances'].append({
                        'keyword': match.group(),
                        'context': context,
                        'type': category
                    })
                    
                    category_findings['detected'] = True
                    category_findings['count'] += 1
            
            # Determine severity for this category
            if category_findings['count'] > 0:
                if category_findings['count'] >= 3:
                    category_findings['severity'] = 'high'
                elif category_findings['count'] >= 2:
                    category_findings['severity'] = 'medium'
                else:
                    category_findings['severity'] = 'low'
            
            findings[category] = category_findings
        
        return findings
    
    def _calculate_bias_score(self, findings):
        """Calculate overall bias score (0-100)"""
        score = 0
        
        severity_weights = {
            'high': 25,
            'medium': 15,
            'low': 10
        }
        
        for category, data in findings.items():
            if data['detected']:
                severity = data['severity']
                score += severity_weights.get(severity, 0)
        
        return min(100, score)
    
    def _get_severity_level(self, score):
        """Determine severity level from score"""
        if score >= BIAS_SEVERITY_THRESHOLDS['high']:
            return 'high'
        elif score >= BIAS_SEVERITY_THRESHOLDS['medium']:
            return 'medium'
        elif score >= BIAS_SEVERITY_THRESHOLDS['low']:
            return 'low'
        else:
            return 'none'
    
    def _generate_recommendations(self, findings):
        """Generate recommendations to fix bias"""
        recommendations = []
        
        category_recommendations = {
            'age': {
                'title': 'Age Bias',
                'suggestion': 'Remove age-related terms like "young", "energetic", "recent graduate". Focus on required skills and experience level instead.',
                'examples': [
                    'Replace "young and energetic" with "motivated and enthusiastic"',
                    'Replace "recent graduate" with "entry-level candidates"',
                    'Replace "digital native" with "proficient with modern technology"'
                ]
            },
            'gender': {
                'title': 'Gender Bias',
                'suggestion': 'Use gender-neutral language and avoid gendered pronouns or stereotypical terms.',
                'examples': [
                    'Replace "he/she" with "they" or rephrase to avoid pronouns',
                    'Replace "rockstar/ninja/guru" with "expert" or "specialist"',
                    'Replace "aggressive" with "assertive" or "proactive"'
                ]
            },
            'racial': {
                'title': 'Racial/Ethnic Bias',
                'suggestion': 'Focus on job requirements rather than cultural or linguistic background.',
                'examples': [
                    'Replace "native speaker" with "fluent in [language]"',
                    'Replace "cultural fit" with "alignment with company values"',
                    'Avoid references to "traditional values" or similar coded language'
                ]
            },
            'disability': {
                'title': 'Disability Bias',
                'suggestion': 'Only include physical requirements if they are essential job functions.',
                'examples': [
                    'Remove "able-bodied" unless specific physical tasks are required',
                    'Replace "must be able to stand" with specific job requirements',
                    'Avoid blanket physical requirements; focus on actual job duties'
                ]
            }
        }
        
        for category, data in findings.items():
            if data['detected']:
                rec = category_recommendations.get(category, {})
                if rec:
                    recommendations.append({
                        'category': category,
                        'title': rec['title'],
                        'severity': data['severity'],
                        'suggestion': rec['suggestion'],
                        'examples': rec['examples'],
                        'instances_found': data['count']
                    })
        
        return recommendations
    
    def _generate_summary(self, severity_level, findings):
        """Generate summary of bias analysis"""
        summaries = {
            'none': '✅ No significant bias detected. The job posting uses inclusive language.',
            'low': '⚠️ Minor bias detected. Consider reviewing the suggested changes for more inclusive language.',
            'medium': '⚠️ Moderate bias detected. This posting contains language that may discourage qualified candidates.',
            'high': '🚨 Significant bias detected. This posting contains discriminatory language that should be revised.'
        }
        
        base_summary = summaries.get(severity_level, '')
        
        # Add category breakdown
        detected_categories = [cat for cat, data in findings.items() if data['detected']]
        if detected_categories:
            categories_str = ', '.join([cat.replace('_', ' ').title() for cat in detected_categories])
            base_summary += f"\n\n**Bias Categories Found:** {categories_str}"
        
        return base_summary
