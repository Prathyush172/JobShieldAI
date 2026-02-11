"""
Job Analyzer Page
Analyze job postings for fraud and bias with ML-powered detection
"""

import streamlit as st
from models.fraud_detector import FraudDetector
from models.bias_detector import BiasDetector
from models.skill_matcher import SkillMatcher
from components.visualizations import create_risk_gauge, create_bias_breakdown
from components.styles import get_base_styles, get_metric_card_html, get_risk_badge_html, COLORS
from components.theme_manager import get_current_colors, render_theme_toggle
from utils.auth import init_session_state, require_auth
import plotly.graph_objects as go

st.set_page_config(page_title="Job Analyzer", page_icon="🔍", layout="wide")

# Initialize session state and require authentication
init_session_state()
require_auth()

# Apply base styles
st.markdown(get_base_styles(), unsafe_allow_html=True)

# Get current theme colors
colors = get_current_colors()

# Theme toggle
render_theme_toggle()

# Header
st.markdown(f"""
<div style="text-align: center; padding: 2rem 0 1rem 0;">
    <h1 style="font-size: 3.5rem; font-weight: 900;">
        <span class="gradient-text">🔍 Job Posting Analyzer</span>
    </h1>
    <p style="font-size: 1.3rem; color: {colors['text_on_gradient']}; text-shadow: 0 2px 10px rgba(0,0,0,0.2);">
        Analyze job postings for fraud indicators and discriminatory bias
    </p>
</div>
""", unsafe_allow_html=True)

# Initialize models
@st.cache_resource
def load_models():
    return FraudDetector(), BiasDetector(), SkillMatcher()

fraud_detector, bias_detector, skill_matcher = load_models()

# Input section
st.markdown('<div class="glass-card">', unsafe_allow_html=True)
st.subheader("📝 Enter Job Posting")

job_posting = st.text_area(
    "Paste the job posting text here:",
    height=300,
    placeholder="Paste the complete job posting including title, description, requirements, and any other details..."
)

col1, col2 = st.columns([1, 4])
with col1:
    analyze_button = st.button("🔍 Analyze", type="primary", use_container_width=True)

st.markdown('</div>', unsafe_allow_html=True)

