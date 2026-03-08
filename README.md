# adroi-app

Minimal scaffold for `adroi-app` — FastAPI backend (port 8081) and Vite React frontend (port 5173).

Quick start

1. Backend

```bash
python -m venv .venv
source .venv/bin/activate  # or .venv\\Scripts\\activate on Windows
pip install -r backend/requirements.txt
cd backend
uvicorn app.main:app --reload --port 8081
```

2. Frontend

```bash
cd frontend
npm install
npm run dev
```

The repository contains a small `data/generate_data.py` to synthesize training data.
