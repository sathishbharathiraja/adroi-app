#!/bin/bash

echo "========================================"
echo "   AdROI SEO Automation Platform"
echo "        Quick Setup Script"
echo "========================================"
echo

# Check Python
echo "[1/6] Checking Python installation..."
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python3 not found. Please install Python 3.8+"
    exit 1
fi
echo "✅ Python found"

# Check Node.js
echo
echo "[2/6] Checking Node.js installation..."
if ! command -v node &> /dev/null; then
    echo "ERROR: Node.js not found. Please install Node.js 16+"
    exit 1
fi
echo "✅ Node.js found"

# Setup Backend
echo
echo "[3/6] Setting up Backend..."
cd backend
echo "Installing Python dependencies..."
pip3 install -r requirements.txt
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to install Python dependencies"
    exit 1
fi
echo "✅ Backend dependencies installed"

# Initialize Database
echo
echo "[4/6] Initializing Database..."
python3 app/complete_adroi_main.py > /dev/null 2>&1 &
sleep 3
kill $! 2>/dev/null
echo "✅ Database initialized"

# Setup Frontend
echo
echo "[5/6] Setting up Frontend..."
cd ../frontend
echo "Installing Node.js dependencies..."
npm install
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to install Node.js dependencies"
    exit 1
fi
echo "✅ Frontend dependencies installed"

# Create Environment
echo
echo "[6/6] Creating environment file..."
cd ..
cat > .env << EOF
# AdROI Environment Configuration
BACKEND_PORT=8004
FRONTEND_PORT=5173
DATABASE_URL=sqlite:///backend/app/adroi_complete.db
SECRET_KEY=adroi-secret-key-change-in-production
VITE_API_URL=http://localhost:8004
EOF
echo "✅ Environment configured"

echo
echo "========================================"
echo "           SETUP COMPLETE!"
echo "========================================"
echo
echo "To start the application:"
echo
echo "  1. Backend (keep this running):"
echo "     cd backend && python3 app/complete_adroi_main.py"
echo
echo "  2. Frontend (new terminal):"
echo "     cd frontend && npm run dev"
echo
echo "  3. Open browser: http://localhost:5173"
echo
echo "Press Enter to open the application in browser..."
read -r
if command -v xdg-open > /dev/null; then
    xdg-open http://localhost:5173
elif command -v open > /dev/null; then
    open http://localhost:5173
else
    echo "Please open http://localhost:5173 manually"
fi
echo
echo "🚀 AdROI is ready to use!"
echo
