# -*- coding: utf-8 -*-
"""
Simple Diagnostic Test for JobShieldAI
"""

import sys

print("=" * 60)
print("JobShieldAI Diagnostic Test")
print("=" * 60)

# Test 1: Import all models
print("\n1. Testing Model Imports...")
try:
    from models.fraud_detector import FraudDetector
    from models.bias_detector import BiasDetector
    from models.skill_matcher import SkillMatcher
    from models.resume_analyzer import ResumeAnalyzer
    print("   [OK] All models imported successfully")
except Exception as e:
    print(f"   [ERROR] Error importing models: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

# Test 2: Import utilities
print("\n2. Testing Utility Imports...")
try:
    from utils.text_processor import TextProcessor
    from utils.feature_extractor import FeatureExtractor
    print("   [OK] All utilities imported successfully")
except Exception as e:
    print(f"   [ERROR] Error importing utilities: {e}")
    import traceback
    traceback.print_exc()

# Test 3: Import visualizations
print("\n3. Testing Visualization Imports...")
try:
    from components.visualizations import create_risk_gauge, create_bias_breakdown
    print("   [OK] All visualizations imported successfully")
except Exception as e:
    print(f"   [ERROR] Error importing visualizations: {e}")
    import traceback
    traceback.print_exc()

# Test 4: Test Fraud Detector
print("\n4. Testing Fraud Detector...")
try:
    detector = FraudDetector()
    test_text = "Make $10,000/week from home! Send $99 registration fee!"
    result = detector.analyze(test_text)
    print(f"   [OK] Fraud detection working - Risk Score: {result['risk_score']}")
except Exception as e:
    print(f"   [ERROR] Error in fraud detector: {e}")
    import traceback
    traceback.print_exc()

# Test 5: Test Bias Detector
print("\n5. Testing Bias Detector...")
try:
    detector = BiasDetector()
    test_text = "Looking for young, energetic rockstar developer"
    result = detector.analyze(test_text)
    print(f"   [OK] Bias detection working - Bias Score: {result['bias_score']}")
except Exception as e:
    print(f"   [ERROR] Error in bias detector: {e}")
    import traceback
    traceback.print_exc()

# Test 6: Test Skill Matcher
print("\n6. Testing Skill Matcher...")
try:
    matcher = SkillMatcher()
    job_text = "We need Python, React, and SQL skills"
    resume_text = "I have experience with Python and JavaScript"
    result = matcher.match_skills(job_text, resume_text)
    print(f"   [OK] Skill matching working - Match: {result['match_percentage']}%")
except Exception as e:
    print(f"   [ERROR] Error in skill matcher: {e}")
    import traceback
    traceback.print_exc()

# Test 7: Test Resume Analyzer
print("\n7. Testing Resume Analyzer...")
try:
    analyzer = ResumeAnalyzer()
    test_resume = """
    John Doe
    john@email.com | 555-1234
    
    Education: BS Computer Science
    Experience: Software Engineer at Tech Co
    Skills: Python, JavaScript, SQL
    """
    result = analyzer.analyze(test_resume)
    print(f"   [OK] Resume analysis working - Quality Score: {result['quality_score']}")
except Exception as e:
    print(f"   [ERROR] Error in resume analyzer: {e}")
    import traceback
    traceback.print_exc()

print("\n" + "=" * 60)
print("Diagnostic Test Complete!")
print("=" * 60)
