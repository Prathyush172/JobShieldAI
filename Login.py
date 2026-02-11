"""
JobShieldAI - Login Page
User authentication with registration and login
"""

import streamlit as st
from utils.auth import (
    init_session_state, 
    login_user, 
    register_user,
    is_authenticated
)
from components.styles import get_base_styles
from components.theme_manager import get_current_colors, render_theme_toggle

# Page configuration
st.set_page_config(
    page_title="JobShieldAI - Login",
    page_icon="🛡️",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Initialize session state
init_session_state()

# If already authenticated, redirect to main app
if is_authenticated():
    st.switch_page("app.py")

# Apply base styles
st.markdown(get_base_styles(), unsafe_allow_html=True)

# Get current theme colors
colors = get_current_colors()

# Theme toggle
render_theme_toggle()

# Custom login page styles
st.markdown(f"""
<style>
    .login-container {{
        max-width: 480px;
        margin: 0 auto;
        padding: 2rem 0;
    }}
    
    .login-header {{
        text-align: center;
        margin-bottom: 2rem;
        animation: fadeInDown 0.8s ease-out;
    }}
    
    .login-logo {{
        font-size: 5rem;
        margin-bottom: 1rem;
        animation: bounce 2s ease-in-out infinite;
    }}
    
    .login-title {{
        font-size: 2.5rem;
        font-weight: 900;
        margin-bottom: 0.5rem;
    }}
    
    .login-subtitle {{
        font-size: 1.1rem;
        color: {colors['text_secondary']};
        font-weight: 400;
    }}
    
    .login-card {{
        background: {colors['card_bg']};
        backdrop-filter: blur(20px);
        border-radius: 24px;
        padding: 3rem 2.5rem;
        box-shadow: 0 20px 60px rgba(0, 0, 0, 0.15);
        border: 1px solid {colors['card_border']};
        animation: fadeInUp 1s ease-out;
    }}
    
    .tab-container {{
        display: flex;
        gap: 1rem;
        margin-bottom: 2rem;
        border-bottom: 2px solid {colors['input_border']};
    }}
    
    .tab {{
        flex: 1;
        padding: 1rem;
        text-align: center;
        font-weight: 600;
        cursor: pointer;
        border-bottom: 3px solid transparent;
        transition: all 0.3s ease;
        color: {colors['text_secondary']};
    }}
    
    .tab.active {{
        color: {colors['primary']};
        border-bottom-color: {colors['primary']};
    }}
    
    .form-label {{
        font-weight: 600;
        color: {colors['text_primary']};
        margin-bottom: 0.5rem;
        display: block;
    }}
    
    .divider {{
        display: flex;
        align-items: center;
        text-align: center;
        margin: 1.5rem 0;
        color: {colors['text_secondary']};
    }}
    
    .divider::before,
    .divider::after {{
        content: '';
        flex: 1;
        border-bottom: 1px solid {colors['input_border']};
    }}
    
    .divider span {{
        padding: 0 1rem;
        font-size: 0.9rem;
    }}
    
    .footer-text {{
        text-align: center;
        margin-top: 2rem;
        color: {colors['text_secondary']};
        font-size: 0.9rem;
    }}
    
    .feature-list {{
        margin-top: 2rem;
        padding-top: 2rem;
        border-top: 1px solid {colors['input_border']};
    }}
    
    .feature-item {{
        display: flex;
        align-items: center;
        gap: 1rem;
        padding: 0.75rem 0;
        color: {colors['text_primary']};
    }}
    
    .feature-icon {{
        font-size: 1.5rem;
    }}
</style>
""", unsafe_allow_html=True)

# Header
st.markdown(f"""
<div class="login-header">
    <div class="login-logo">🛡️</div>
    <h1 class="login-title">
        <span class="gradient-text">JobShieldAI</span>
    </h1>
    <p class="login-subtitle">AI-Powered Job Protection Platform</p>
</div>
""", unsafe_allow_html=True)

# Login/Register tabs
tab1, tab2 = st.tabs(["🔐 Login", "✨ Create Account"])

with tab1:
    st.markdown('<div class="login-card">', unsafe_allow_html=True)
    
    st.markdown("### Welcome Back!")
    st.markdown("Sign in to continue protecting your job search")
    
    with st.form("login_form", clear_on_submit=False):
        email = st.text_input(
            "Email Address",
            placeholder="your.email@example.com",
            key="login_email"
        )
        
        password = st.text_input(
            "Password",
            type="password",
            placeholder="Enter your password",
            key="login_password"
        )
        
        col1, col2 = st.columns([1, 1])
        with col1:
            remember_me = st.checkbox("Remember me")
        with col2:
            st.markdown('<p style="text-align: right; margin-top: 0.5rem;"><a href="#" style="color: {colors[\'primary\']}; text-decoration: none;">Forgot password?</a></p>', unsafe_allow_html=True)
        
        submit = st.form_submit_button("🚀 Sign In", use_container_width=True, type="primary")
        
        if submit:
            if not email or not password:
                st.error("⚠️ Please fill in all fields")
            else:
                success, message, user_data = login_user(email, password)
                
                if success:
                    st.session_state.authenticated = True
                    st.session_state.user = user_data
                    st.session_state.theme = user_data.get('theme_preference', 'light')
                    st.success(f"✅ {message}")
                    st.balloons()
                    st.rerun()
                else:
                    st.error(f"❌ {message}")
    
    st.markdown('</div>', unsafe_allow_html=True)

with tab2:
    st.markdown('<div class="login-card">', unsafe_allow_html=True)
    
    st.markdown("### Create Your Account")
    st.markdown("Join thousands protecting their job search with AI")
    
    with st.form("register_form", clear_on_submit=True):
        name = st.text_input(
            "Full Name",
            placeholder="John Doe",
            key="register_name"
        )
        
        email = st.text_input(
            "Email Address",
            placeholder="your.email@example.com",
            key="register_email"
        )
        
        password = st.text_input(
            "Password",
            type="password",
            placeholder="Create a strong password",
            key="register_password",
            help="Must be at least 8 characters with uppercase, lowercase, and numbers"
        )
        
        confirm_password = st.text_input(
            "Confirm Password",
            type="password",
            placeholder="Re-enter your password",
            key="register_confirm"
        )
        
        agree_terms = st.checkbox("I agree to the Terms of Service and Privacy Policy")
        
        submit = st.form_submit_button("✨ Create Account", use_container_width=True, type="primary")
        
        if submit:
            if not all([name, email, password, confirm_password]):
                st.error("⚠️ Please fill in all fields")
            elif password != confirm_password:
                st.error("❌ Passwords do not match")
            elif not agree_terms:
                st.error("⚠️ Please agree to the Terms of Service")
            else:
                success, message = register_user(email, password, name)
                
                if success:
                    st.success(f"✅ {message}")
                    st.info("👉 Please switch to the Login tab to sign in")
                    st.balloons()
                else:
                    st.error(f"❌ {message}")
    
    st.markdown('</div>', unsafe_allow_html=True)

# Features section
st.markdown(f"""
<div class="login-card" style="margin-top: 2rem;">
    <h3 style="text-align: center; margin-bottom: 1.5rem; color: {colors['text_primary']};">
        🌟 Why Choose JobShieldAI?
    </h3>
    
    <div class="feature-item">
        <span class="feature-icon">🔍</span>
        <div>
            <strong>Fraud Detection</strong><br>
            <small style="color: {colors['text_secondary']};">AI-powered analysis of job postings</small>
        </div>
    </div>
    
    <div class="feature-item">
        <span class="feature-icon">⚖️</span>
        <div>
            <strong>Bias Analysis</strong><br>
            <small style="color: {colors['text_secondary']};">Ensure inclusive job descriptions</small>
        </div>
    </div>
    
    <div class="feature-item">
        <span class="feature-icon">🎯</span>
        <div>
            <strong>Skill Matching</strong><br>
            <small style="color: {colors['text_secondary']};">Find your perfect job match</small>
        </div>
    </div>
    
    <div class="feature-item">
        <span class="feature-icon">📄</span>
        <div>
            <strong>Resume Analysis</strong><br>
            <small style="color: {colors['text_secondary']};">Optimize your resume for ATS</small>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# Footer
st.markdown(f"""
<div class="footer-text">
    <p>Protected by enterprise-grade security 🔒</p>
    <p style="margin-top: 1rem; opacity: 0.7;">
        © 2026 JobShieldAI. All rights reserved.
    </p>
</div>
""", unsafe_allow_html=True)
