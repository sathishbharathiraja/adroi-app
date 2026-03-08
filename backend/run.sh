#!/bin/bash
echo "Starting AdROI Backend on Port 8081..."
cd backend
pip install -r requirements.txt
python -m uvicorn app.main:app --reload --port 8081
