# 🛡️ JobShieldAI v2.0

**AI-Powered Job Posting Fraud & Bias Detection**

JobShieldAI has been completely rebuilt with a modern tech stack for better performance, scalability, and user experience.

## 🆕 What's New in v2.0

- **Modern Tech Stack**: Next.js 14 + Flask REST API
- **Premium UI**: Glassmorphism design with smooth animations
- **Dark Mode**: Full light/dark theme support
- **Better Performance**: Faster load times and smoother interactions
- **API-First**: RESTful API for easy integration
- **TypeScript**: Type-safe frontend development

## ✨ Features

### 🔍 Fraud Detection
- Analyzes job postings for scam indicators
- Identifies suspicious patterns and red flags
- Provides risk scoring (0-100)
- Detects unrealistic claims and urgency tactics

### ⚖️ Bias Detection
- Scans for discriminatory language
- Identifies age, gender, racial, and disability bias
- Provides specific recommendations for inclusive language
- Ensures equal opportunity compliance

### 🎯 Skill Matching
- Extracts skills from job postings and resumes
- Calculates match percentage
- Identifies skill gaps
- Provides category-wise analysis

### 📄 Resume Analysis
- Evaluates resume quality (0-100 score)
- Checks ATS (Applicant Tracking System) compatibility
- Analyzes completeness of sections
- Provides actionable improvement suggestions

## 🚀 Installation

### Prerequisites
- Python 3.8 or higher
- Node.js 18 or higher
- npm or yarn

### Backend Setup

1. **Navigate to backend directory**
   ```bash
   cd backend
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   venv\Scripts\activate  # Windows
   # source venv/bin/activate  # Mac/Linux
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   ```bash
   copy .env.example .env
   # Edit .env and set your secret keys
   ```

5. **Run the backend server**
   ```bash
   python app.py
   ```
   
   Backend will run on `http://localhost:5000`

### Frontend Setup

1. **Navigate to frontend directory**
   ```bash
   cd frontend
   ```

2. **Install dependencies**
   ```bash
   npm install
   ```

3. **Run the development server**
   ```bash
   npm run dev
   ```
   
   Frontend will run on `http://localhost:3000`

## 💻 Usage

1. **Start both servers** (backend and frontend)
2. **Open browser** and navigate to `http://localhost:3000`
3. **Create an account** or login
4. **Use the features**:
   - **Job Analyzer**: Paste a job posting to analyze for fraud and bias
   - **Resume Analyzer**: Upload or paste your resume for quality analysis
   - **Skill Matcher**: Compare your skills with job requirements

## 📁 Project Structure

```
JobShieldAI/
├── backend/                    # Flask REST API
│   ├── app.py                 # Main Flask application
│   ├── requirements.txt       # Python dependencies
│   ├── .env.example          # Environment variables template
│   └── .gitignore
│
├── frontend/                   # Next.js Application
│   ├── app/                   # Next.js 14 App Router
│   │   ├── layout.tsx        # Root layout
│   │   ├── page.tsx          # Home page
│   │   ├── login/            # Login page
│   │   ├── job-analyzer/     # Job analysis page
│   │   ├── resume-analyzer/  # Resume analysis page
│   │   └── skill-matcher/    # Skill matching page
│   ├── components/           # Reusable components
│   │   ├── Navbar.tsx
│   │   └── ThemeToggle.tsx
│   ├── lib/                  # Utilities
│   │   ├── api.ts           # API client
│   │   ├── auth.ts          # Authentication
│   │   └── ThemeProvider.tsx
│   ├── styles/
│   │   └── globals.css      # Global styles
│   ├── package.json
│   └── .env.local
│
├── models/                     # ML Models (shared)
│   ├── fraud_detector.py
│   ├── bias_detector.py
│   ├── resume_analyzer.py
│   └── skill_matcher.py
│
├── utils/                      # Utilities (shared)
│   ├── auth.py
│   ├── text_processor.py
│   └── feature_extractor.py
│
├── data/                       # Data files
│   └── users.json
│
└── README.md                   # This file
```

## 🧠 ML Models & Datasets

### 1. Fraud Detection Model �️
- **Type**: Ensemble Classifier (Machine Learning + Rule-Based)
- **Algorithms**: 
  - **Random Forest**: For robust feature classification
  - **XGBoost**: Gradient boosting for high accuracy
  - **Rule-Based System**: Regex patterns for immediate red flags (urgent language, suspicious contact info)
