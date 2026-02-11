"""
Centralized Styling System with Theme Support
Provides consistent CSS styling across all pages with light/dark mode
"""

from components.theme_manager import get_current_colors

# Legacy color constants (for backwards compatibility)
COLORS = {
    'primary': '#6366f1',
    'primary_dark': '#4f46e5',
    'secondary': '#8b5cf6',
    'secondary_dark': '#7c3aed',
    'accent': '#06b6d4',
    'success': '#10b981',
    'warning': '#f59e0b',
    'danger': '#ef4444',
    'dark': '#1f2937',
    'light': '#f9fafb',
    'text_primary': '#111827',
    'text_secondary': '#6b7280',
}

# Gradient Backgrounds
GRADIENTS = {
    'primary': 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)',
    'secondary': 'linear-gradient(135deg, #f093fb 0%, #f5576c 100%)',
    'success': 'linear-gradient(135deg, #4facfe 0%, #00f2fe 100%)',
    'purple_blue': 'linear-gradient(135deg, #6366f1 0%, #8b5cf6 50%, #06b6d4 100%)',
    'sunset': 'linear-gradient(135deg, #fa709a 0%, #fee140 100%)',
    'dark_purple_blue': 'linear-gradient(135deg, #818cf8 0%, #a78bfa 50%, #22d3ee 100%)',
}

def get_base_styles():
    """Get base CSS styles for all pages with theme support"""
    colors = get_current_colors()
    
    # Choose gradient based on theme
    main_gradient = GRADIENTS['dark_purple_blue'] if colors == get_current_colors() and colors['card_bg'].startswith('rgba(30') else GRADIENTS['purple_blue']
    
    return f"""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&display=swap');
        
        * {{
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
        }}
        
        .stApp {{
            background: {colors['background']};
            background-attachment: fixed;
        }}
        
        .main {{
            background: transparent;
            padding: 1rem 2rem;
        }}
        
        /* Glass Card Effect */
        .glass-card {{
            background: {colors['card_bg']};
            backdrop-filter: blur(20px);
            border-radius: 24px;
            padding: 2rem;
            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1),
                        0 2px 8px rgba(0, 0, 0, 0.05);
            border: 1px solid {colors['card_border']};
            transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        }}
        
        .glass-card:hover {{
            transform: translateY(-4px);
            box-shadow: 0 12px 48px rgba(0, 0, 0, 0.15),
                        0 4px 12px rgba(0, 0, 0, 0.08);
        }}
        
        /* Animated Gradient Text */
        .gradient-text {{
            background: {main_gradient};
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
            font-weight: 800;
            animation: gradient-shift 3s ease infinite;
            background-size: 200% 200%;
        }}
        
        @keyframes gradient-shift {{
            0%, 100% {{ background-position: 0% 50%; }}
            50% {{ background-position: 100% 50%; }}
        }}
        
        /* Hero Section */
        .hero-title {{
            font-size: 4rem;
            font-weight: 900;
            line-height: 1.1;
            margin-bottom: 1rem;
            animation: fadeInUp 0.8s ease-out;
        }}
        
        .hero-subtitle {{
            font-size: 1.5rem;
            color: {colors['text_on_gradient']};
            font-weight: 400;
            margin-bottom: 2rem;
            animation: fadeInUp 1s ease-out;
            text-shadow: 0 2px 10px rgba(0, 0, 0, 0.2);
        }}
        
        /* Feature Cards */
        .feature-card {{
            background: {colors['card_bg']};
            border-radius: 20px;
            padding: 2rem;
            box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);
            transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
            border: 2px solid transparent;
            height: 100%;
            position: relative;
            overflow: hidden;
        }}
        
        .feature-card::before {{
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            right: 0;
            height: 4px;
            background: {main_gradient};
            transform: scaleX(0);
            transition: transform 0.4s ease;
        }}
        
        .feature-card:hover {{
            transform: translateY(-8px) scale(1.02);
            box-shadow: 0 20px 40px rgba(99, 102, 241, 0.2);
            border-color: {colors['primary']};
        }}
        
        .feature-card:hover::before {{
            transform: scaleX(1);
        }}
        
        .feature-card h3 {{
            color: {colors['text_primary']};
        }}
        
        .feature-card p {{
            color: {colors['text_secondary']};
        }}
        
        .feature-icon {{
            font-size: 3.5rem;
            margin-bottom: 1.5rem;
            display: block;
            animation: bounce 2s ease-in-out infinite;
        }}
        
        @keyframes bounce {{
            0%, 100% {{ transform: translateY(0); }}
            50% {{ transform: translateY(-10px); }}
        }}
        
        /* Buttons */
        .stButton>button {{
            background: {main_gradient};
            color: white;
            border: none;
            border-radius: 12px;
            padding: 0.875rem 2.5rem;
            font-weight: 600;
            font-size: 1.05rem;
            transition: all 0.3s ease;
            box-shadow: 0 4px 14px rgba(99, 102, 241, 0.4);
            position: relative;
            overflow: hidden;
        }}
        
        .stButton>button::before {{
            content: '';
            position: absolute;
            top: 50%;
            left: 50%;
            width: 0;
            height: 0;
            border-radius: 50%;
            background: rgba(255, 255, 255, 0.3);
            transform: translate(-50%, -50%);
            transition: width 0.6s, height 0.6s;
        }}
        
        .stButton>button:hover::before {{
            width: 300px;
            height: 300px;
        }}
        
        .stButton>button:hover {{
            transform: translateY(-2px);
            box-shadow: 0 6px 20px rgba(99, 102, 241, 0.5);
        }}
        
        /* Stat Cards */
        .stat-card {{
            background: {main_gradient};
            color: white;
            border-radius: 20px;
            padding: 2rem;
            text-align: center;
            box-shadow: 0 8px 24px rgba(99, 102, 241, 0.3);
            transition: all 0.3s ease;
        }}
        
        .stat-card:hover {{
            transform: scale(1.05);
            box-shadow: 0 12px 32px rgba(99, 102, 241, 0.4);
        }}
        
        .stat-number {{
            font-size: 3.5rem;
            font-weight: 900;
            margin-bottom: 0.5rem;
            text-shadow: 0 2px 10px rgba(0, 0, 0, 0.2);
        }}
        
        .stat-label {{
            font-size: 1.1rem;
            opacity: 0.95;
            font-weight: 500;
        }}
        
        /* Animations */
        @keyframes fadeInUp {{
            from {{
                opacity: 0;
                transform: translateY(30px);
            }}
            to {{
                opacity: 1;
                transform: translateY(0);
            }}
        }}
        
        @keyframes fadeInDown {{
            from {{
                opacity: 0;
                transform: translateY(-30px);
            }}
            to {{
                opacity: 1;
                transform: translateY(0);
            }}
        }}
        
        @keyframes slideInLeft {{
            from {{
                opacity: 0;
                transform: translateX(-50px);
            }}
            to {{
                opacity: 1;
                transform: translateX(0);
            }}
        }}
        
        /* Badge Styles */
        .badge {{
            display: inline-block;
            padding: 0.5rem 1.25rem;
            border-radius: 50px;
            font-weight: 600;
            font-size: 0.95rem;
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }}
        
        .badge-success {{
            background: linear-gradient(135deg, #10b981 0%, #059669 100%);
            color: white;
        }}
        
        .badge-warning {{
            background: linear-gradient(135deg, #f59e0b 0%, #d97706 100%);
            color: white;
        }}
        
        .badge-danger {{
            background: linear-gradient(135deg, #ef4444 0%, #dc2626 100%);
            color: white;
        }}
        
        /* Input Fields */
        .stTextInput input, .stTextArea textarea {{
            background: {colors['input_bg']} !important;
            border-radius: 12px !important;
            border: 2px solid {colors['input_border']} !important;
            padding: 1rem !important;
            font-size: 1rem !important;
            transition: all 0.3s ease !important;
            color: {colors['text_primary']} !important;
        }}
        
        .stTextInput input:focus, .stTextArea textarea:focus {{
            border-color: {colors['input_focus']} !important;
            box-shadow: 0 0 0 3px rgba(99, 102, 241, 0.1) !important;
        }}
        
        /* Sidebar */
        [data-testid="stSidebar"] {{
            background: {colors['sidebar_bg']} !important;
            backdrop-filter: blur(10px);
        }}
        
        [data-testid="stSidebar"] * {{
            color: {colors['text_primary']} !important;
        }}
        
        /* Progress Bar */
        .progress-bar {{
            height: 8px;
            background: {colors['input_border']};
            border-radius: 10px;
            overflow: hidden;
            position: relative;
        }}
        
        .progress-fill {{
            height: 100%;
            background: {main_gradient};
            border-radius: 10px;
            transition: width 0.6s ease;
        }}
        
        /* Pulse Animation */
        @keyframes pulse {{
            0%, 100% {{
                opacity: 1;
                transform: scale(1);
            }}
            50% {{
                opacity: 0.8;
                transform: scale(1.05);
            }}
        }}
        
        .pulse {{
            animation: pulse 2s ease-in-out infinite;
        }}
        
        /* Headers and Text */
        h1, h2, h3, h4, h5, h6 {{
            color: {colors['text_primary']} !important;
        }}
        
        p, span, div {{
            color: {colors['text_primary']};
        }}
        
        /* Info/Warning/Success boxes */
        .stAlert {{
            background: {colors['card_bg']} !important;
            border-radius: 12px !important;
            border-left: 4px solid {colors['primary']} !important;
        }}
    </style>
    """