# Analysis section
if analyze_button and job_posting:
    with st.spinner("🔄 Analyzing job posting with AI..."):
        # Run fraud detection
        fraud_results = fraud_detector.analyze(job_posting)
        
        # Run bias detection
        bias_results = bias_detector.analyze(job_posting)
        
        # Extract skills
        skill_analysis = skill_matcher.analyze_job_requirements(job_posting)
    
    # Display results
    st.markdown("<br>", unsafe_allow_html=True)
    
    # ML Status Badge
    if fraud_results.get('ml_enabled') or bias_results.get('ml_enabled'):
        st.markdown("""
        <div style="text-align: center; margin-bottom: 1rem;">
            <span style="background: linear-gradient(135deg, #10b981 0%, #059669 100%); color: white; padding: 0.5rem 1.5rem; border-radius: 20px; font-weight: 600; font-size: 0.9rem;">
                🤖 ML-POWERED ANALYSIS
            </span>
        </div>
        """, unsafe_allow_html=True)
    
    # Overview cards
    col1, col2, col3 = st.columns(3, gap="large")
    
    with col1:
        fraud_emoji = {
            'minimal': '✅',
            'low': '⚠️',
            'medium': '⚠️',
            'high': '🚨'
        }
        emoji = fraud_emoji.get(fraud_results['risk_level'], '⚠️')
        st.markdown(get_metric_card_html(
            "Fraud Risk",
            f"{fraud_results['risk_score']}/100",
            f"{emoji} {fraud_results['risk_level'].upper()}",
            "🔍"
        ), unsafe_allow_html=True)
    
    with col2:
        bias_emoji = {
            'none': '✅',
            'low': '⚠️',
            'medium': '⚠️',
            'high': '🚨'
        }
        emoji = bias_emoji.get(bias_results['severity_level'], '⚠️')
        st.markdown(get_metric_card_html(
            "Bias Severity",
            f"{bias_results['bias_score']}/100",
            f"{emoji} {bias_results['severity_level'].upper()}",
            "⚖️"
        ), unsafe_allow_html=True)
    
    with col3:
        st.markdown(get_metric_card_html(
            "Skills Required",
            skill_analysis['total_skills'],
            "skills detected",
            "🎯"
        ), unsafe_allow_html=True)
    
    # Fraud Analysis Section
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.subheader("🚨 Fraud Detection Analysis")
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        # Risk gauge
        fig = create_risk_gauge(fraud_results['risk_score'], "Fraud Risk Score")
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.markdown("### Summary")
        st.info(fraud_results['explanation'])
        
        if fraud_results['is_suspicious']:
            st.warning("⚠️ **Caution Advised**: This posting shows signs of potential fraud.")
        else:
            st.success("✅ **Looks Safe**: No major fraud indicators detected.")
    
    # Red flags
    if fraud_results['red_flags']:
        st.markdown("### 🚩 Red Flags Detected")
        for flag in fraud_results['red_flags']:
            severity_colors = {
                'high': ('#ef4444', 'rgba(239, 68, 68, 0.1)'),
                'medium': ('#f59e0b', 'rgba(245, 158, 11, 0.1)'),
                'low': ('#10b981', 'rgba(16, 185, 129, 0.1)')
            }
            color, bg = severity_colors.get(flag['severity'], ('#6b7280', 'rgba(107, 114, 128, 0.1)'))
            severity_emoji = {'high': '🔴', 'medium': '🟡', 'low': '🟢'}
            
            st.markdown(f"""
            <div style="background: {bg}; border-left: 4px solid {color}; padding: 1.25rem; margin: 0.75rem 0; border-radius: 10px;">
                <strong style="font-size: 1.1rem;">{severity_emoji.get(flag['severity'], '⚪')} {flag['type']}</strong> 
                <span style="color: #6b7280; margin-left: 0.5rem;">({flag['severity']} severity)</span>
                <p style="margin-top: 0.75rem; color: #374151; line-height: 1.6;">{flag['details']}</p>
            </div>
            """, unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Bias Analysis Section
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.subheader("⚖️ Bias Detection Analysis")
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        # Bias breakdown chart
        fig = create_bias_breakdown(bias_results['bias_findings'])
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.markdown("### Summary")
        st.info(bias_results['summary'])
    
    # Recommendations
    if bias_results['recommendations']:
        st.markdown("### 💡 Recommendations for Inclusive Language")
        for rec in bias_results['recommendations']:
            severity_colors = {
                'high': '#ef4444',
                'medium': '#f59e0b',
                'low': '#10b981'
            }
            color = severity_colors.get(rec['severity'], '#6366f1')
            
            st.markdown(f"""
            <div style="background: rgba(99, 102, 241, 0.05); border-left: 4px solid {color}; padding: 1.25rem; margin: 0.75rem 0; border-radius: 10px;">
                <strong style="font-size: 1.1rem;">📌 {rec['title']}</strong>
                <p style="margin-top: 0.75rem; color: #374151; line-height: 1.6;">{rec['suggestion']}</p>
                <details style="margin-top: 0.75rem;">
                    <summary style="cursor: pointer; color: #6366f1; font-weight: 600;">View examples</summary>
                    <ul style="margin-top: 0.75rem; color: #374151;">
                        {''.join([f'<li style="margin: 0.5rem 0;">{ex}</li>' for ex in rec['examples']])}
                    </ul>
                </details>
            </div>
            """, unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Skills Section
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.subheader("🎯 Required Skills")
    
    if skill_analysis['total_skills'] > 0:
        for category, skills in skill_analysis['skills_by_category'].items():
            if skills:
                st.markdown(f"""
                <div style="margin-bottom: 1.5rem;">
                    <strong style="color: {COLORS['primary']}; font-size: 1.2rem;">{category.replace('_', ' ').title()}</strong>
                    <div style="margin-top: 0.75rem;">
                        {''.join([f'<span style="display: inline-block; background: rgba(99, 102, 241, 0.1); color: #4f46e5; padding: 0.5rem 1rem; border-radius: 20px; margin: 0.25rem; font-weight: 500;">{skill}</span>' for skill in skills])}
                    </div>
                </div>
                """, unsafe_allow_html=True)
    else:
        st.info("No specific skills detected in this posting.")
    
    st.markdown('</div>', unsafe_allow_html=True)

elif analyze_button:
    st.warning("⚠️ Please enter a job posting to analyze.")

# Example section
with st.expander("📚 See Example Job Posting"):
    st.markdown("""
    **Software Engineer - Remote**
    
    We are a leading technology company looking for a talented software engineer to join our team!
    
    **Requirements:**
    - 3+ years of experience with Python and JavaScript
    - Strong knowledge of React and Node.js
    - Experience with SQL databases
    - Excellent communication skills
    
    **Responsibilities:**
    - Develop and maintain web applications
    - Collaborate with cross-functional teams
    - Write clean, maintainable code
    
    **Benefits:**
    - Competitive salary ($80,000 - $120,000)
    - Health insurance
    - Remote work options
    - Professional development opportunities
    
    To apply, send your resume to careers@techcompany.com
    """)
