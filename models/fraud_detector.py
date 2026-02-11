"""
Fraud Detection Model
Detects fraudulent job postings using ML and pattern matching
"""

import re
import os
import numpy as np
from utils.feature_extractor import FeatureExtractor
from utils.text_processor import TextProcessor, extract_contact_info, extract_salary_info
from config import FRAUD_KEYWORDS, SUSPICIOUS_PATTERNS, FRAUD_RISK_THRESHOLDS
from models.company_validator import CompanyValidator


class FraudDetector:
    """Detect fraudulent job postings using ML + rule-based ensemble"""
    
    def __init__(self):
        self.feature_extractor = FeatureExtractor()
        self.text_processor = TextProcessor()
        self.company_validator = CompanyValidator()
        
        # Try to load trained ML model
        self.ml_model = None
        self.vectorizer = None
        self._load_ml_model()

        
    def _load_ml_model(self):
        """Load trained ML model if available"""
        try:
            import joblib
            model_path = 'models/trained/fraud_detector.pkl'
            vectorizer_path = 'models/trained/fraud_vectorizer.pkl'
            
            if os.path.exists(model_path) and os.path.exists(vectorizer_path):
                self.ml_model = joblib.load(model_path)
                self.vectorizer = joblib.load(vectorizer_path)
                print("[OK] Loaded trained fraud detection model")
            else:
                print("[WARN] Trained model not found, using rule-based detection")
        except Exception as e:
            print(f"[WARN] Could not load ML model: {e}")
            self.ml_model = None
            self.vectorizer = None
        
    def analyze(self, job_posting_text):
        """
        Analyze a job posting for fraud indicators using ensemble approach
        
        Returns:
            dict: Analysis results with risk score and details
        """
        print(f"DEBUG: Analyzing job posting (len={len(job_posting_text)})")
        
        # Extract features
        features = self.feature_extractor.extract_job_posting_features(job_posting_text)
        print(f"DEBUG: Features extracted: keys={list(features.keys())}")
        
        # Calculate rule-based risk score
        rule_based_score = self._calculate_risk_score(job_posting_text, features)
        print(f"DEBUG: Rule-based score: {rule_based_score}")
        
        # Get ML prediction if model is available
        ml_score = 0
        if self.ml_model is not None and self.vectorizer is not None:
            try:
                X = self.vectorizer.transform([job_posting_text])
                ml_prediction = self.ml_model.predict_proba(X)[0]
                ml_score = ml_prediction[1] * 100  # Probability of fraud * 100
                print(f"DEBUG: ML score: {ml_score}")
            except Exception as e:
                print(f"⚠ ML prediction failed: {e}")
                ml_score = 0
        
        # Ensemble: weighted average (60% ML, 40% rule-based if ML available)
        if ml_score > 0:
            risk_score = (ml_score * 0.6) + (rule_based_score * 0.4)
        else:
            risk_score = rule_based_score
        
        # Identify red flags
        red_flags = self._identify_red_flags(job_posting_text, features)
        
        # Determine risk level
        risk_level = self._get_risk_level(risk_score)
        
        # Validate company (simulated extraction)
        # In a real app, we'd extract company name and email from the text or metadata
        # Here we simulate it or try to find an email in the text
        email_match = re.search(r'[\w\.-]+@[\w\.-]+', job_posting_text)
        email = email_match.group(0) if email_match else None
        
        # Simple extraction of potential company name (first few words)
        company_name = "Unknown Company"
        lines = job_posting_text.split('\n')
        if lines:
            first_line = lines[0].strip()
            if len(first_line) < 50:
                company_name = first_line
        
        print(f"DEBUG: Validating company: {company_name}, email={email}")
        try:
            company_analysis = self.company_validator.validate(company_name, email)
            print(f"DEBUG: Company analysis result type: {type(company_analysis)}")
        except Exception as e:
             print(f"ERROR: Company validation failed: {e}")
             company_analysis = {
                'trust_score': 50,
                'trust_level': 'Unknown',
                'flags': [],
                'details': {}
             }

        # Generate recommendations
        recommendations = self._generate_recommendations(risk_level, red_flags)
        
        # Format fraud indicators for frontend
        fraud_indicators = [flag['details'] for flag in red_flags]
        
        return {
            'risk_score': round(risk_score, 2),
            'risk_level': risk_level,
            'fraud_indicators': fraud_indicators,  # Frontend expects this
            'red_flags': red_flags,  # Keep for backward compatibility
            'recommendations': recommendations,  # Frontend expects this
            'company_analysis': company_analysis, # New field
            'trust_score': company_analysis.get('trust_score', 0) if company_analysis else 0, # New field with safety
            'is_suspicious': risk_score >= FRAUD_RISK_THRESHOLDS['medium'],
            'ml_enabled': self.ml_model is not None
        }
    
    def _calculate_risk_score(self, text, features):
        """Calculate fraud risk score (0-100)"""
        score = 0
        
        # Fraud keywords (up to 30 points)
        keyword_score = min(30, features['fraud_keyword_count'] * 5)
        score += keyword_score
        
        # Personal email (15 points)
        if features.get('has_personal_email', False):
            score += 15
        
        # Suspicious patterns (5 points each, up to 25 points)
        pattern_score = 0
        for pattern_name in SUSPICIOUS_PATTERNS.keys():
            if features.get(f'has_{pattern_name}', False):
                pattern_score += 5
        score += min(25, pattern_score)
        
        # Urgency indicators (up to 15 points)
        urgency_score = min(15, features.get('urgency_score', 0) * 3)
        score += urgency_score
        
        # Excessive punctuation (up to 10 points)
        if features.get('exclamation_count', 0) > 3:
            score += min(10, features['exclamation_count'])
        
        # High caps ratio (up to 10 points)
        if features.get('caps_ratio', 0) > 0.1:
            score += min(10, features['caps_ratio'] * 50)
        
        # Missing salary information (5 points)
        if not features.get('has_salary', False):
            score += 5
        
        # Very short or very long postings
        word_count = features.get('word_count', 0)
        if word_count < 50:
            score += 10
        elif word_count > 1000:
            score += 5
        
        return min(100, score)
    
    def _identify_red_flags(self, text, features):
        """Identify specific red flags in the posting"""
        red_flags = []
        
        # Check for fraud keywords
        found_keywords = [
            keyword for keyword in FRAUD_KEYWORDS
            if keyword.lower() in text.lower()
        ]
        if found_keywords:
            red_flags.append({
                'type': 'Fraud Keywords',
                'severity': 'high',
                'details': f"Found suspicious keywords: {', '.join(found_keywords[:5])}"
            })
        
        # Check for personal email
        if features.get('has_personal_email', False):
            red_flags.append({
                'type': 'Personal Email',
                'severity': 'high',
                'details': 'Using personal email domain (Gmail, Yahoo, etc.) instead of company domain'
            })
        
        # Check for unrealistic salary
        if features.get('has_unrealistic_salary', False):
            red_flags.append({
                'type': 'Unrealistic Salary',
                'severity': 'medium',
                'details': 'Salary claims appear unusually high or unrealistic'
            })
        
        # Check for vague company description
        if features.get('has_vague_company', False):
            red_flags.append({
                'type': 'Vague Company',
                'severity': 'medium',
                'details': 'Company description is vague or generic'
            })
        
        # Check for urgency tactics
        if features.get('urgency_score', 0) >= 3:
            red_flags.append({
                'type': 'Urgency Tactics',
                'severity': 'medium',
                'details': 'Uses high-pressure urgency language'
            })
        
        # Check for excessive punctuation
        if features.get('exclamation_count', 0) > 5:
            red_flags.append({
                'type': 'Excessive Punctuation',
                'severity': 'low',
                'details': f"Excessive use of exclamation marks ({features['exclamation_count']})"
            })
        
        # Check for all caps
        if features.get('has_all_caps', False):
            red_flags.append({
                'type': 'All Caps',
                'severity': 'low',
                'details': 'Contains words in ALL CAPS (unprofessional)'
            })
        
        # Check posting length
        word_count = features.get('word_count', 0)
        if word_count < 50:
            red_flags.append({
                'type': 'Too Short',
                'severity': 'medium',
                'details': f'Very brief posting ({word_count} words) - lacks detail'
            })
        
        # Missing contact information
        if not features.get('has_email', False) and not features.get('has_phone', False):
            red_flags.append({
                'type': 'No Contact Info',
                'severity': 'low',
                'details': 'No clear contact information provided'
            })
        
        return red_flags
    
    def _get_risk_level(self, score):
        """Determine risk level from score"""
        if score >= FRAUD_RISK_THRESHOLDS['high']:
            return 'high'
        elif score >= FRAUD_RISK_THRESHOLDS['medium']:
            return 'medium'
        elif score >= FRAUD_RISK_THRESHOLDS['low']:
            return 'low'
        else:
            return 'minimal'
    
    
    def _generate_recommendations(self, risk_level, red_flags):
        """Generate actionable recommendations based on risk level"""
        recommendations = []
        
        if risk_level == 'minimal':
            recommendations.append('✅ This posting appears legitimate. Proceed with standard application process.')
            recommendations.append('Always research the company independently before sharing personal information.')
        elif risk_level == 'low':
            recommendations.append('⚠️ Exercise normal caution when applying.')
            recommendations.append('Verify the company exists and has a legitimate web presence.')
            recommendations.append('Be cautious about sharing sensitive personal information.')
        elif risk_level == 'medium':
            recommendations.append('⚠️ Research the company thoroughly before applying.')
            recommendations.append('Look for independent reviews and verify company registration.')
            recommendations.append('Never pay money upfront for job opportunities.')
            recommendations.append('Be wary of requests for personal financial information.')
        else:  # high
            recommendations.append('🚨 Proceed with extreme caution or avoid this posting.')
            recommendations.append('This posting shows multiple serious fraud indicators.')
            recommendations.append('Do NOT send money or provide financial information.')
            recommendations.append('Report this posting to the job board administrators.')
        
        # Add specific recommendations based on red flags
        high_severity_flags = [f for f in red_flags if f['severity'] == 'high']
        if high_severity_flags:
            for flag in high_severity_flags[:2]:  # Top 2 high-severity issues
                if flag['type'] == 'Personal Email':
                    recommendations.append('🚩 Legitimate companies use corporate email addresses, not Gmail/Yahoo.')
                elif flag['type'] == 'Fraud Keywords':
                    recommendations.append('🚩 Language used is typical of scam postings.')
        
        return recommendations

