# ⚠️ Important: How to Run the New Application

## The Issue You Encountered

You ran `python app.py` from the root directory, which executed the **old Streamlit version**. 

The new application has **two separate parts**:
1. **Backend** (Flask API) in `backend/` folder
2. **Frontend** (Next.js) in `frontend/` folder

## ✅ Correct Way to Run

### Step 1: Wait for Dependencies to Install

The backend dependencies are currently installing (this takes 5-10 minutes due to large ML libraries like PyTorch and Transformers).

**Current status**: Installing in background - you'll see it finish in your terminal.

### Step 2: Start Backend Server

Once the pip install completes, run:

```bash
cd backend
venv\Scripts\activate
python app.py
```

You should see:
```
============================================================
🛡️  JobShieldAI Backend API
============================================================
Server running on: http://localhost:5000
Debug mode: True
============================================================
```

**Keep this terminal open!**

### Step 3: Start Frontend Server (New Terminal)

Open a **second terminal** and run:

```bash
cd frontend
npm run dev
```

You should see:
```
  ▲ Next.js 14.x.x
  - Local:        http://localhost:3000
```

### Step 4: Access the Application

Open your browser and go to: **http://localhost:3000**

## 📝 Summary

- **Old Streamlit app**: `app.py` in root folder (don't use this anymore)
- **New Flask backend**: `backend/app.py` (run on port 5000)
- **New Next.js frontend**: `frontend/` (run on port 3000)

Both servers must be running simultaneously!

## 🔧 If You Get Errors

If the backend fails to start due to missing dependencies, the installation might still be running. Check the terminal where you ran `pip install -r requirements.txt`.

Once it completes (you'll see "Successfully installed..."), try starting the backend again.