- **Training Data**: 
  - **17,880 real job postings** from Kaggle's "Real or Fake Job Postings" dataset
  - 866 confirmed fraudulent cases for supervision
- **Features**: TF-IDF vectors, caps ratio, contact info checks, salary realism, urgency indicators
- **Accuracy**: **98.1%** on test set

### 2. Bias Detection Model ⚖️
- **Type**: Hybrid NLP Classifier
- **Algorithm**: Logistic Regression with TF-IDF Vectorization
- **Purpose**: Detects discriminatory language across 4 categories:
  - **Age Bias**: "young", "energetic", "digital native"
  - **Gender Bias**: "ninja", "rockstar", gendered pronouns
  - **Racial Bias**: "native speaker", "cultural fit"
  - **Disability Bias**: "able-bodied", "carry 50lbs"
- **Training Data**: Annotated dataset of bias phrases and neutral job descriptions
- **Output**: Bias score (0-100), severity level, and inclusive alternatives

### 3. Resume Quality Analyzer 📄
- **Type**: Scoring Engine & Parser
- **Algorithm**: Statistical Text Analysis
- **Training Data**: **29,783 resumes** from Kaggle dataset
- **Metrics**: 
  - Section completeness (Summary, Experience, Education, Skills)
  - Skill density and variety
  - ATS compatibility checks (formatting, keywords)
  - Length and readability analysis

### 4. Skill Matching Engine 🎯
- **Type**: Semantic Keyword Matcher
- **Algorithm**: Dictionary-based extraction with semantic expansion
- **Database**: **276MB combined skill dataset** from resumes, job postings, and O*NET data
- **Capabilities**: 
  - Extracts 100+ technical and soft skills
  - Matches resume skills against job requirements
  - Categorizes skills (Programming, Data Science, Soft Skills, etc.)
  - Identifies critical missing skills

## 🔧 Technologies Used

### Backend (API)
- **Python 3.8+**
- **Flask**: REST API framework
- **scikit-learn & XGBoost**: ML model training and inference
- **NLTK & Spacy**: Natural Language Processing
- **Pandas/NumPy**: Data manipulation
- **Flask-JWT-Extended**: Secure authentication

### Frontend (UI)
- **React 18**: Component-based UI library
- **Vite**: Next-generation build tool
- **TypeScript**: Type-safe development
- **Tailwind CSS**: Utility-first styling
- **Framer Motion**: Smooth interface animations

## 🎨 UI Design

- **Glassmorphism Effects**: Modern frosted glass aesthetic
- **Gradient Backgrounds**: Dynamic color schemes
- **Smooth Animations**: Fade-in, slide-up, and hover effects
- **Dark Mode**: Full theme switching support
- **Responsive Design**: Works on all screen sizes
- **Premium Typography**: Inter font family

## 🔐 Security

- **JWT Authentication**: Secure token-based auth
- **Password Hashing**: bcrypt for password security
- **CORS Protection**: Configured for frontend-backend communication
- **Input Validation**: Server-side validation for all inputs

## 📊 API Endpoints

### Authentication
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - Login user
- `GET /api/auth/me` - Get current user
- `POST /api/auth/logout` - Logout user

### Analysis
- `POST /api/analyze/job` - Analyze job posting
- `POST /api/analyze/resume` - Analyze resume
- `POST /api/analyze/skills` - Match skills

### Health
- `GET /api/health` - Health check

## 🚧 Development

### Running in Development Mode

**Backend:**
```bash
cd backend
set FLASK_ENV=development  # Windows
# export FLASK_ENV=development  # Mac/Linux
python app.py
```

**Frontend:**
```bash
cd frontend
npm run dev
```

### Building for Production

**Frontend:**
```bash
cd frontend
npm run build
npm start
```

## 🔮 Future Enhancements

- [ ] Add email verification
- [ ] Implement password reset
- [ ] Add job board integration
- [ ] Create browser extension
- [ ] Add batch analysis
- [ ] Implement user history tracking
- [ ] Add more ML models
- [ ] Multi-language support

## 📝 License

This project is open source and available for educational and personal use.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit issues or pull requests.

## 📧 Contact

For questions or feedback, please open an issue on the repository.

---

**Made with ❤️ by JobShieldAI | Protecting job seekers with AI**

*Powered by Machine Learning • Privacy-First • Open Source*
