"""
Process Kaggle fake_job_postings.csv into training datasets
for fraud detection, bias detection, and skill extraction models.
"""

import os
import re
import pandas as pd
import numpy as np
from typing import List, Tuple


# --- Bias detection keywords ---
BIAS_KEYWORDS = {
    'age': [
        'young', 'youthful', 'energetic', 'digital native', 'recent graduate',
        'fresh graduate', 'mature', 'senior citizen', 'young blood',
        'new grad', 'millennials', 'gen z', 'baby boomer', 'aging',
        'over 40', 'under 25', 'early career only'
    ],
    'gender': [
        'he ', 'she ', ' his ', ' her ', 'him ', 'himself', 'herself',
        'rockstar', 'ninja', 'aggressive', 'manpower', 'chairman',
        'salesman', 'waitress', 'businessman', 'foreman', 'male only',
        'female only', 'guys', 'brotherhood', 'fraternity', 'sorority',
        'manning', 'policeman', 'fireman'
    ],
    'racial': [
        'native speaker', 'native english', 'cultural fit', 'traditional values',
        'american born', 'country of origin', 'national origin',
        'mother tongue', 'first language english'
    ],
    'disability': [
        'able-bodied', 'physically fit', 'must be able to stand',
        'must be able to walk', 'no disabilities', 'healthy individual',
        'sound mind and body', 'normal hearing', 'perfect vision',
        'free from disabilities'
    ]
}

# --- Common technical skills for extraction ---
SKILL_PATTERNS = [
    # Programming languages
    r'\bPython\b', r'\bJava\b(?!Script)', r'\bJavaScript\b', r'\bC\+\+\b',
    r'\bC#\b', r'\bRuby\b', r'\bGo\b(?:lang)?', r'\bRust\b', r'\bSwift\b',
    r'\bKotlin\b', r'\bTypeScript\b', r'\bPHP\b', r'\bScala\b', r'\bPerl\b',
    r'\bR\b(?= programming| language| studio)', r'\bMatlab\b',
    r'\bObjective.?C\b', r'\bVB\.?NET\b', r'\bDart\b',
    # Web frameworks & tools
    r'\bReact\b', r'\bAngular\b', r'\bVue\.?js\b', r'\bNode\.?js\b',
    r'\bDjango\b', r'\bFlask\b', r'\bSpring\b', r'\bExpress\.?js\b',
    r'\bNext\.?js\b', r'\bRails\b', r'\bLaravel\b', r'\bjQuery\b',
    r'\bBootstrap\b', r'\bHTML\b', r'\bCSS\b', r'\bSASS\b', r'\bLESS\b',
    # Data & ML
    r'\bSQL\b', r'\bMySQL\b', r'\bPostgreSQL\b', r'\bMongoDB\b',
    r'\bOracle\b(?! (company|corp))', r'\bRedis\b', r'\bElasticsearch\b',
    r'\bCassandra\b', r'\bHadoop\b', r'\bSpark\b', r'\bKafka\b',
    r'\bTensorFlow\b', r'\bPyTorch\b', r'\bScikit.?learn\b',
    r'\bPandas\b', r'\bNumPy\b', r'\bNLP\b',
    r'\bMachine Learning\b', r'\bDeep Learning\b', r'\bData Analysis\b',
    r'\bData Science\b', r'\bBig Data\b', r'\bTableau\b', r'\bPower BI\b',
    # Cloud & DevOps
    r'\bAWS\b', r'\bAzure\b', r'\bGCP\b', r'\bDocker\b', r'\bKubernetes\b',
    r'\bJenkins\b', r'\bTerraform\b', r'\bAnsible\b', r'\bCI/CD\b',
    r'\bLinux\b', r'\bGit\b(?!Hub)', r'\bGitHub\b',
    # Soft skills
    r'\bCommunication\b', r'\bLeadership\b', r'\bProblem.?Solving\b',
    r'\bTeamwork\b', r'\bProject Management\b', r'\bAgile\b', r'\bScrum\b',
    # Other
    r'\bSalesforce\b', r'\bSAP\b', r'\bJIRA\b', r'\bSharePoint\b',
    r'\bPhotoshop\b', r'\bIllustrator\b', r'\bFigma\b', r'\bSketch\b',
    r'\bAutoCAD\b', r'\bExcel\b', r'\bPowerPoint\b',
    r'\bREST\b(?:ful)?(?:\s*API)?', r'\bGraphQL\b', r'\bAPI\b',
    r'\bMicroservices\b', r'\bSOA\b',
]


def load_kaggle_data(filepath: str) -> pd.DataFrame:
    """Load and clean the Kaggle fake_job_postings dataset."""
    df = pd.read_csv(filepath)
    # Fill NaN with empty strings for text columns
    text_cols = ['title', 'location', 'department', 'company_profile',
                 'description', 'requirements', 'benefits', 'industry', 'function']
    for col in text_cols:
        if col in df.columns:
            df[col] = df[col].fillna('')
    return df


def create_combined_text(row) -> str:
    """Combine relevant text fields into a single text for analysis."""
    parts = []
    if row.get('title', ''):
        parts.append(f"{row['title']}")
    if row.get('description', ''):
        parts.append(row['description'])
    if row.get('requirements', ''):
        parts.append(row['requirements'])
    if row.get('benefits', ''):
        parts.append(row['benefits'])
    if row.get('company_profile', ''):
        parts.append(row['company_profile'])
    return '\n\n'.join(parts)


