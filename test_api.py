"""
Test the retrained models via HTTP API
"""

import requests
import json

API_URL = "http://localhost:5000/api"

print("=" * 70)
print("TESTING RETRAINED MODELS VIA API")
print("=" * 70)

# Test 1: Fraudulent job posting
print("\n[TEST 1] Fraudulent Job Posting")
print("-" * 70)
fraudulent_text = """URGENT! Work from home and earn $5000/week! 
No experience needed! Just send $50 processing fee to get started.
Limited positions available! Contact us at quickcash@gmail.com"""

try:
    response = requests.post(
        f"{API_URL}/analyze-job",
        json={"job_text": fraudulent_text},
        timeout=10
    )
    if response.status_code == 200:
        result = response.json()
        print(f"✓ Fraud Score: {result.get('fraud_score', 0):.2%}")
        print(f"✓ Is Fraudulent: {result.get('is_fraud', False)}")
        print(f"✓ Bias Score: {result.get('bias_score', 0):.2%}")
    else:
        print(f"✗ Error: {response.status_code}")
except Exception as e:
    print(f"✗ Connection Error: {e}")

# Test 2: Legitimate job posting
print("\n[TEST 2] Legitimate Job Posting")
print("-" * 70)
legitimate_text = """Software Engineer at TechCorp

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

Contact: careers@techcorp.com"""

try:
    response = requests.post(
        f"{API_URL}/analyze-job",
        json={"job_text": legitimate_text},
        timeout=10
    )
    if response.status_code == 200:
        result = response.json()
        print(f"✓ Fraud Score: {result.get('fraud_score', 0):.2%}")
        print(f"✓ Is Fraudulent: {result.get('is_fraud', False)}")
        print(f"✓ Bias Score: {result.get('bias_score', 0):.2%}")
    else:
        print(f"✗ Error: {response.status_code}")
except Exception as e:
    print(f"✗ Connection Error: {e}")

print("\n" + "=" * 70)
print("TESTING COMPLETE")
print("=" * 70)
