"""
JobShieldAI - Main Application
AI-Powered Job Posting Fraud & Bias Detection
"""

import streamlit as st
from config import APP_TITLE, APP_ICON, APP_DESCRIPTION
from components.styles import get_base_styles, GRADIENTS, COLORS
from components.theme_manager import get_current_colors, render_theme_toggle
from utils.auth import init_session_state, require_auth, get_current_user, logout

# Page configuration
st.set_page_config(
    page_title=APP_TITLE,
    page_icon=APP_ICON,
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize session state
init_session_state()

# Require authentication
require_auth()

# Apply base styles
st.markdown(get_base_styles(), unsafe_allow_html=True)

# Get current theme colors
colors = get_current_colors()

# Theme toggle and user info in header
col1, col2 = st.columns([5, 1])
with col1:
    pass  # Empty for spacing
with col2:
    render_theme_toggle()

# User profile in sidebar
user = get_current_user()
with st.sidebar:
    st.markdown(f"""
    <div class="glass-card" style="text-align: center; padding: 1.5rem;">
        <div style="font-size: 3rem; margin-bottom: 0.5rem;">👤</div>
        <h3 style="margin: 0; font-size: 1.2rem; color: {colors['text_primary']};">{user.get('name', 'User')}</h3>
        <p style="margin: 0.25rem 0 0 0; font-size: 0.85rem; color: {colors['text_secondary']};">{user.get('email', '')}</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    if st.button("🚪 Logout", use_container_width=True):
        logout()
        st.switch_page("Login.py")

# Hero Section with Animation
st.markdown(f"""
<div style="text-align: center; padding: 3rem 0 2rem 0;">
    <h1 class="hero-title">
        <span style="font-size: 4.5rem;">{APP_ICON}</span><br>
        <span class="gradient-text">{APP_TITLE}</span>
    </h1>
    <p class="hero-subtitle" style="color: {colors['text_on_gradient']}; text-shadow: 0 2px 10px rgba(0,0,0,0.2);">
        {APP_DESCRIPTION}
    </p>
</div>
""", unsafe_allow_html=True)

# Feature Cards
st.markdown("<br>", unsafe_allow_html=True)
col1, col2, col3, col4 = st.columns(4, gap="large")

with col1:
    st.markdown(f"""
    <div class="feature-card">
        <span class="feature-icon">🔍</span>
        <h3 style="font-size: 1.5rem; font-weight: 700; color: {colors['text_primary']}; margin-bottom: 1rem;">Fraud Detection</h3>
        <p style="color: {colors['text_secondary']}; line-height: 1.7; font-size: 1rem;">
            Advanced AI analyzes job postings to identify scams, phishing attempts, and fraudulent schemes with high accuracy.
        </p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class="feature-card">
        <span class="feature-icon">⚖️</span>
        <h3 style="font-size: 1.5rem; font-weight: 700; color: {colors['text_primary']}; margin-bottom: 1rem;">Bias Analysis</h3>
        <p style="color: {colors['text_secondary']}; line-height: 1.7; font-size: 1rem;">
            Detect discriminatory language and ensure job descriptions are inclusive and compliant with equal opportunity laws.
        </p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
    <div class="feature-card">
        <span class="feature-icon">🎯</span>
        <h3 style="font-size: 1.5rem; font-weight: 700; color: {colors['text_primary']}; margin-bottom: 1rem;">Skill Matching</h3>
        <p style="color: {colors['text_secondary']}; line-height: 1.7; font-size: 1rem;">
            Intelligent matching between your skills and job requirements, with personalized gap analysis and recommendations.
        </p>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown(f"""
    <div class="feature-card">
        <span class="feature-icon">📄</span>
        <h3 style="font-size: 1.5rem; font-weight: 700; color: {colors['text_primary']}; margin-bottom: 1rem;">Resume Analysis</h3>
        <p style="color: {colors['text_secondary']}; line-height: 1.7; font-size: 1rem;">
            Comprehensive resume evaluation with ATS compatibility checks and actionable improvement suggestions.
        </p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br><br>", unsafe_allow_html=True)

# Getting Started Section
st.markdown(f"""
<div class="glass-card" style="animation: fadeInUp 1.2s ease-out;">
    <h2 style="font-size: 2.5rem; font-weight: 800; margin-bottom: 1.5rem;">
        <span class="gradient-text">🚀 Getting Started</span>
    </h2>
    <div style="font-size: 1.1rem; line-height: 1.8; color: {colors['text_primary']};">
        <p style="margin-bottom: 1rem;">Welcome to JobShieldAI, {user.get('name', 'User')}! Protect yourself from job scams and find the perfect opportunities:</p>
        <div style="display: grid; grid-template-columns: repeat(2, 1fr); gap: 1.5rem; margin-top: 1.5rem;">
            <div style="background: {colors['input_bg']}; padding: 1.5rem; border-radius: 12px; border-left: 4px solid #6366f1;">
                <strong style="color: #6366f1; font-size: 1.2rem;">📊 Job Analyzer</strong>
                <p style="margin-top: 0.5rem; color: {colors['text_secondary']};">Analyze job postings for fraud and bias indicators</p>
            </div>
            <div style="background: {colors['input_bg']}; padding: 1.5rem; border-radius: 12px; border-left: 4px solid #8b5cf6;">
                <strong style="color: #8b5cf6; font-size: 1.2rem;">📝 Resume Analyzer</strong>
                <p style="margin-top: 0.5rem; color: {colors['text_secondary']};">Get detailed feedback on your resume quality</p>
            </div>
            <div style="background: {colors['input_bg']}; padding: 1.5rem; border-radius: 12px; border-left: 4px solid #06b6d4;">
                <strong style="color: #06b6d4; font-size: 1.2rem;">🔄 Skill Matcher</strong>
                <p style="margin-top: 0.5rem; color: {colors['text_secondary']};">Compare your skills with job requirements</p>
            </div>
            <div style="background: {colors['input_bg']}; padding: 1.5rem; border-radius: 12px; border-left: 4px solid #10b981;">
                <strong style="color: #10b981; font-size: 1.2rem;">✨ ML-Powered</strong>
                <p style="margin-top: 0.5rem; color: {colors['text_secondary']};">Advanced machine learning for accurate results</p>
            </div>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# Statistics Section
st.markdown(f"""
<div class="glass-card" style="animation: fadeInUp 1.4s ease-out;">
    <h2 style="font-size: 2.5rem; font-weight: 800; margin-bottom: 2rem; text-align: center;">
        <span class="gradient-text">📈 Why JobShieldAI?</span>
    </h2>
</div>
""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

col1, col2, col3 = st.columns(3, gap="large")

with col1:
    st.markdown("""
    <div class="stat-card pulse">
        <div class="stat-number">14%</div>
        <div class="stat-label">of job postings are fraudulent</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="stat-card pulse" style="animation-delay: 0.2s;">
        <div class="stat-number">$2B</div>
        <div class="stat-label">lost to job scams annually</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="stat-card pulse" style="animation-delay: 0.4s;">
        <div class="stat-number">63%</div>
        <div class="stat-label">of job ads contain biased language</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br><br>", unsafe_allow_html=True)

# How It Works
st.markdown(f"""
<div class="glass-card" style="animation: fadeInUp 1.6s ease-out;">
    <h2 style="font-size: 2.5rem; font-weight: 800; margin-bottom: 2rem; text-align: center;">
        <span class="gradient-text">🔬 How It Works</span>
    </h2>
    <div style="display: grid; grid-template-columns: repeat(2, 1fr); gap: 2rem;">
        <div>
            <h3 style="color: #6366f1; font-size: 1.5rem; font-weight: 700; margin-bottom: 1rem;">🤖 Machine Learning Models</h3>
            <ul style="color: {colors['text_primary']}; line-height: 1.8; font-size: 1.05rem;">
                <li>Trained on thousands of job postings</li>
                <li>Random Forest & XGBoost classifiers</li>
                <li>85%+ accuracy on fraud detection</li>
                <li>Continuous learning and improvement</li>
                <li>Ensemble approach for best results</li>
            </ul>
        </div>
        <div>
            <h3 style="color: #8b5cf6; font-size: 1.5rem; font-weight: 700; margin-bottom: 1rem;">🎯 Advanced Analysis</h3>
            <ul style="color: {colors['text_primary']}; line-height: 1.8; font-size: 1.05rem;">
                <li>NLP-based bias detection</li>
                <li>Context-aware pattern matching</li>
                <li>Semantic skill extraction</li>
                <li>ATS compatibility scoring</li>
                <li>Real-time recommendations</li>
            </ul>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# Footer
st.markdown("<br><br>", unsafe_allow_html=True)
st.markdown(f"""
<div style="text-align: center; color: {colors['text_on_gradient']}; padding: 2rem; text-shadow: 0 2px 10px rgba(0,0,0,0.3);">
    <p style="font-size: 1.1rem; font-weight: 500;">
        Made with ❤️ by JobShieldAI | Protecting job seekers with AI
    </p>
    <p style="font-size: 0.9rem; opacity: 0.9; margin-top: 0.5rem;">
        Powered by Machine Learning • Privacy-First • Open Source
    </p>
</div>
""", unsafe_allow_html=True)
