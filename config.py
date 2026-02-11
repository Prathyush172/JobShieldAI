"""
JobShieldAI Configuration
Central configuration for the application
"""

# Application Settings
APP_TITLE = "JobShieldAI"
APP_ICON = "🛡️"
APP_DESCRIPTION = "AI-Powered Job Posting Fraud & Bias Detection"

# Model Thresholds
FRAUD_RISK_THRESHOLDS = {
    'low': 30,
    'medium': 60,
    'high': 80
}

BIAS_SEVERITY_THRESHOLDS = {
    'low': 25,
    'medium': 50,
    'high': 75
}

# Fraud Detection Red Flags
FRAUD_KEYWORDS = [
    'wire transfer', 'western union', 'moneygram', 'bitcoin', 'cryptocurrency',
    'registration fee', 'processing fee', 'training fee', 'startup fee',
    'work from home', 'make money fast', 'no experience required',
    'guaranteed income', 'easy money', 'limited time offer',
    'act now', 'urgent', 'immediate start', 'too good to be true',
    'send money', 'cash advance', 'mystery shopper', 'envelope stuffing'
]

SUSPICIOUS_PATTERNS = {
    'unrealistic_salary': r'\$\d{4,},?\d*\s*(per|/)\s*(week|day|hour)',
    'vague_company': r'(leading|top|premier|growing)\s+company',
    'personal_email': r'@(gmail|yahoo|hotmail|outlook|aol)\.',
    'excessive_exclamation': r'!{2,}',
    'all_caps': r'\b[A-Z]{4,}\b'
}

# Bias Detection Patterns
BIAS_PATTERNS = {
    'age': {
        'keywords': ['young', 'energetic', 'recent graduate', 'digital native', 'mature', 'experienced professional'],
        'patterns': [r'\byoung\b', r'\benergetic\b', r'\brecent grad', r'\bdigital native', r'\bmature\b']
    },
    'gender': {
        'keywords': ['he/she', 'his/her', 'rockstar', 'ninja', 'guru', 'dominant', 'aggressive'],
        'patterns': [r'\bhe/she\b', r'\bhis/her\b', r'\brockstar\b', r'\bninja\b', r'\bguru\b']
    },
    'racial': {
        'keywords': ['native speaker', 'cultural fit', 'traditional values'],
        'patterns': [r'\bnative speaker\b', r'\bcultural fit\b']
    },
    'disability': {
        'keywords': ['able-bodied', 'physically fit', 'perfect vision', 'must be able to stand'],
        'patterns': [r'\bable-bodied\b', r'\bphysically fit\b', r'\bperfect vision\b']
    }
}

# Skill Categories
SKILL_CATEGORIES = {
    'programming': ['python', 'java', 'javascript', 'c++', 'c#', 'ruby', 'php', 'swift', 'kotlin', 'go', 'rust'],
    'web': ['html', 'css', 'react', 'angular', 'vue', 'node.js', 'django', 'flask', 'express'],
    'data': ['sql', 'nosql', 'mongodb', 'postgresql', 'mysql', 'redis', 'elasticsearch'],
    'ml_ai': ['machine learning', 'deep learning', 'tensorflow', 'pytorch', 'scikit-learn', 'nlp', 'computer vision'],
    'cloud': ['aws', 'azure', 'gcp', 'docker', 'kubernetes', 'terraform', 'jenkins'],
    'soft_skills': ['communication', 'leadership', 'teamwork', 'problem solving', 'critical thinking', 'time management']
}

# UI Color Scheme
COLORS = {
    'primary': '#6366f1',
    'secondary': '#8b5cf6',
    'success': '#10b981',
    'warning': '#f59e0b',
    'danger': '#ef4444',
    'info': '#3b82f6',
    'background': '#0f172a',
    'surface': '#1e293b',
    'text': '#f1f5f9'
}

# Chart Colors
CHART_COLORS = {
    'fraud_low': '#10b981',
    'fraud_medium': '#f59e0b',
    'fraud_high': '#ef4444',
    'bias_categories': ['#6366f1', '#8b5cf6', '#ec4899', '#f59e0b', '#10b981']
}
