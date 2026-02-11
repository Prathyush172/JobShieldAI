"""
Training Data Generator
Generates synthetic training data for ML models
"""

import random
import pandas as pd
from typing import List, Dict, Tuple


class TrainingDataGenerator:
    """Generate synthetic training data for model training"""
    
    def __init__(self):
        self.fraud_keywords = [
            'urgent', 'immediate start', 'no experience needed', 'work from home',
            'earn money fast', 'guaranteed income', 'limited positions',
            'act now', 'wire transfer', 'western union', 'pay upfront',
            'processing fee', 'training fee', 'background check fee'
        ]
        
        self.legitimate_keywords = [
            'competitive salary', 'benefits package', 'career growth',
            'professional development', 'team collaboration', 'health insurance',
            'retirement plan', 'paid time off', 'equal opportunity employer'
        ]
        
        self.bias_keywords = {
            'age': ['young', 'energetic', 'recent graduate', 'digital native', 'mature'],
            'gender': ['he', 'she', 'his', 'her', 'rockstar', 'ninja', 'aggressive'],
            'racial': ['native speaker', 'cultural fit', 'traditional values'],
            'disability': ['able-bodied', 'physically fit', 'must be able to stand']
        }
        
        self.inclusive_keywords = [
            'motivated', 'enthusiastic', 'collaborative', 'innovative',
            'detail-oriented', 'results-driven', 'adaptable', 'proactive'
        ]
        
        self.skills = {
            'programming': ['Python', 'Java', 'JavaScript', 'C++', 'Ruby', 'Go', 'Rust'],
            'web': ['React', 'Angular', 'Vue.js', 'Node.js', 'Django', 'Flask', 'HTML', 'CSS'],
            'data': ['SQL', 'MongoDB', 'PostgreSQL', 'Pandas', 'NumPy', 'Data Analysis'],
            'ml': ['Machine Learning', 'TensorFlow', 'PyTorch', 'Scikit-learn', 'NLP'],
            'cloud': ['AWS', 'Azure', 'GCP', 'Docker', 'Kubernetes'],
            'soft': ['Communication', 'Leadership', 'Problem Solving', 'Teamwork']
        }
    
    def generate_fraud_data(self, n_samples: int = 1000) -> pd.DataFrame:
        """Generate fraud detection training data"""
        data = []
        
        for i in range(n_samples):
            is_fraud = random.random() > 0.5
            
            if is_fraud:
                # Generate fraudulent posting
                text = self._generate_fraudulent_posting()
                label = 1
            else:
                # Generate legitimate posting
                text = self._generate_legitimate_posting()
                label = 0
            
            data.append({
                'text': text,
                'is_fraud': label
            })
        
        return pd.DataFrame(data)
    
    def generate_bias_data(self, n_samples: int = 1000) -> pd.DataFrame:
        """Generate bias detection training data"""
        data = []
        
        for i in range(n_samples):
            has_bias = random.random() > 0.5
            
            if has_bias:
                # Generate biased posting
                text = self._generate_biased_posting()
                label = 1
                bias_type = random.choice(list(self.bias_keywords.keys()))
            else:
                # Generate inclusive posting
                text = self._generate_inclusive_posting()
                label = 0
                bias_type = 'none'
            
            data.append({
                'text': text,
                'has_bias': label,
                'bias_type': bias_type
            })
        
        return pd.DataFrame(data)
    
    def generate_skill_data(self, n_samples: int = 500) -> pd.DataFrame:
        """Generate skill extraction training data"""
        data = []
        
        for i in range(n_samples):
            text, skills = self._generate_job_with_skills()
            
            data.append({
                'text': text,
                'skills': ','.join(skills)
            })
        
        return pd.DataFrame(data)
    
    def _generate_fraudulent_posting(self) -> str:
        """Generate a fraudulent job posting"""
        templates = [
            f"URGENT! {random.choice(['Make money fast!', 'Earn $5000/week!', 'Work from home!'])} "
            f"{random.choice(['No experience needed!', 'Immediate start!', 'Limited positions available!'])} "
            f"Contact us at {random.choice(['gmail.com', 'yahoo.com', 'hotmail.com'])} "
            f"{random.choice(['Send $50 processing fee', 'Pay $100 training fee', 'Wire transfer required'])}",
            
            f"Amazing opportunity! {random.choice(['Guaranteed income!', 'Easy money!', 'Financial freedom!'])} "
            f"{random.choice(['Act now!', 'Dont miss out!', 'Limited time offer!'])} "
            f"Email: {random.choice(['quickcash', 'easymoney', 'workfromhome'])}@{random.choice(['gmail.com', 'yahoo.com'])}",
            
            f"Work from home! {random.choice(['No skills required!', 'Anyone can do this!', 'Simple tasks!'])} "
            f"Earn ${random.randint(3000, 10000)}/month! "
            f"{random.choice(['Pay small fee to start', 'Investment required', 'Send money for materials'])}"
        ]
        
        return random.choice(templates)
    
    def _generate_legitimate_posting(self) -> str:
        """Generate a legitimate job posting"""
        job_titles = ['Software Engineer', 'Data Analyst', 'Product Manager', 'Marketing Specialist', 'Sales Representative']
        companies = ['TechCorp', 'DataSolutions Inc', 'Innovation Labs', 'Global Systems', 'Future Technologies']
        
        title = random.choice(job_titles)
        company = random.choice(companies)
        
        skills_needed = random.sample(
            self.skills['programming'] + self.skills['web'] + self.skills['data'],
            k=random.randint(3, 6)
        )
        
        template = f"{title} at {company}\n\n"
        template += f"We are seeking a talented {title} to join our team.\n\n"
        template += f"Requirements:\n"
        template += f"- {random.randint(2, 5)}+ years of experience\n"
        template += f"- Proficiency in: {', '.join(skills_needed)}\n"
        template += f"- {random.choice(self.legitimate_keywords)}\n\n"
        template += f"Benefits:\n"
        template += f"- Competitive salary (${random.randint(60, 150)}k-${random.randint(80, 200)}k)\n"
        template += f"- Health insurance and retirement plan\n"
        template += f"- Professional development opportunities\n\n"
        template += f"Contact: careers@{company.lower().replace(' ', '')}.com"
        
        return template
    
    def _generate_biased_posting(self) -> str:
        """Generate a job posting with bias"""
        bias_type = random.choice(list(self.bias_keywords.keys()))
        bias_words = random.sample(self.bias_keywords[bias_type], k=random.randint(1, 2))
        
        templates = [
            f"Looking for a {' and '.join(bias_words)} professional to join our team. "
            f"Must be {random.choice(bias_words)} and ready to work hard.",
            
            f"We need a {bias_words[0]} team member who can contribute to our dynamic environment. "
            f"Ideal candidate is {random.choice(bias_words)}.",
            
            f"Seeking {bias_words[0]} individual for exciting opportunity. "
            f"Must be {random.choice(self.bias_keywords[bias_type])}."
        ]
        
        return random.choice(templates)
    
    def _generate_inclusive_posting(self) -> str:
        """Generate an inclusive job posting"""
        inclusive_words = random.sample(self.inclusive_keywords, k=random.randint(2, 4))
        
        template = f"We are looking for a {inclusive_words[0]} and {inclusive_words[1]} professional. "
        template += f"The ideal candidate is {', '.join(inclusive_words[2:])}. "
        template += "We are an equal opportunity employer committed to diversity and inclusion."
        
        return template
    
    def _generate_job_with_skills(self) -> Tuple[str, List[str]]:
        """Generate job posting with labeled skills"""
        selected_skills = []
        
        # Select skills from different categories
        for category, skill_list in self.skills.items():
            if random.random() > 0.5:
                selected_skills.extend(random.sample(skill_list, k=random.randint(1, 3)))
        
        text = f"We are looking for a candidate with experience in {', '.join(selected_skills[:3])}. "
        if len(selected_skills) > 3:
            text += f"Knowledge of {', '.join(selected_skills[3:])} is a plus. "
        text += f"Strong {random.choice(self.skills['soft'])} skills required."
        
        return text, selected_skills
    
    def save_datasets(self, output_dir: str = 'data/training'):
        """Generate and save all training datasets"""
        import os
        os.makedirs(output_dir, exist_ok=True)
        
        print("Generating fraud detection dataset...")
        fraud_data = self.generate_fraud_data(n_samples=2000)
        fraud_data.to_csv(f'{output_dir}/fraud_data.csv', index=False)
        print(f"[OK] Saved {len(fraud_data)} fraud samples")
        
        print("Generating bias detection dataset...")
        bias_data = self.generate_bias_data(n_samples=2000)
        bias_data.to_csv(f'{output_dir}/bias_data.csv', index=False)
        print(f"[OK] Saved {len(bias_data)} bias samples")
        
        print("Generating skill extraction dataset...")
        skill_data = self.generate_skill_data(n_samples=1000)
        skill_data.to_csv(f'{output_dir}/skill_data.csv', index=False)
        print(f"[OK] Saved {len(skill_data)} skill samples")
        
        print(f"\n[SUCCESS] All datasets saved to {output_dir}/")


if __name__ == '__main__':
    generator = TrainingDataGenerator()
    generator.save_datasets()
