#!/bin/bash
echo "╔════════════════════════════════════╗"
echo "║   AdROI | Cost-Aware AI            ║"
echo "║   Author: Sathish B                ║"
echo "║   95% Accuracy Engine               ║"
echo "╚════════════════════════════════════╝"
# Start backend
echo "Starting Backend (Port 8081)..."
cd backend
source venv/bin/activate 2>/dev/null || python -m venv venv && source venv/bin/activate
pip install -q -r requirements.txt
uvicorn app.main:app --reload --port 8081 &
BACKEND_PID=$!
# Start frontend
echo "Starting Frontend (Port 5173)..."
cd ../frontend
npm install --silent
npm run dev &
FRONTEND_PID=$!
echo ""
echo "✅ Application Running:"
echo "   Frontend: http://localhost:5173"
echo "   Backend:  http://localhost:8081"
echo "   API Docs: http://localhost:8081/docs"
echo ""
echo "Press Ctrl+C to stop all services"
# Wait and handle shutdown
trap "kill $BACKEND_PID $FRONTEND_PID 2>/dev/null" EXIT
wait
#!/usr/bin/env bash
set -e
# Start backend (FastAPI) and frontend (Vite). Adjust commands as needed.
# From project root: ./launch.sh

echo "Starting backend on http://localhost:8081"
cd backend
# Install Python deps if missing (optional)
# pip install -r requirements.txt
uvicorn app.main:app --reload --port 8081 &
BACKEND_PID=$!

cd ../frontend
if [ -f package.json ]; then
  echo "Starting frontend on http://localhost:5173"
  # npm install
  npm run dev
else
  echo "No frontend package.json found. Skipping frontend start."
fi

# Cleanup on exit
trap "echo 'Stopping backend'; kill $BACKEND_PID" EXIT
