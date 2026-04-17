# Client Setup Guide (Windows)

This repository already includes:
- Dataset: Crop_recommendation.csv
- Trained model files:
  - backend/randomforest_model.pkl
  - backend/scaler.pkl
  - backend/label_encoder.pkl

## 1. Prerequisites
- Python 3.10+ installed
- Node.js 18+ installed
- Git installed

## 2. Clone Project
```powershell
git clone https://github.com/Sagar-Bawankule/crop_mini_project.git
cd crop_mini_project
```

## 3. Backend Setup
```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python main.py
```

Backend should run at:
- http://localhost:8000
- Health check: http://localhost:8000/health

## 4. Frontend Setup (new terminal)
```powershell
cd frontend
npm install
```

Create frontend/.env with:
```env
REACT_APP_API_URL=http://localhost:8000
REACT_APP_ENVIRONMENT=development
```

Start frontend:
```powershell
npm start
```

Frontend should run at:
- http://localhost:3000

## 5. Quick Run Check
1. Open http://localhost:3000
2. Confirm API status shows Connected
3. Enter sample soil values and submit
4. Verify recommendations are returned

## 6. Common Issues
- If backend not starting: ensure venv is activated and requirements are installed.
- If frontend shows backend disconnected: ensure backend is running on port 8000.
- If PowerShell blocks scripts:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
```

## 7. Production Hint
Do not commit real API keys. Keep secrets in deployment environment variables.
