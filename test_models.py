"""
Test the retrained models with sample job postings
"""

import sys
sys.path.append('.')

from analyzers.fraud_detector import FraudDetector
from analyzers.bias_detector import BiasDetector

# Initialize analyzers
fraud_detector = FraudDetector()
bias_detector = BiasDetector()

print("=" * 70)
print("TESTING RETRAINED MODELS WITH KAGGLE DATA")
print("=" * 70)

# Test 1: Obvious fraudulent posting
print("\n[TEST 1] Fraudulent Job Posting")
print("-" * 70)
fraudulent_text = """
URGENT! Work from home and earn $5000/week! 
No experience needed! Just send $50 processing fee to get started.
Limited positions available! Contact us at quickcash@gmail.com
Act now before it's too late!
"""
print(f"Text: {fraudulent_text.strip()}")
fraud_result = fraud_detector.detect_fraud(fraudulent_text)
print(f"\n✓ Fraud Score: {fraud_result['fraud_score']:.2%}")
print(f"✓ Is Fraudulent: {fraud_result['is_fraud']}")
print(f"✓ Confidence: {fraud_result['confidence']:.2%}")

# Test 2: Legitimate job posting
print("\n\n[TEST 2] Legitimate Job Posting")
print("-" * 70)
legitimate_text = """
Software Engineer at TechCorp

We are seeking a talented Software Engineer to join our team in San Francisco.

Requirements:
- 3+ years of experience with Python, JavaScript
- Experience with React, Node.js
- Strong problem-solving skills
- Bachelor's degree in Computer Science or related field

Benefits:
- Competitive salary ($120k-$150k)
- Health insurance and 401(k)
- Professional development opportunities
- Flexible work schedule

Contact: careers@techcorp.com
"""
print(f"Text: {legitimate_text.strip()[:200]}...")
fraud_result2 = fraud_detector.detect_fraud(legitimate_text)
print(f"\n✓ Fraud Score: {fraud_result2['fraud_score']:.2%}")
print(f"✓ Is Fraudulent: {fraud_result2['is_fraud']}")
print(f"✓ Confidence: {fraud_result2['confidence']:.2%}")

# Test 3: Biased job posting
print("\n\n[TEST 3] Biased Job Posting")
print("-" * 70)
biased_text = """
Looking for young and energetic rockstar developer!
Must be a digital native who can work long hours.
Recent graduates preferred.
"""
print(f"Text: {biased_text.strip()}")
bias_result = bias_detector.detect_bias(biased_text)
print(f"\n✓ Bias Score: {bias_result['bias_score']:.2%}")
print(f"✓ Has Bias: {bias_result['has_bias']}")
print(f"✓ Bias Types: {bias_result.get('bias_types', [])}")

# Test 4: Inclusive job posting
print("\n\n[TEST 4] Inclusive Job Posting")
print("-" * 70)
inclusive_text = """
We are looking for a motivated and collaborative professional.
The ideal candidate is detail-oriented and results-driven.
We are an equal opportunity employer committed to diversity and inclusion.
"""
print(f"Text: {inclusive_text.strip()}")
bias_result2 = bias_detector.detect_bias(inclusive_text)
print(f"\n✓ Bias Score: {bias_result2['bias_score']:.2%}")
print(f"✓ Has Bias: {bias_result2['has_bias']}")
print(f"✓ Bias Types: {bias_result2.get('bias_types', [])}")

print("\n" + "=" * 70)
print("TESTING COMPLETE")
print("=" * 70)
