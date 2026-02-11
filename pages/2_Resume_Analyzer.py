"""
Resume Analyzer Page
Analyze resume quality and ATS compatibility with ML-powered insights
"""

import streamlit as st
from models.resume_analyzer import ResumeAnalyzer
from models.skill_matcher import SkillMatcher
from components.visualizations import create_risk_gauge, create_quality_breakdown, create_skill_distribution
from components.styles import get_base_styles, get_metric_card_html, COLORS
from components.theme_manager import get_current_colors, render_theme_toggle
from utils.auth import init_session_state, require_auth
import io

st.set_page_config(page_title="Resume Analyzer", page_icon="📄", layout="wide")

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
        <span class="gradient-text">📄 Resume Analyzer</span>
    </h1>
    <p style="font-size: 1.3rem; color: {colors['text_on_gradient']}; text-shadow: 0 2px 10px rgba(0,0,0,0.2);">
        Get comprehensive feedback on your resume quality and ATS compatibility
    </p>
</div>
""", unsafe_allow_html=True)

# Initialize models
@st.cache_resource
def load_models():
    return ResumeAnalyzer(), SkillMatcher()

resume_analyzer, skill_matcher = load_models()

# Input section
st.markdown('<div class="glass-card">', unsafe_allow_html=True)
st.subheader("📤 Upload or Paste Your Resume")

input_method = st.radio("Choose input method:", ["Paste Text", "Upload File"], horizontal=True)

resume_text = ""

if input_method == "Paste Text":
    resume_text = st.text_area(
        "Paste your resume text here:",
        height=300,
        placeholder="Paste your complete resume including contact info, education, experience, skills, etc..."
    )
elif input_method == "Upload File":
    uploaded_file = st.file_uploader("Upload resume (TXT, PDF, DOCX)", type=['txt', 'pdf', 'docx'])
    
    if uploaded_file:
        try:
            if uploaded_file.type == "text/plain":
                resume_text = uploaded_file.read().decode('utf-8')
            elif uploaded_file.type == "application/pdf":
                try:
                    import PyPDF2
                    pdf_reader = PyPDF2.PdfReader(io.BytesIO(uploaded_file.read()))
                    resume_text = ""
                    for page in pdf_reader.pages:
                        resume_text += page.extract_text()
                except Exception as e:
                    st.error(f"Error reading PDF: {str(e)}")
            elif uploaded_file.type == "application/vnd.openxmlformats-officedocument.wordprocessingml.document":
                try:
                    from docx import Document
                    doc = Document(io.BytesIO(uploaded_file.read()))
                    resume_text = "\n".join([para.text for para in doc.paragraphs])
                except Exception as e:
                    st.error(f"Error reading DOCX: {str(e)}")
            
            if resume_text:
                st.success("✅ Resume loaded successfully!")
                with st.expander("Preview Resume Text"):
                    st.text(resume_text[:500] + "..." if len(resume_text) > 500 else resume_text)
        except Exception as e:
            st.error(f"Error processing file: {str(e)}")

col1, col2 = st.columns([1, 4])
with col1:
    analyze_button = st.button("🔍 Analyze Resume", type="primary", use_container_width=True)

st.markdown('</div>', unsafe_allow_html=True)

# Analysis section
if analyze_button and resume_text:
    with st.spinner("🔄 Analyzing your resume with AI..."):
        # Run resume analysis
        results = resume_analyzer.analyze(resume_text)
    
    # Display results
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Overview cards
    col1, col2, col3 = st.columns(3, gap="large")
    
    with col1:
        rating_colors = {
            'excellent': '#10b981',
            'good': '#3b82f6',
            'fair': '#f59e0b',
            'needs_improvement': '#f97316',
            'poor': '#ef4444'
        }
        rating_emoji = {
            'excellent': '🌟',
            'good': '✅',
            'fair': '⚠️',
            'needs_improvement': '📝',
            'poor': '❌'
        }
        color = rating_colors.get(results['rating'], '#6b7280')
        emoji = rating_emoji.get(results['rating'], '📊')
        st.markdown(get_metric_card_html(
            "Overall Quality",
            f"{results['quality_score']}/100",
            f"{emoji} {results['rating'].replace('_', ' ').title()}",
            "📊"
        ), unsafe_allow_html=True)
    
    with col2:
        ats_emoji = "✅" if results['ats_score'] >= 70 else "⚠️"
        st.markdown(get_metric_card_html(
            "ATS Compatibility",
            f"{results['ats_score']}/100",
            f"{ats_emoji} Applicant Tracking System",
            "🤖"
        ), unsafe_allow_html=True)
    
    with col3:
        st.markdown(get_metric_card_html(
            "Skills Detected",
            results['skills']['total_count'],
            "across all categories",
            "🎯"
        ), unsafe_allow_html=True)
    
    # Quality Breakdown
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.subheader("📈 Quality Breakdown")
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        # Quality gauge
        fig = create_risk_gauge(results['quality_score'], "Overall Quality Score")
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Quality metrics
        quality_metrics = {
            'Completeness': results['completeness']['score'],
            'ATS Compatibility': results['ats_score']
        }
        fig = create_quality_breakdown(quality_metrics)
        st.plotly_chart(fig, use_container_width=True)
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Completeness Check
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.subheader("✅ Completeness Check")
    
    col1, col2 = st.columns(2)
    
    sections = results['completeness']['sections']
    section_names = {
        'contact_info': '📧 Contact Information',
        'education': '🎓 Education',
        'experience': '💼 Work Experience',
        'skills': '🎯 Skills',
        'summary': '📝 Summary/Objective'
    }
    
    for i, (key, present) in enumerate(sections.items()):
        col = col1 if i % 2 == 0 else col2
        with col:
            status = "✅" if present else "❌"
            bg_color = "rgba(16, 185, 129, 0.1)" if present else "rgba(239, 68, 68, 0.1)"
            border_color = "#10b981" if present else "#ef4444"
            st.markdown(f"""
            <div style="padding: 1rem; background: {bg_color}; border-radius: 12px; margin-bottom: 0.75rem; border-left: 4px solid {border_color}; transition: all 0.3s ease;">
                <span style="font-size: 1.5rem;">{status}</span>
                <strong style="margin-left: 0.75rem; font-size: 1.1rem;">{section_names.get(key, key)}</strong>
            </div>
            """, unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Skills Analysis
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.subheader("🎯 Skills Analysis")
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        # Skills distribution
        fig = create_skill_distribution(results['skills']['by_category'])
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.markdown("### Detected Skills by Category")
        for category, skills in results['skills']['by_category'].items():
            if skills:
                st.markdown(f"""
                <div style="background: #f9fafb; padding: 1rem; border-radius: 10px; margin-bottom: 0.75rem;">
                    <strong style="color: {COLORS['primary']}; font-size: 1.1rem;">{category.replace('_', ' ').title()}</strong>
                    <span style="color: {COLORS['text_secondary']}; margin-left: 0.5rem;">({len(skills)})</span>
                    <p style="margin-top: 0.5rem; color: {COLORS['text_primary']};">{', '.join(skills)}</p>
                </div>
                """, unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Suggestions
    if results['suggestions']:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.subheader("💡 Improvement Suggestions")
        
        # Group by priority
        high_priority = [s for s in results['suggestions'] if s['priority'] == 'high']
        medium_priority = [s for s in results['suggestions'] if s['priority'] == 'medium']
        low_priority = [s for s in results['suggestions'] if s['priority'] == 'low']
        
        if high_priority:
            st.markdown("#### 🔴 High Priority")
            for suggestion in high_priority:
                st.markdown(f"""
                <div style="background: rgba(239, 68, 68, 0.1); border-left: 4px solid #ef4444; padding: 1.25rem; margin: 0.75rem 0; border-radius: 10px;">
                    <strong style="font-size: 1.1rem; color: #dc2626;">{suggestion['title']}</strong>
                    <p style="margin-top: 0.75rem; color: #374151; line-height: 1.6;">{suggestion['description']}</p>
                </div>
                """, unsafe_allow_html=True)
        
        if medium_priority:
            st.markdown("#### 🟡 Medium Priority")
            for suggestion in medium_priority:
                st.markdown(f"""
                <div style="background: rgba(245, 158, 11, 0.1); border-left: 4px solid #f59e0b; padding: 1.25rem; margin: 0.75rem 0; border-radius: 10px;">
                    <strong style="font-size: 1.1rem; color: #d97706;">{suggestion['title']}</strong>
                    <p style="margin-top: 0.75rem; color: #374151; line-height: 1.6;">{suggestion['description']}</p>
                </div>
                """, unsafe_allow_html=True)
        
        if low_priority:
            st.markdown("#### 🟢 Low Priority")
            for suggestion in low_priority:
                st.markdown(f"""
                <div style="background: rgba(16, 185, 129, 0.1); border-left: 4px solid #10b981; padding: 1.25rem; margin: 0.75rem 0; border-radius: 10px;">
                    <strong style="font-size: 1.1rem; color: #059669;">{suggestion['title']}</strong>
                    <p style="margin-top: 0.75rem; color: #374151; line-height: 1.6;">{suggestion['description']}</p>
                </div>
                """, unsafe_allow_html=True)
        
        st.markdown('</div>', unsafe_allow_html=True)

elif analyze_button:
    st.warning("⚠️ Please provide a resume to analyze.")

# Tips section
with st.expander("💡 Resume Writing Tips"):
    st.markdown("""
    ### Best Practices for a Strong Resume
    
    1. **Keep it concise**: 1-2 pages for most positions
    2. **Use action verbs**: Started, developed, managed, achieved
    3. **Quantify achievements**: Include numbers and metrics
    4. **Tailor to the job**: Match keywords from job description
    5. **Use standard sections**: Contact, Summary, Experience, Education, Skills
    6. **Avoid fancy formatting**: ATS systems prefer simple layouts
    7. **Proofread carefully**: No typos or grammatical errors
    8. **Include relevant skills**: Both technical and soft skills
    9. **Show progression**: Highlight career growth
    10. **Update regularly**: Keep information current
    """)
