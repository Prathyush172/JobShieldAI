"""
Test the Job Analyzer API endpoint directly
"""
import requests
import json

API_URL = "http://127.0.0.1:5000"

# First, login to get a token
print("=" * 60)
print("TESTING JOB ANALYZER API")
print("=" * 60)

# Login
print("\n1. Logging in...")
login_response = requests.post(
    f"{API_URL}/api/auth/login",
    json={"email": "test@example.com", "password": "password123"}
)

if login_response.status_code != 200:
    print("❌ Login failed. Creating test account...")
    register_response = requests.post(
        f"{API_URL}/api/auth/register",
        json={"name": "Test User", "email": "test@example.com", "password": "password123"}
    )
    print(f"Register response: {register_response.status_code}")
    
    # Try login again
    login_response = requests.post(
        f"{API_URL}/api/auth/login",
        json={"email": "test@example.com", "password": "password123"}
    )

if login_response.status_code == 200:
    token = login_response.json()['token']
    print(f"✅ Logged in successfully")
    print(f"Token: {token[:20]}...")
else:
    print(f"❌ Login failed: {login_response.text}")
    exit(1)

# Test job analysis
print("\n2. Testing Job Analysis...")
job_text = """Title: Junior Data Analyst – Bengaluru (Hybrid)

Company: XYZ Analytics Pvt Ltd

Job Description:
We are hiring a Junior Data Analyst with basic knowledge of SQL and Python.
Location: Bengaluru (Hybrid).
Apply via the official careers page: careers.xyzanalytics.com
No application or registration fees.
Shortlisted candidates will be contacted via official company email."""

headers = {
    "Authorization": f"Bearer {token}",
    "Content-Type": "application/json"
}

analysis_response = requests.post(
    f"{API_URL}/api/analyze/job",
    headers=headers,
    json={"job_text": job_text}
)

print(f"\nStatus Code: {analysis_response.status_code}")

if analysis_response.status_code == 200:
    result = analysis_response.json()
    print("\n✅ Analysis successful!")
    print("\n" + "=" * 60)
    print("RESPONSE STRUCTURE")
    print("=" * 60)
    print(f"Keys: {list(result.keys())}")
    
    if 'fraud_analysis' in result:
        print(f"\nFraud Analysis Keys: {list(result['fraud_analysis'].keys())}")
        print(f"  - Has 'fraud_indicators': {'fraud_indicators' in result['fraud_analysis']}")
        print(f"  - Has 'recommendations': {'recommendations' in result['fraud_analysis']}")
        print(f"  - Risk Score: {result['fraud_analysis'].get('risk_score')}")
        
    if 'bias_analysis' in result:
        print(f"\nBias Analysis Keys: {list(result['bias_analysis'].keys())}")
        print(f"  - Has 'bias_categories': {'bias_categories' in result['bias_analysis']}")
        print(f"  - Has 'recommendations': {'recommendations' in result['bias_analysis']}")
        print(f"  - Has Bias: {result['bias_analysis'].get('has_bias')}")
    
    print("\n" + "=" * 60)
    print("FULL RESPONSE")
    print("=" * 60)
    print(json.dumps(result, indent=2))
else:
    print(f"\n❌ Analysis failed!")
    print(f"Response: {analysis_response.text}")
