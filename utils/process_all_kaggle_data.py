"""
Process ALL Kaggle datasets for JobShieldAI training
- Job postings (fraud detection + bias detection)
- Resumes (resume scoring + skill extraction)
- Skills (skill matching)
"""

import os
import re
import pandas as pd
import numpy as np
from typing import List, Tuple

# Import the existing processing functions
import sys
sys.path.append(os.path.dirname(__file__))

# --- Bias detection keywords (from previous script) ---
BIAS_KEYWORDS = {
    'age': [
        'young', 'youthful', 'energetic', 'digital native', 'recent graduate',
        'fresh graduate', 'mature', 'senior citizen', 'young blood',
        'new grad', 'millennials', 'gen z', 'baby boomer', 'aging'
    ],
    'gender': [
        'he ', 'she ', ' his ', ' her ', 'him ', 'himself', 'herself',
        'rockstar', 'ninja', 'aggressive', 'manpower', 'chairman',
        'salesman', 'waitress', 'businessman', 'foreman', 'male only',
        'female only', 'guys', 'brotherhood', 'fraternity', 'sorority'
    ],
    'racial': [
        'native speaker', 'native english', 'cultural fit', 'traditional values',
        'american born', 'country of origin', 'national origin',
        'mother tongue', 'first language english'
    ],
    'disability': [
        'able-bodied', 'physically fit', 'must be able to stand',
        'must be able to walk', 'no disabilities', 'healthy individual',
        'sound mind and body', 'normal hearing', 'perfect vision'
    ]
}

# --- Skill patterns (from previous script) ---
SKILL_PATTERNS = [
    r'\bPython\b', r'\bJava\b(?!Script)', r'\bJavaScript\b', r'\bC\+\+\b',
    r'\bC#\b', r'\bRuby\b', r'\bGo\b(?:lang)?', r'\bRust\b', r'\bSwift\b',
    r'\bKotlin\b', r'\bTypeScript\b', r'\bPHP\b', r'\bScala\b', r'\bPerl\b',
    r'\bR\b(?= programming| language| studio)', r'\bMatlab\b',
    r'\bReact\b', r'\bAngular\b', r'\bVue\.?js\b', r'\bNode\.?js\b',
    r'\bDjango\b', r'\bFlask\b', r'\bSpring\b', r'\bExpress\.?js\b',
    r'\bSQL\b', r'\bMySQL\b', r'\bPostgreSQL\b', r'\bMongoDB\b',
    r'\bOracle\b(?! (company|corp))', r'\bRedis\b', r'\bElasticsearch\b',
    r'\bTensorFlow\b', r'\bPyTorch\b', r'\bScikit.?learn\b',
    r'\bPandas\b', r'\bNumPy\b', r'\bNLP\b',
    r'\bMachine Learning\b', r'\bDeep Learning\b', r'\bData Analysis\b',
    r'\bAWS\b', r'\bAzure\b', r'\bGCP\b', r'\bDocker\b', r'\bKubernetes\b',
    r'\bJenkins\b', r'\bTerraform\b', r'\bAnsible\b', r'\bCI/CD\b',
    r'\bLinux\b', r'\bGit\b(?!Hub)', r'\bGitHub\b',
    r'\bCommunication\b', r'\bLeadership\b', r'\bProblem.?Solving\b',
    r'\bTeamwork\b', r'\bProject Management\b', r'\bAgile\b', r'\bScrum\b',
    r'\bSalesforce\b', r'\bSAP\b', r'\bJIRA\b', r'\bSharePoint\b',
    r'\bExcel\b', r'\bPowerPoint\b', r'\bREST\b(?:ful)?(?:\s*API)?',
]


def extract_skills(text: str) -> List[str]:
    """Extract skills from text using regex patterns."""
    found_skills = set()
    for pattern in SKILL_PATTERNS:
        matches = re.findall(pattern, text, re.IGNORECASE)
        for match in matches:
            skill = match.strip()
            if len(skill) > 1:
                found_skills.add(skill)
    return sorted(list(found_skills))


