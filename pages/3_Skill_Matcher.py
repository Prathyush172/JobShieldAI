"""
Skill Matcher Page
Match resume skills with job requirements using AI
"""

import streamlit as st
from models.skill_matcher import SkillMatcher
from components.visualizations import create_skill_match_radar, create_skill_distribution
from components.styles import get_base_styles, get_metric_card_html, COLORS
from components.theme_manager import get_current_colors, render_theme_toggle
from utils.auth import init_session_state, require_auth
import plotly.graph_objects as go

st.set_page_config(page_title="Skill Matcher", page_icon="🎯", layout="wide")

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
        <span class="gradient-text">🎯 Skill Matcher</span>
    </h1>
    <p style="font-size: 1.3rem; color: {colors['text_on_gradient']}; text-shadow: 0 2px 10px rgba(0,0,0,0.2);">
        Compare your skills with job requirements and identify gaps
    </p>
</div>
""", unsafe_allow_html=True)

# Initialize model
@st.cache_resource
def load_model():
    return SkillMatcher()

skill_matcher = load_model()

# Input section
st.markdown('<div class="glass-card">', unsafe_allow_html=True)
st.subheader("📝 Enter Job Posting and Resume")

col1, col2 = st.columns(2, gap="large")

with col1:
    st.markdown("**Job Posting**")
    job_posting = st.text_area(
        "Paste the job posting:",
        height=250,
        placeholder="Paste the job description with requirements...",
        key="job_posting"
    )

with col2:
    st.markdown("**Your Resume**")
    resume = st.text_area(
        "Paste your resume:",
        height=250,
        placeholder="Paste your resume with skills and experience...",
        key="resume"
    )

col1, col2 = st.columns([1, 4])
with col1:
    match_button = st.button("🔍 Match Skills", type="primary", use_container_width=True)

st.markdown('</div>', unsafe_allow_html=True)

# Analysis section
if match_button and job_posting and resume:
    with st.spinner("🔄 Analyzing skill match with AI..."):
        # Run skill matching
        results = skill_matcher.match_skills(job_posting, resume)
    
    # Display results
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Overview cards
    col1, col2, col3 = st.columns(3, gap="large")
    
    with col1:
        match_emoji = {
            'excellent': '🌟',
            'good': '✅',
            'fair': '⚠️',
            'poor': '❌',
            'very_poor': '❌'
        }
        emoji = match_emoji.get(results['match_level'], '📊')
        st.markdown(get_metric_card_html(
            "Match Score",
            f"{results['match_percentage']}%",
            f"{emoji} {results['match_level'].replace('_', ' ').title()}",
            "🎯"
        ), unsafe_allow_html=True)
    
    with col2:
        st.markdown(get_metric_card_html(
            "Matched Skills",
            len(results['matched_skills']),
            f"out of {results['job_skills_count']} required",
            "✅"
        ), unsafe_allow_html=True)
    
    with col3:
        st.markdown(get_metric_card_html(
            "Missing Skills",
            len(results['missing_skills']),
            "skills to develop",
            "📚"
        ), unsafe_allow_html=True)
    
    # Recommendation
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.subheader("💡 Recommendation")
    
    if results['match_level'] in ['excellent', 'good']:
        st.success(results['recommendation'])
    elif results['match_level'] == 'fair':
        st.warning(results['recommendation'])
    else:
        st.error(results['recommendation'])
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Category Breakdown
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.subheader("📊 Match by Category")
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        # Radar chart
        fig = create_skill_match_radar(results['category_matches'])
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.markdown("### Category Details")
        for category, data in results['category_matches'].items():
            if data['required'] > 0:
                percentage = data['percentage']
                color = '#10b981' if percentage >= 80 else '#f59e0b' if percentage >= 50 else '#ef4444'
                
                st.markdown(f"""
                <div style="background: #f9fafb; padding: 1rem; border-radius: 10px; margin-bottom: 0.75rem;">
                    <strong style="font-size: 1.1rem;">{category.replace('_', ' ').title()}</strong>
                    <p style="margin-top: 0.5rem; color: {COLORS['text_secondary']};">
                        {data['matched']}/{data['required']} matched ({data['percentage']:.0f}%)
                    </p>
                    <div class="progress-bar" style="margin-top: 0.5rem;">
                        <div class="progress-fill" style="width: {percentage}%; background: {color};"></div>
                    </div>
                </div>
                """, unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Matched Skills
    if results['matched_skills']:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.subheader("✅ Matched Skills")
        
        # Group by category
        matched_by_category = {}
        for skill in results['matched_skills']:
            category = skill['category']
            if category not in matched_by_category:
                matched_by_category[category] = []
            matched_by_category[category].append(skill['name'])
        
        for category, skills in matched_by_category.items():
            st.markdown(f"""
            <div style="margin-bottom: 1.5rem;">
                <strong style="color: {COLORS['primary']}; font-size: 1.2rem;">{category.replace('_', ' ').title()}</strong>
                <div style="margin-top: 0.75rem;">
                    {''.join([f'<span style="display: inline-block; background: rgba(16, 185, 129, 0.1); color: #059669; padding: 0.5rem 1rem; border-radius: 20px; margin: 0.25rem; font-weight: 500;">{skill}</span>' for skill in skills])}
                </div>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    # Missing Skills
    if results['missing_skills']:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.subheader("❌ Missing Skills")
        st.markdown("These skills are required for the job but not found in your resume:")
        
        # Group by category
        missing_by_category = {}
        for skill in results['missing_skills']:
            category = skill['category']
            if category not in missing_by_category:
                missing_by_category[category] = []
            missing_by_category[category].append(skill['name'])
        
        for category, skills in missing_by_category.items():
            st.markdown(f"""
            <div style="margin-bottom: 1.5rem;">
                <strong style="color: {COLORS['danger']}; font-size: 1.2rem;">{category.replace('_', ' ').title()}</strong>
                <div style="margin-top: 0.75rem;">
                    {''.join([f'<span style="display: inline-block; background: rgba(239, 68, 68, 0.1); color: #dc2626; padding: 0.5rem 1rem; border-radius: 20px; margin: 0.25rem; font-weight: 500;">{skill}</span>' for skill in skills])}
                </div>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    # Your Additional Skills
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.subheader("➕ Your Additional Skills")
    
    # Find skills in resume not in job posting
    job_skill_names = set(s['name'].lower() for s in results['matched_skills'] + results['missing_skills'])
    
    # Extract all resume skills
    resume_skills = skill_matcher.extract_skills(resume)
    additional_skills = [s for s in resume_skills['all_skills'] if s['name'].lower() not in job_skill_names]
    
    if additional_skills:
        st.markdown("Skills you have that weren't specifically mentioned in the job posting:")
        
        additional_by_category = {}
        for skill in additional_skills:
            category = skill['category']
            if category not in additional_by_category:
                additional_by_category[category] = []
            additional_by_category[category].append(skill['name'])
        
        for category, skills in additional_by_category.items():
            st.markdown(f"""
            <div style="margin-bottom: 1.5rem;">
                <strong style="color: {COLORS['accent']}; font-size: 1.2rem;">{category.replace('_', ' ').title()}</strong>
                <div style="margin-top: 0.75rem;">
                    {''.join([f'<span style="display: inline-block; background: rgba(6, 182, 212, 0.1); color: #0891b2; padding: 0.5rem 1rem; border-radius: 20px; margin: 0.25rem; font-weight: 500;">{skill}</span>' for skill in skills])}
                </div>
            </div>
            """, unsafe_allow_html=True)
    else:
        st.info("All your detected skills match the job requirements.")
    
    st.markdown('</div>', unsafe_allow_html=True)

elif match_button:
    st.warning("⚠️ Please provide both a job posting and your resume.")

# Tips section
with st.expander("💡 Tips for Improving Your Match"):
    st.markdown("""
    ### How to Improve Your Skill Match
    
    1. **Tailor your resume**: Include keywords from the job description
    2. **Highlight relevant skills**: Move matching skills to the top
    3. **Learn missing skills**: Take online courses for critical gaps
    4. **Use exact terminology**: Match the language used in the job posting
    5. **Include context**: Show how you've used each skill
    6. **Quantify experience**: Add years of experience with each skill
    7. **Update regularly**: Keep your skill list current
    8. **Be honest**: Only list skills you actually have
    9. **Show progression**: Demonstrate skill development over time
    10. **Get certified**: Obtain certifications for important skills
    """)
