"""
Model Trainer
Trains ML models for fraud detection, bias detection, and skill extraction
"""

import os
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, classification_report
import xgboost as xgb
import joblib
from tqdm import tqdm


class ModelTrainer:
    """Train and evaluate ML models"""
    
    def __init__(self, data_dir: str = 'data/training', model_dir: str = 'models/trained'):
        self.data_dir = data_dir
        self.model_dir = model_dir
        os.makedirs(model_dir, exist_ok=True)
        
        self.vectorizer = TfidfVectorizer(
            max_features=5000,
            ngram_range=(1, 3),
            min_df=2,
            max_df=0.8
        )
    
    def train_fraud_detector(self):
        """Train fraud detection model"""
        print("\n" + "="*60)
        print("TRAINING FRAUD DETECTION MODEL")
        print("="*60)
        
        # Load data
        data = pd.read_csv(f'{self.data_dir}/fraud_data.csv')
        print(f"Loaded {len(data)} samples")
        print(f"Fraud: {data['is_fraud'].sum()}, Legitimate: {(~data['is_fraud'].astype(bool)).sum()}")
        
        # Prepare features
        X = self.vectorizer.fit_transform(data['text'])
        y = data['is_fraud']
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42, stratify=y
        )
        
        # Train multiple models and select best
        models = {
            'Random Forest': RandomForestClassifier(
                n_estimators=200,
                max_depth=20,
                min_samples_split=5,
                random_state=42,
                n_jobs=-1
            ),
            'XGBoost': xgb.XGBClassifier(
                n_estimators=200,
                max_depth=10,
                learning_rate=0.1,
                random_state=42,
                n_jobs=-1
            ),
            'Gradient Boosting': GradientBoostingClassifier(
                n_estimators=200,
                max_depth=10,
                learning_rate=0.1,
                random_state=42
            )
        }
        
        best_model = None
        best_score = 0
        best_name = ""
        
        for name, model in models.items():
            print(f"\nTraining {name}...")
            model.fit(X_train, y_train)
            
            # Evaluate
            y_pred = model.predict(X_test)
            accuracy = accuracy_score(y_test, y_pred)
            precision = precision_score(y_test, y_pred)
            recall = recall_score(y_test, y_pred)
            f1 = f1_score(y_test, y_pred)
            
            print(f"Accuracy:  {accuracy:.4f}")
            print(f"Precision: {precision:.4f}")
            print(f"Recall:    {recall:.4f}")
            print(f"F1 Score:  {f1:.4f}")
            
            if accuracy > best_score:
                best_score = accuracy
                best_model = model
                best_name = name
        
        print(f"\n[OK] Best model: {best_name} with accuracy {best_score:.4f}")
        
        # Save model and vectorizer
        joblib.dump(best_model, f'{self.model_dir}/fraud_detector.pkl')
        joblib.dump(self.vectorizer, f'{self.model_dir}/fraud_vectorizer.pkl')
        print(f"[OK] Saved to {self.model_dir}/")
        
        return best_model, best_score
    
    def train_bias_detector(self):
        """Train bias detection model"""
        print("\n" + "="*60)
        print("TRAINING BIAS DETECTION MODEL")
        print("="*60)
        
        # Load data
        data = pd.read_csv(f'{self.data_dir}/bias_data.csv')
        print(f"Loaded {len(data)} samples")
        print(f"Biased: {data['has_bias'].sum()}, Inclusive: {(~data['has_bias'].astype(bool)).sum()}")
        
        # Prepare features
        vectorizer = TfidfVectorizer(
            max_features=3000,
            ngram_range=(1, 2),
            min_df=2
        )
        X = vectorizer.fit_transform(data['text'])
        y = data['has_bias']
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42, stratify=y
        )
        
        # Train model
        print("\nTraining Random Forest classifier...")
        model = RandomForestClassifier(
            n_estimators=200,
            max_depth=15,
            min_samples_split=5,
            random_state=42,
            n_jobs=-1
        )
        model.fit(X_train, y_train)
        
        # Evaluate
        y_pred = model.predict(X_test)
        accuracy = accuracy_score(y_test, y_pred)
        precision = precision_score(y_test, y_pred)
        recall = recall_score(y_test, y_pred)
        f1 = f1_score(y_test, y_pred)
        
        print(f"\nAccuracy:  {accuracy:.4f}")
        print(f"Precision: {precision:.4f}")
        print(f"Recall:    {recall:.4f}")
        print(f"F1 Score:  {f1:.4f}")
        
        # Save model and vectorizer
        joblib.dump(model, f'{self.model_dir}/bias_detector.pkl')
        joblib.dump(vectorizer, f'{self.model_dir}/bias_vectorizer.pkl')
        print(f"[OK] Saved to {self.model_dir}/")
        
        return model, accuracy
    
    def train_resume_scorer(self):
        """Train resume quality scoring model"""
        print("\n" + "="*60)
        print("TRAINING RESUME QUALITY SCORER")
        print("="*60)
        
        # Generate synthetic resume data
        print("Generating synthetic resume data...")
        resume_data = self._generate_resume_training_data(n_samples=1000)
        
        # Prepare features
        vectorizer = TfidfVectorizer(
            max_features=2000,
            ngram_range=(1, 2)
        )
        X = vectorizer.fit_transform(resume_data['text'])
        y = resume_data['quality_score']
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42
        )
        
        # Train regressor
        from sklearn.ensemble import RandomForestRegressor
        print("\nTraining Random Forest regressor...")
        model = RandomForestRegressor(
            n_estimators=200,
            max_depth=20,
            random_state=42,
            n_jobs=-1
        )
        model.fit(X_train, y_train)
        
        # Evaluate
        from sklearn.metrics import mean_absolute_error, r2_score
        y_pred = model.predict(X_test)
        mae = mean_absolute_error(y_test, y_pred)
        r2 = r2_score(y_test, y_pred)
        
        print(f"\nMean Absolute Error: {mae:.2f}")
        print(f"R² Score: {r2:.4f}")
        
        # Save model and vectorizer
        joblib.dump(model, f'{self.model_dir}/resume_scorer.pkl')
        joblib.dump(vectorizer, f'{self.model_dir}/resume_vectorizer.pkl')
        print(f"[OK] Saved to {self.model_dir}/")
        
        return model, r2
    
    def _generate_resume_training_data(self, n_samples: int = 1000) -> pd.DataFrame:
        """Generate synthetic resume data for training"""
        import random
        
        data = []
        sections = ['contact', 'summary', 'experience', 'education', 'skills', 'projects']
        
        for i in range(n_samples):
            # Random quality factors
            num_sections = random.randint(3, 6)
            word_count = random.randint(200, 1500)
            has_bullet_points = random.random() > 0.3
            has_dates = random.random() > 0.2
            
            # Generate resume text
            text = "Resume\n\n"
            selected_sections = random.sample(sections, k=num_sections)
            
            for section in selected_sections:
                text += f"{section.upper()}\n"
                if has_bullet_points:
                    text += "• " + " ".join(["skill"] * random.randint(3, 8)) + "\n"
                else:
                    text += " ".join(["experience"] * random.randint(5, 15)) + "\n"
                
                if has_dates and section in ['experience', 'education']:
                    text += f"2020-{random.randint(2021, 2024)}\n"
            
            # Calculate quality score based on factors
            score = 0
            score += (num_sections / 6) * 40  # Completeness
            score += min(20, (word_count / 1000) * 20)  # Length
            score += 15 if has_bullet_points else 0  # Formatting
            score += 10 if has_dates else 0  # Timeline
            score += random.randint(0, 15)  # Random variation
            
            data.append({
                'text': text,
                'quality_score': min(100, score)
            })
        
        return pd.DataFrame(data)
    
    def train_all(self):
        """Train all models"""
        print("\n[STARTING] MODEL TRAINING PIPELINE")
        print("="*60)
        
        results = {}
        
        # Train fraud detector
        try:
            model, score = self.train_fraud_detector()
            results['fraud_detector'] = {'accuracy': score, 'status': 'success'}
        except Exception as e:
            print(f"❌ Error training fraud detector: {e}")
            results['fraud_detector'] = {'status': 'failed', 'error': str(e)}
        
        # Train bias detector
        try:
            model, score = self.train_bias_detector()
            results['bias_detector'] = {'accuracy': score, 'status': 'success'}
        except Exception as e:
            print(f"❌ Error training bias detector: {e}")
            results['bias_detector'] = {'status': 'failed', 'error': str(e)}
        
        # Train resume scorer
        try:
            model, score = self.train_resume_scorer()
            results['resume_scorer'] = {'r2_score': score, 'status': 'success'}
        except Exception as e:
            print(f"❌ Error training resume scorer: {e}")
            results['resume_scorer'] = {'status': 'failed', 'error': str(e)}
        
        # Print summary
        print("\n" + "="*60)
        print("TRAINING SUMMARY")
        print("="*60)
        for model_name, result in results.items():
            if result['status'] == 'success':
                metric = result.get('accuracy') or result.get('r2_score')
                print(f"[OK] {model_name}: {metric:.4f}")
            else:
                print(f"[ERROR] {model_name}: {result.get('error', 'Unknown error')}")
        
        print("\n[SUCCESS] Training pipeline completed!")
        return results


if __name__ == '__main__':
    import sys
    
    # Generate training data first
    print("Step 1: Generating training data...")
    from utils.training_data_generator import TrainingDataGenerator
    generator = TrainingDataGenerator()
    generator.save_datasets()
    
    # Train models
    print("\nStep 2: Training models...")
    trainer = ModelTrainer()
    
    if len(sys.argv) > 1 and sys.argv[1] == '--train-all':
        trainer.train_all()
    else:
        print("\nUsage: python model_trainer.py --train-all")
        print("This will train all models (fraud, bias, resume)")
