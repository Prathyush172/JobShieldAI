"""
JobShieldAI - Flask Backend API
REST API for job posting fraud & bias detection
"""

import os
import sys
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from flask_jwt_extended import (
    JWTManager, create_access_token, jwt_required, 
    get_jwt_identity, get_jwt
)
from werkzeug.utils import secure_filename
import tempfile
from datetime import timedelta

# Add parent directory to path to import models
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from models.fraud_detector import FraudDetector
from models.bias_detector import BiasDetector
from models.resume_analyzer import ResumeAnalyzer
from models.skill_matcher import SkillMatcher
from utils.auth import register_user, login_user as auth_login, get_user_by_email
from utils.file_extractors import extract_text_from_pdf, extract_text_from_docx

# Initialize Flask app
app = Flask(__name__)

# Configuration
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-secret-key-change-in-production')
app.config['JWT_SECRET_KEY'] = os.environ.get('JWT_SECRET_KEY', 'jwt-secret-key-change-in-production')
app.config['JWT_ACCESS_TOKEN_EXPIRES'] = timedelta(hours=24)
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size
app.config['UPLOAD_FOLDER'] = tempfile.gettempdir()

# Enable CORS
CORS(app, resources={
    r"/api/*": {
        "origins": ["http://localhost:3000", "http://127.0.0.1:3000", "http://localhost:5173", "http://127.0.0.1:5173"],
        "methods": ["GET", "POST", "PUT", "DELETE", "OPTIONS"],
        "allow_headers": ["Content-Type", "Authorization"],
        "supports_credentials": True
    }
})

# Initialize JWT
jwt = JWTManager(app)

# Initialize ML models
print("Loading ML models...")
fraud_detector = FraudDetector()
bias_detector = BiasDetector()
resume_analyzer = ResumeAnalyzer()
skill_matcher = SkillMatcher()
print("ML models loaded successfully!")

# Allowed file extensions
ALLOWED_EXTENSIONS = {'txt', 'pdf', 'docx'}

