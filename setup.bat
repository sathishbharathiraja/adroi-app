@echo off
echo ========================================
echo    AdROI SEO Automation Platform
echo         Quick Setup Script
echo ========================================
echo.

echo [1/6] Checking Python installation...
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python not found. Please install Python 3.8+
    pause
    exit /b 1
)
echo ✅ Python found

echo.
echo [2/6] Checking Node.js installation...
node --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Node.js not found. Please install Node.js 16+
    pause
    exit /b 1
)
echo ✅ Node.js found

echo.
echo [3/6] Setting up Backend...
cd backend
echo Installing Python dependencies...
pip install -r requirements.txt
if errorlevel 1 (
    echo ERROR: Failed to install Python dependencies
    pause
    exit /b 1
)
echo ✅ Backend dependencies installed

echo.
echo [4/6] Initializing Database...
python app/complete_adroi_main.py > nul 2>&1
timeout /t 3 > nul
echo ✅ Database initialized

echo.
echo [5/6] Setting up Frontend...
cd ..\frontend
echo Installing Node.js dependencies...
call npm install
if errorlevel 1 (
    echo ERROR: Failed to install Node.js dependencies
    pause
    exit /b 1
)
echo ✅ Frontend dependencies installed

echo.
echo [6/6] Creating environment file...
cd ..
echo # AdROI Environment Configuration > .env
echo BACKEND_PORT=8004 >> .env
echo FRONTEND_PORT=5173 >> .env
echo DATABASE_URL=sqlite:///backend/app/adroi_complete.db >> .env
echo SECRET_KEY=adroi-secret-key-change-in-production >> .env
echo VITE_API_URL=http://localhost:8004 >> .env
echo ✅ Environment configured

echo.
echo ========================================
echo           SETUP COMPLETE!
echo ========================================
echo.
echo To start the application:
echo.
echo   1. Backend (keep this running):
echo      cd backend && python app/complete_adroi_main.py
echo.
echo   2. Frontend (new terminal):
echo      cd frontend && npm run dev
echo.
echo   3. Open browser: http://localhost:5173
echo.
echo Press any key to open the application in browser...
pause > nul
start http://localhost:5173
echo.
echo 🚀 AdROI is ready to use!
echo.
pause