def get_risk_badge_html(risk_level, score):
    """Generate HTML for risk badge"""
    colors_map = {
        'minimal': ('success', '✅'),
        'low': ('warning', '⚠️'),
        'medium': ('warning', '⚠️'),
        'high': ('danger', '🚨')
    }
    
    badge_class, emoji = colors_map.get(risk_level, ('warning', '⚠️'))
    
    return f"""
    <div class="badge badge-{badge_class}">
        {emoji} {risk_level.upper()} - {score}/100
    </div>
    """

def get_metric_card_html(title, value, subtitle="", icon="📊"):
    """Generate HTML for metric card"""
    colors = get_current_colors()
    
    return f"""
    <div class="glass-card" style="text-align: center;">
        <div style="font-size: 2.5rem; margin-bottom: 0.5rem;">{icon}</div>
        <h3 style="color: {colors['text_secondary']}; font-size: 0.95rem; font-weight: 600; text-transform: uppercase; letter-spacing: 1px; margin-bottom: 0.75rem;">{title}</h3>
        <div style="font-size: 3rem; font-weight: 900; color: {colors['text_primary']}; margin-bottom: 0.5rem;">{value}</div>
        {f'<p style="color: {colors["text_secondary"]}; font-size: 0.9rem;">{subtitle}</p>' if subtitle else ''}
    </div>
    """