def allowed_file(filename):
    """Check if file extension is allowed"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

# ============================================================================
# Authentication Endpoints
# ============================================================================

@app.route('/api/auth/register', methods=['POST'])
def register():
    """Register a new user"""
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({'error': 'No data provided'}), 400
        
        email = data.get('email')
        password = data.get('password')
        name = data.get('name')
        
        if not all([email, password, name]):
            return jsonify({'error': 'Missing required fields'}), 400
        
        success, message = register_user(email, password, name)
        
        if success:
            return jsonify({
                'success': True,
                'message': message
            }), 201
        else:
            return jsonify({
                'success': False,
                'error': message
            }), 400
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/auth/login', methods=['POST'])
def login():
    """Login user and return JWT token"""
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({'error': 'No data provided'}), 400
        
        email = data.get('email')
        password = data.get('password')
        
        if not all([email, password]):
            return jsonify({'error': 'Missing email or password'}), 400
        
        success, message, user_data = auth_login(email, password)
        
        if success:
            # Create JWT token
            access_token = create_access_token(
                identity=email,
                additional_claims={
                    'name': user_data.get('name'),
                    'theme': user_data.get('theme_preference', 'light')
                }
            )
            
            return jsonify({
                'success': True,
                'message': message,
                'token': access_token,
                'user': {
                    'email': user_data.get('email'),
                    'name': user_data.get('name'),
                    'theme_preference': user_data.get('theme_preference', 'light')
                }
            }), 200
        else:
            return jsonify({
                'success': False,
                'error': message
            }), 401
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/auth/me', methods=['GET'])
@jwt_required()
def get_current_user():
    """Get current user information"""
    try:
        email = get_jwt_identity()
        user = get_user_by_email(email)
        
        if user:
            return jsonify({
                'success': True,
                'user': {
                    'email': user.get('email'),
                    'name': user.get('name'),
                    'theme_preference': user.get('theme_preference', 'light')
                }
            }), 200
        else:
            return jsonify({'error': 'User not found'}), 404
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/auth/logout', methods=['POST'])
@jwt_required()
def logout():
    """Logout user (client should delete token)"""
    return jsonify({
        'success': True,
        'message': 'Logged out successfully'
    }), 200

# ============================================================================
# Job Analysis Endpoints
# ============================================================================

@app.route('/api/analyze/job', methods=['POST'])
@jwt_required()
def analyze_job():
    """Analyze job posting for fraud and bias"""
    try:
        print("📥 Received job analysis request")
        data = request.get_json()
        
        if not data or 'job_text' not in data:
            print("❌ No job text provided")
            return jsonify({'error': 'No job text provided'}), 400
        
        job_text = data.get('job_text')
        print(f"📝 Job text length: {len(job_text)} characters")
        
        if not job_text or len(job_text.strip()) < 50:
            print("❌ Job text too short")
            return jsonify({'error': 'Job text too short (minimum 50 characters)'}), 400
        
        # Run fraud detection
        print("🔍 Running fraud detection...")
        fraud_result = fraud_detector.analyze(job_text)
        print(f"✅ Fraud result: {fraud_result}")
        
        # Run bias detection
        print("⚖️ Running bias detection...")
        bias_result = bias_detector.analyze(job_text)
        print(f"✅ Bias result: {bias_result}")
        
        # Extract skills
        print("🎯 Extracting skills...")
        skills_data = skill_matcher.extract_skills(job_text)
        skills = skills_data.get('by_category', {})
        print(f"✅ Skills extracted: {len(skills)} categories")
        
        response_data = {
            'success': True,
            'fraud_analysis': fraud_result,
            'bias_analysis': bias_result,
            'required_skills': skills
        }
        print(f"📤 Sending response: {response_data}")
        
        return jsonify(response_data), 200
        
    except Exception as e:
        print(f"❌ Error in analyze_job: {str(e)}")
        import traceback
        traceback.print_exc()
        return jsonify({'error': str(e)}), 500

# ============================================================================
# Resume Analysis Endpoints
# ============================================================================

@app.route('/api/analyze/resume', methods=['POST'])
@jwt_required()
def analyze_resume():
    """Analyze resume from text or file upload"""
    try:
        resume_text = None
        
        # Check if file upload
        if 'file' in request.files:
            file = request.files['file']
            
            if file.filename == '':
                return jsonify({'error': 'No file selected'}), 400
            
            if not allowed_file(file.filename):
                return jsonify({'error': 'Invalid file type. Allowed: txt, pdf, docx'}), 400
            
            # Save file temporarily
            filename = secure_filename(file.filename)
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(filepath)
            
            # Extract text based on file type
            ext = filename.rsplit('.', 1)[1].lower()
            
            try:
                if ext == 'pdf':
                    resume_text = extract_text_from_pdf(filepath)
                elif ext == 'docx':
                    resume_text = extract_text_from_docx(filepath)
                else:  # txt
                    with open(filepath, 'r', encoding='utf-8') as f:
                        resume_text = f.read()
            finally:
                # Clean up temporary file
                if os.path.exists(filepath):
                    os.remove(filepath)
        
        # Check if text provided directly
        elif request.is_json:
            data = request.get_json()
            resume_text = data.get('resume_text')
        
        if not resume_text or len(resume_text.strip()) < 100:
            return jsonify({'error': 'Resume text too short (minimum 100 characters)'}), 400
        
        # Analyze resume
        analysis_result = resume_analyzer.analyze(resume_text)
        
        return jsonify({
            'success': True,
            'analysis': analysis_result
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ============================================================================
# Skill Matching Endpoints
# ============================================================================

@app.route('/api/analyze/skills', methods=['POST'])
@jwt_required()
def match_skills():
    """Match skills between job posting and resume"""
    try:
        print("📥 Received skill matching request")
        data = request.get_json()
        
        if not data:
            print("❌ No data provided")
            return jsonify({'error': 'No data provided'}), 400
        
        job_text = data.get('job_text')
        resume_text = data.get('resume_text')
        
        if not all([job_text, resume_text]):
            print("❌ Missing job_text or resume_text")
            return jsonify({'error': 'Both job_text and resume_text are required'}), 400
        
        if len(job_text.strip()) < 50 or len(resume_text.strip()) < 100:
            print(f"❌ Text too short: Job={len(job_text)}, Resume={len(resume_text)}")
            return jsonify({'error': 'Text too short'}), 400
        
        # Match skills
        print("🔄 Matching skills...")
        match_result = skill_matcher.match_skills(job_text, resume_text)
        print(f"✅ Match result keys: {list(match_result.keys())}")
        
        response = {
            'success': True,
            'match_result': match_result
        }
        print(f"📤 Sending response keys: {list(response.keys())}")
        
        return jsonify(response), 200
        
    except Exception as e:
        print(f"❌ Error in match_skills: {str(e)}")
        import traceback
        traceback.print_exc()
        return jsonify({'error': str(e)}), 500

# ============================================================================
# Health Check
# ============================================================================

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'service': 'JobShieldAI API',
        'version': '2.0.0'
    }), 200

# ============================================================================
# Error Handlers
# ============================================================================

@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Endpoint not found'}), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({'error': 'Internal server error'}), 500

@jwt.expired_token_loader
def expired_token_callback(jwt_header, jwt_payload):
    return jsonify({
        'error': 'Token has expired',
        'message': 'Please login again'
    }), 401

@jwt.invalid_token_loader
def invalid_token_callback(error):
    return jsonify({
        'error': 'Invalid token',
        'message': 'Please login again'
    }), 401

@jwt.unauthorized_loader
def missing_token_callback(error):
    return jsonify({
        'error': 'Authorization required',
        'message': 'Please login to access this resource'
    }), 401

# ============================================================================
# Run Application
# ============================================================================

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    debug = os.environ.get('FLASK_ENV') == 'development'
    
    print(f"\n{'='*60}")
    print(f"🛡️  JobShieldAI Backend API")
    print(f"{'='*60}")
    print(f"Server running on: http://localhost:{port}")
    print(f"Debug mode: {debug}")
    print(f"{'='*60}\n")
    
    app.run(host='0.0.0.0', port=port, debug=debug)
