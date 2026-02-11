"""
Authentication Utilities
Handles user registration, login, and session management
"""

import json
import os
from datetime import datetime
from pathlib import Path
import bcrypt

# Conditional streamlit import (only for Streamlit pages, not Flask backend)
try:
    import streamlit as st
    HAS_STREAMLIT = True
except ImportError:
    HAS_STREAMLIT = False
    st = None


# User data file path
USER_DATA_FILE = Path(__file__).parent.parent / "data" / "users.json"

def ensure_user_file():
    """Ensure user data file exists"""
    USER_DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
    if not USER_DATA_FILE.exists():
        with open(USER_DATA_FILE, 'w') as f:
            json.dump({}, f)

def load_users():
    """Load user data from file"""
    ensure_user_file()
    try:
        with open(USER_DATA_FILE, 'r') as f:
            return json.load(f)
    except (json.JSONDecodeError, FileNotFoundError):
        return {}

def save_users(users):
    """Save user data to file"""
    ensure_user_file()
    with open(USER_DATA_FILE, 'w') as f:
        json.dump(users, f, indent=2)

def hash_password(password: str) -> str:
    """Hash a password using bcrypt"""
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password.encode('utf-8'), salt)
    return hashed.decode('utf-8')

def verify_password(password: str, hashed: str) -> bool:
    """Verify a password against its hash"""
    return bcrypt.checkpw(password.encode('utf-8'), hashed.encode('utf-8'))

def validate_email(email: str) -> bool:
    """Basic email validation"""
    return '@' in email and '.' in email.split('@')[1]

def validate_password_strength(password: str) -> tuple[bool, str]:
    """
    Validate password strength
    Returns: (is_valid, message)
    """
    if len(password) < 8:
        return False, "Password must be at least 8 characters long"
    if not any(c.isupper() for c in password):
        return False, "Password must contain at least one uppercase letter"
    if not any(c.islower() for c in password):
        return False, "Password must contain at least one lowercase letter"
    if not any(c.isdigit() for c in password):
        return False, "Password must contain at least one number"
    return True, "Password is strong"

def register_user(email: str, password: str, name: str) -> tuple[bool, str]:
    """
    Register a new user
    Returns: (success, message)
    """
    # Validate email
    if not validate_email(email):
        return False, "Invalid email address"
    
    # Validate password strength
    is_valid, msg = validate_password_strength(password)
    if not is_valid:
        return False, msg
    
    # Load existing users
    users = load_users()
    
    # Check if user already exists
    if email in users:
        return False, "User already exists with this email"
    
    # Create new user
    users[email] = {
        'name': name,
        'password_hash': hash_password(password),
        'created_at': datetime.now().isoformat(),
        'theme_preference': 'light'
    }
    
    # Save users
    save_users(users)
    
    return True, "Registration successful!"

def login_user(email: str, password: str) -> tuple[bool, str, dict]:
    """
    Authenticate user login
    Returns: (success, message, user_data)
    """
    # Load users
    users = load_users()
    
    # Check if user exists
    if email not in users:
        return False, "Invalid email or password", {}
    
    user = users[email]
    
    # Verify password
    if not verify_password(password, user['password_hash']):
        return False, "Invalid email or password", {}
    
    # Return user data (without password hash)
    user_data = {
        'email': email,
        'name': user['name'],
        'theme_preference': user.get('theme_preference', 'light')
    }
    
    return True, "Login successful!", user_data

def update_theme_preference(email: str, theme: str):
    """Update user's theme preference"""
    users = load_users()
    if email in users:
        users[email]['theme_preference'] = theme
        save_users(users)

def update_theme_preference(email: str, theme: str):
    """Update user's theme preference"""
    users = load_users()
    if email in users:
        users[email]['theme_preference'] = theme
        save_users(users)

def get_user_by_email(email: str) -> dict:
    """Get user data by email (without password hash)"""
    users = load_users()
    if email in users:
        user = users[email]
        return {
            'email': email,
            'name': user['name'],
            'theme_preference': user.get('theme_preference', 'light')
        }
    return None

# Streamlit-specific functions (only available when streamlit is imported)
if HAS_STREAMLIT:
    def init_session_state():
        """Initialize session state for authentication"""
        if 'authenticated' not in st.session_state:
            st.session_state.authenticated = False
        if 'user' not in st.session_state:
            st.session_state.user = None
        if 'theme' not in st.session_state:
            st.session_state.theme = 'light'

    def logout():
        """Logout current user"""
        st.session_state.authenticated = False
        st.session_state.user = None
        st.session_state.theme = 'light'

    def is_authenticated() -> bool:
        """Check if user is authenticated"""
        return st.session_state.get('authenticated', False)

    def get_current_user() -> dict:
        """Get current authenticated user"""
        return st.session_state.get('user', {})

    def require_auth():
        """
        Decorator/function to require authentication
        Redirects to login page if not authenticated
        """
        if not is_authenticated():
            st.warning("⚠️ Please login to access this page")
            st.stop()