def detect_bias(text: str) -> Tuple[int, str]:
    """Detect bias in text using keyword matching."""
    text_lower = text.lower()
    for bias_type, keywords in BIAS_KEYWORDS.items():
        for keyword in keywords:
            if keyword.lower() in text_lower:
                return 1, bias_type
    return 0, 'none'


def process_job_postings():
    """Process fake_job_postings.csv for fraud and bias detection."""
    print("\n" + "="*70)
    print("PROCESSING JOB POSTINGS DATASET")
    print("="*70)
    
    kaggle_path = 'data/training/kaggle_data/fake_job_postings.csv'
    df = pd.read_csv(kaggle_path)
    
    # Fill NaN
    text_cols = ['title', 'description', 'requirements', 'benefits', 'company_profile']
    for col in text_cols:
        if col in df.columns:
            df[col] = df[col].fillna('')
    
    # Create combined text
    df['text'] = df.apply(lambda row: '\n\n'.join([
        str(row.get('title', '')),
        str(row.get('description', '')),
        str(row.get('requirements', '')),
        str(row.get('benefits', ''))
    ]), axis=1)
    
    # Fraud dataset
    fraud_df = df[['text', 'fraudulent']].copy()
    fraud_df.columns = ['text', 'is_fraud']
    fraud_df = fraud_df[fraud_df['text'].str.len() > 20]
    
    # Bias dataset
    bias_results = df['text'].apply(detect_bias)
    bias_df = pd.DataFrame({
        'text': df['text'],
        'has_bias': [r[0] for r in bias_results],
        'bias_type': [r[1] for r in bias_results]
    })
    bias_df = bias_df[bias_df['text'].str.len() > 20]
    
    # Skill dataset from job postings
    skill_results = df['text'].apply(extract_skills)
    skill_df = pd.DataFrame({
        'text': df['text'],
        'skills': [','.join(s) for s in skill_results]
    })
    skill_df = skill_df[skill_df['skills'].str.len() > 0]
    
    print(f"✓ Fraud dataset: {len(fraud_df)} samples")
    print(f"✓ Bias dataset: {len(bias_df)} samples")
    print(f"✓ Skill dataset (from jobs): {len(skill_df)} samples")
    
    return fraud_df, bias_df, skill_df


def process_resumes():
    """Process resume dataset for resume scoring and skill extraction."""
    print("\n" + "="*70)
    print("PROCESSING RESUME DATASET")
    print("="*70)
    
    resume_path = 'data/training/kaggle_resume/data.csv'
    df = pd.read_csv(resume_path)
    
    # Handle NaN values in Resume column
    df['Resume'] = df['Resume'].fillna('')
    df = df[df['Resume'].str.len() > 50]  # Filter out empty/short resumes
    
    print(f"Loaded {len(df)} valid resumes")
    print(f"Categories: {df['Label'].nunique()} unique job categories")
    
    # Extract skills from resumes
    print("Extracting skills from resumes...")
    df['skills'] = df['Resume'].apply(extract_skills)
    df['skills_str'] = df['skills'].apply(lambda x: ','.join(x))
    
    # Create skill extraction dataset
    skill_df = df[['Resume', 'skills_str']].copy()
    skill_df.columns = ['text', 'skills']
    skill_df = skill_df[skill_df['skills'].str.len() > 0]
    
    # Create resume quality dataset (use category as proxy for quality)
    # Assign quality scores based on resume length and skill count
    df['quality_score'] = df.apply(lambda row: min(100, max(0, 
        (len(str(row['Resume'])) / 50) + (len(row['skills']) * 5)
    )), axis=1)
    
    resume_df = df[['Resume', 'quality_score']].copy()
    resume_df.columns = ['text', 'quality_score']
    
    print(f"✓ Resume skill dataset: {len(skill_df)} samples")
    print(f"✓ Resume quality dataset: {len(resume_df)} samples")
    
    return resume_df, skill_df


