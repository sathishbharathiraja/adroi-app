# 🚀 AdROI Deployment Guide
## Run This Project in Another App/Location

### 📋 Prerequisites
- Python 3.8+
- Node.js 16+
- Git
- 4GB RAM minimum
- 2GB storage space

---

## 🛠️ Method 1: Quick Setup (Recommended)

### Step 1: Clone the Repository
```bash
git clone https://github.com/sathishbharathiraja/adroi-app.git
cd adroi-app
```

### Step 2: Run Setup Script
```bash
# Windows
setup.bat

# Linux/Mac
chmod +x setup.sh && ./setup.sh
```

### Step 3: Launch Application
```bash
# Backend
cd backend
python app/complete_adroi_main.py

# Frontend (new terminal)
cd frontend
npm run dev
```

---

## 🛠️ Method 2: Manual Setup

### Backend Setup
```bash
# 1. Install Python dependencies
cd backend
pip install -r requirements.txt

# 2. Install ML models (auto-created on first run)
python app/complete_adroi_main.py

# 3. Start backend server
python app/complete_adroi_main.py
```

### Frontend Setup
```bash
# 1. Install Node.js dependencies
cd frontend
npm install

# 2. Start development server
npm run dev
```

---

## 🐳 Method 3: Docker Deployment

### Using Docker Compose (Easiest)
```bash
# Build and run everything
docker-compose up -d

# View logs
docker-compose logs -f

# Stop services
docker-compose down
```

### Manual Docker Build
```bash
# Build backend
docker build -t adroi-backend ./backend

# Build frontend  
docker build -t adroi-frontend ./frontend

# Run containers
docker run -p 8004:8004 adroi-backend
docker run -p 5173:5173 adroi-frontend
```

---

## 🔧 Configuration

### Environment Variables
Create `.env` file in project root:
```env
# Backend
BACKEND_PORT=8004
DATABASE_URL=sqlite:///backend/app/adroi_complete.db
SECRET_KEY=your-secret-key-here

# Frontend
VITE_API_URL=http://localhost:8004
VITE_APP_NAME=AdROI
```

### Port Configuration
- **Backend**: http://localhost:8004 (configurable)
- **Frontend**: http://localhost:5173 (configurable)

---

## 🌐 Access Points

Once running, access the application at:
- **Main App**: http://localhost:5173
- **Backend API**: http://localhost:8004
- **API Docs**: http://localhost:8004/docs

---

## 📱 Features Available

### ✅ SEO Automation
- Website analysis
- Keyword generation (50+ keywords)
- SEO scoring and recommendations
- Content gap analysis

### ✅ Agency Management
- Multi-client dashboard
- Bulk keyword generation
- CPC tracking and monitoring
- Profit/ROI analysis
- Automated client reporting

### ✅ Campaign Management
- Easy campaign wizard
- AI-powered ad generation
- Performance tracking
- Budget optimization

---

## 🔍 Troubleshooting

### Common Issues

#### 1. Port Already in Use
```bash
# Find process using port
netstat -ano | findstr :8004  # Windows
lsof -i :8004                 # Linux/Mac

# Kill process
taskkill /PID <PID> /F        # Windows
kill -9 <PID>                 # Linux/Mac
```

#### 2. Python Dependencies
```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

# Install requirements
pip install -r backend/requirements.txt
```

#### 3. Node.js Dependencies
```bash
# Clear npm cache
npm cache clean --force

# Delete node_modules and reinstall
rm -rf node_modules package-lock.json
npm install
```

#### 4. Database Issues
```bash
# Delete and recreate database
rm backend/app/*.db
python backend/app/complete_adroi_main.py
```

---

## 🚀 Production Deployment

### Environment Setup
```bash
# Production dependencies
pip install -r backend/requirements_production.txt

# Production build
cd frontend
npm run build

# Serve with production server
npm run preview
```

### Security Considerations
- Change default SECRET_KEY
- Use HTTPS in production
- Set up proper CORS origins
- Enable database authentication

---

## 📞 Support

### Getting Help
1. Check this guide first
2. Review error logs in console
3. Check GitHub Issues: https://github.com/sathishbharathiraja/adroi-app/issues
4. Create new issue with details

### Log Locations
- **Backend logs**: Console output
- **Frontend logs**: Browser dev console
- **Database**: `backend/app/*.db` files

---

## 🎯 Quick Start Summary

```bash
# 1. Clone
git clone https://github.com/sathishbharathiraja/adroi-app.git
cd adroi-app

# 2. Setup (Windows)
setup.bat

# 3. Run
# Terminal 1: Backend
cd backend && python app/complete_adroi_main.py

# Terminal 2: Frontend  
cd frontend && npm run dev

# 4. Access
# Open http://localhost:5173
```

**🎉 Your AdROI SEO Automation Platform is ready!**
