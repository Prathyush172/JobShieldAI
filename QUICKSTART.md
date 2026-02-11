# Quick Start Guide

## Running JobShieldAI v2.0

### 1. Start the Backend (Terminal 1)

```bash
cd c:\Users\raopr\Downloads\JobShieldAI\backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

The backend will start on http://localhost:5000

### 2. Start the Frontend (Terminal 2)

```bash
cd c:\Users\raopr\Downloads\JobShieldAI\frontend
npm run dev
```

The frontend will start on http://localhost:3000

### 3. Access the Application

Open your browser and go to: **http://localhost:3000**

### First Time Setup

1. Click "Create Account" tab
2. Fill in your details:
   - Full Name
   - Email
   - Password
3. Click "Create Account"
4. Switch to "Login" tab
5. Login with your credentials

### Using the Features

- **Home**: Overview and statistics
- **Job Analyzer**: Paste a job posting to check for fraud and bias
- **Resume Analyzer**: Upload or paste your resume for analysis
- **Skill Matcher**: Compare your skills with job requirements

### Theme Toggle

Click the sun/moon icon in the top right to switch between light and dark modes!

---

**Note**: Make sure both backend and frontend are running simultaneously for the app to work properly.
