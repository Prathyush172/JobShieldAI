"""
Theme Manager
Handles light/dark mode theming and theme persistence
"""

import streamlit as st

# Light Mode Color Palette
LIGHT_THEME = {
    'primary': '#6366f1',
    'primary_dark': '#4f46e5',
    'secondary': '#8b5cf6',
    'secondary_dark': '#7c3aed',
    'accent': '#06b6d4',
    'success': '#10b981',
    'warning': '#f59e0b',
    'danger': '#ef4444',
    'background': 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)',
    'card_bg': 'rgba(255, 255, 255, 0.95)',
    'card_border': 'rgba(255, 255, 255, 0.2)',
    'text_primary': '#111827',
    'text_secondary': '#6b7280',
    'text_on_gradient': '#ffffff',
    'input_bg': '#ffffff',
    'input_border': '#e5e7eb',
    'input_focus': '#6366f1',
    'sidebar_bg': 'rgba(255, 255, 255, 0.98)',
}

# Dark Mode Color Palette
DARK_THEME = {
    'primary': '#818cf8',
    'primary_dark': '#6366f1',
    'secondary': '#a78bfa',
    'secondary_dark': '#8b5cf6',
    'accent': '#22d3ee',
    'success': '#34d399',
    'warning': '#fbbf24',
    'danger': '#f87171',
    'background': 'linear-gradient(135deg, #1e1b4b 0%, #312e81 50%, #1e3a8a 100%)',
    'card_bg': 'rgba(30, 41, 59, 0.95)',
    'card_border': 'rgba(148, 163, 184, 0.1)',
    'text_primary': '#f1f5f9',
    'text_secondary': '#cbd5e1',
    'text_on_gradient': '#ffffff',
    'input_bg': 'rgba(51, 65, 85, 0.8)',
    'input_border': '#475569',
    'input_focus': '#818cf8',
    'sidebar_bg': 'rgba(30, 41, 59, 0.98)',
}

def get_theme():
    """Get current theme from session state"""
    if 'theme' not in st.session_state:
        st.session_state.theme = 'light'
    return st.session_state.theme

def set_theme(theme: str):
    """Set theme in session state"""
    st.session_state.theme = theme

def toggle_theme():
    """Toggle between light and dark theme"""
    current = get_theme()
    new_theme = 'dark' if current == 'light' else 'light'
    set_theme(new_theme)
    
    # Update user preference if authenticated
    if st.session_state.get('authenticated', False):
        from utils.auth import update_theme_preference, get_current_user
        user = get_current_user()
        if user:
            update_theme_preference(user['email'], new_theme)

def get_current_colors():
    """Get color palette for current theme"""
    theme = get_theme()
    return DARK_THEME if theme == 'dark' else LIGHT_THEME

def render_theme_toggle():
    """Render theme toggle button"""
    theme = get_theme()
    colors = get_current_colors()
    
    # Create toggle button HTML
    icon = '🌙' if theme == 'light' else '☀️'
    label = 'Dark Mode' if theme == 'light' else 'Light Mode'
    
    st.markdown(f"""
    <style>
        .theme-toggle {{
            position: fixed;
            top: 1rem;
            right: 1rem;
            z-index: 999;
            background: {colors['card_bg']};
            backdrop-filter: blur(10px);
            border: 2px solid {colors['card_border']};
            border-radius: 50px;
            padding: 0.75rem 1.5rem;
            cursor: pointer;
            transition: all 0.3s ease;
            box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
            font-weight: 600;
            color: {colors['text_primary']};
            display: flex;
            align-items: center;
            gap: 0.5rem;
        }}
        
        .theme-toggle:hover {{
            transform: translateY(-2px);
            box-shadow: 0 6px 20px rgba(0, 0, 0, 0.15);
            border-color: {colors['primary']};
        }}
        
        .theme-icon {{
            font-size: 1.25rem;
            animation: rotate 0.5s ease;
        }}
        
        @keyframes rotate {{
            from {{ transform: rotate(0deg); }}
            to {{ transform: rotate(360deg); }}
        }}
    </style>
    """, unsafe_allow_html=True)
    
    # Use columns to position the button
    col1, col2 = st.columns([6, 1])
    with col2:
        if st.button(f"{icon} {label}", key="theme_toggle_btn", use_container_width=True):
            toggle_theme()
            st.rerun()