def process_skill_matcher():
    """Process skill matcher datasets."""
    print("\n" + "="*70)
    print("PROCESSING SKILL MATCHER DATASET")
    print("="*70)
    
    # Load both skill files
    resume_path = 'data/training/kaggle_skills/Resume.csv'
    training_path = 'data/training/kaggle_skills/training_data.csv'
    
    df1 = pd.read_csv(resume_path)
    df2 = pd.read_csv(training_path)
    
    print(f"Resume.csv: {len(df1)} rows, columns: {df1.columns.tolist()}")
    print(f"training_data.csv: {len(df2)} rows, columns: {df2.columns.tolist()}")
    
    # Extract skills from both datasets
    all_texts = []
    all_skills = []
    
    # Process Resume.csv if it has text columns
    for col in df1.columns:
        if df1[col].dtype == 'object':
            texts = df1[col].dropna().astype(str)
            for text in texts:
                if len(text) > 50:
                    skills = extract_skills(text)
                    if skills:
                        all_texts.append(text)
                        all_skills.append(','.join(skills))
    
    # Process training_data.csv
    for col in df2.columns:
        if df2[col].dtype == 'object':
            texts = df2[col].dropna().astype(str)
            for text in texts:
                if len(text) > 50:
                    skills = extract_skills(text)
                    if skills:
                        all_texts.append(text)
                        all_skills.append(','.join(skills))
    
    skill_df = pd.DataFrame({
        'text': all_texts,
        'skills': all_skills
    })
    
    print(f"✓ Combined skill matcher dataset: {len(skill_df)} samples")
    
    return skill_df


def main():
    print("="*70)
    print("JOBSHIELDAI - COMPREHENSIVE DATASET PROCESSING")
    print("="*70)
    
    output_dir = 'data/training'
    
    # Process all datasets
    fraud_df, bias_df, job_skill_df = process_job_postings()
    resume_df, resume_skill_df = process_resumes()
    matcher_skill_df = process_skill_matcher()
    
    # Combine skill datasets
    print("\n" + "="*70)
    print("COMBINING SKILL DATASETS")
    print("="*70)
    
    combined_skill_df = pd.concat([
        job_skill_df,
        resume_skill_df,
        matcher_skill_df
    ], ignore_index=True)
    
    # Remove duplicates
    combined_skill_df = combined_skill_df.drop_duplicates(subset=['text'])
    
    print(f"✓ Total skill samples: {len(combined_skill_df)}")
    
    # Save all datasets
    print("\n" + "="*70)
    print("SAVING DATASETS")
    print("="*70)
    
    fraud_df.to_csv(f'{output_dir}/fraud_data.csv', index=False)
    print(f"✓ Saved fraud_data.csv ({len(fraud_df)} samples)")
    
    bias_df.to_csv(f'{output_dir}/bias_data.csv', index=False)
    print(f"✓ Saved bias_data.csv ({len(bias_df)} samples)")
    
    combined_skill_df.to_csv(f'{output_dir}/skill_data.csv', index=False)
    print(f"✓ Saved skill_data.csv ({len(combined_skill_df)} samples)")
    
    resume_df.to_csv(f'{output_dir}/resume_data.csv', index=False)
    print(f"✓ Saved resume_data.csv ({len(resume_df)} samples)")
    
    print("\n" + "="*70)
    print("SUCCESS! ALL DATASETS PROCESSED")
    print("="*70)
    print(f"Fraud detection:  {len(fraud_df):,} samples")
    print(f"Bias detection:   {len(bias_df):,} samples")
    print(f"Skill extraction: {len(combined_skill_df):,} samples")
    print(f"Resume scoring:   {len(resume_df):,} samples")
    print("="*70)


if __name__ == '__main__':
    main()