def generate_fraud_dataset(df: pd.DataFrame) -> pd.DataFrame:
    """Generate fraud detection training data from Kaggle dataset."""
    print("Generating fraud detection dataset...")

    records = []
    for _, row in df.iterrows():
        text = create_combined_text(row)
        if len(text.strip()) < 20:
            continue
        records.append({
            'text': text,
            'is_fraud': int(row['fraudulent'])
        })

    result = pd.DataFrame(records)
    print(f"  Total samples: {len(result)}")
    print(f"  Fraudulent: {result['is_fraud'].sum()}")
    print(f"  Legitimate: {(result['is_fraud'] == 0).sum()}")
    return result


def detect_bias(text: str) -> Tuple[int, str]:
    """Detect bias in text using keyword matching."""
    text_lower = text.lower()
    for bias_type, keywords in BIAS_KEYWORDS.items():
        for keyword in keywords:
            if keyword.lower() in text_lower:
                return 1, bias_type
    return 0, 'none'


def generate_bias_dataset(df: pd.DataFrame) -> pd.DataFrame:
    """Generate bias detection training data from Kaggle dataset."""
    print("Generating bias detection dataset...")

    records = []
    for _, row in df.iterrows():
        text = create_combined_text(row)
        if len(text.strip()) < 20:
            continue
        has_bias, bias_type = detect_bias(text)
        records.append({
            'text': text,
            'has_bias': has_bias,
            'bias_type': bias_type
        })

    result = pd.DataFrame(records)
    print(f"  Total samples: {len(result)}")
    print(f"  Biased: {result['has_bias'].sum()}")
    print(f"  Unbiased: {(result['has_bias'] == 0).sum()}")
    print(f"  Bias types: {result[result['has_bias']==1]['bias_type'].value_counts().to_dict()}")
    return result


def extract_skills(text: str) -> List[str]:
    """Extract skills from text using regex patterns."""
    found_skills = set()
    for pattern in SKILL_PATTERNS:
        matches = re.findall(pattern, text, re.IGNORECASE)
        for match in matches:
            # Normalize the skill name
            skill = match.strip()
            if len(skill) > 1:
                found_skills.add(skill)
    return sorted(list(found_skills))


def generate_skill_dataset(df: pd.DataFrame) -> pd.DataFrame:
    """Generate skill extraction training data from Kaggle dataset."""
    print("Generating skill extraction dataset...")

    records = []
    for _, row in df.iterrows():
        text = create_combined_text(row)
        if len(text.strip()) < 20:
            continue
        skills = extract_skills(text)
        if skills:  # Only include rows with detected skills
            records.append({
                'text': text,
                'skills': ','.join(skills)
            })

    result = pd.DataFrame(records)
    print(f"  Total samples with skills: {len(result)}")
    # Count unique skills
    all_skills = set()
    for s in result['skills']:
        all_skills.update(s.split(','))
    print(f"  Unique skills detected: {len(all_skills)}")
    return result


def main():
    # Paths
    kaggle_path = os.path.join(os.path.dirname(__file__), '..', 'data', 'training',
                               'kaggle_data', 'fake_job_postings.csv')
    output_dir = os.path.join(os.path.dirname(__file__), '..', 'data', 'training')
    backup_dir = os.path.join(output_dir, 'backup_synthetic')

    # Load data
    print("=" * 60)
    print("Processing Kaggle fake_job_postings.csv")
    print("=" * 60)
    df = load_kaggle_data(kaggle_path)
    print(f"Loaded {len(df)} job postings\n")

    # Backup existing synthetic data
    os.makedirs(backup_dir, exist_ok=True)
    for fname in ['fraud_data.csv', 'bias_data.csv', 'skill_data.csv']:
        src = os.path.join(output_dir, fname)
        if os.path.exists(src):
            import shutil
            dst = os.path.join(backup_dir, fname)
            shutil.copy2(src, dst)
            print(f"Backed up {fname} -> backup_synthetic/")

    print()

    # Generate datasets
    fraud_df = generate_fraud_dataset(df)
    fraud_df.to_csv(os.path.join(output_dir, 'fraud_data.csv'), index=False)
    print(f"[OK] Saved fraud_data.csv ({len(fraud_df)} samples)\n")

    bias_df = generate_bias_dataset(df)
    bias_df.to_csv(os.path.join(output_dir, 'bias_data.csv'), index=False)
    print(f"[OK] Saved bias_data.csv ({len(bias_df)} samples)\n")

    skill_df = generate_skill_dataset(df)
    skill_df.to_csv(os.path.join(output_dir, 'skill_data.csv'), index=False)
    print(f"[OK] Saved skill_data.csv ({len(skill_df)} samples)\n")

    print("=" * 60)
    print("SUCCESS! All datasets generated from Kaggle data.")
    print(f"  Fraud detection:  {len(fraud_df)} samples")
    print(f"  Bias detection:   {len(bias_df)} samples")
    print(f"  Skill extraction: {len(skill_df)} samples")
    print(f"  Backup saved to:  {backup_dir}")
    print("=" * 60)


if __name__ == '__main__':
    main()
