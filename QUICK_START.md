# ⚡ AdROI Quick Start Guide

## 🚀 3 Steps to Run AdROI Anywhere

### Step 1: Clone & Setup
```bash
git clone https://github.com/sathishbharathiraja/adroi-app.git
cd adroi-app

# Windows
setup.bat

# Linux/Mac
chmod +x setup.sh && ./setup.sh
```

### Step 2: Start Services
```bash
# Terminal 1 - Backend
cd backend
python app/complete_adroi_main.py

# Terminal 2 - Frontend
cd frontend  
npm run dev
```

### Step 3: Access App
🌐 **Open**: http://localhost:5173

---

## 🎯 What You Get

### ✅ SEO Automation Features
- **50+ AI Keywords** per analysis
- **SEO Score** (0-100) with recommendations
- **Content Gap Analysis** 
- **Competitor Tracking**

### ✅ Agency Management
- **Multi-Client Dashboard**
- **Bulk Keyword Generation**
- **CPC & Profit Tracking**
- **Automated Reports**

### ✅ Campaign Tools
- **Easy Campaign Wizard**
- **AI Ad Generator**
- **Performance Analytics**
- **Budget Optimizer**

---

## 📱 Access Points

| Service | URL | Description |
|---------|-----|-------------|
| **Main App** | http://localhost:5173 | Frontend Application |
| **Backend API** | http://localhost:8004 | REST API |
| **API Docs** | http://localhost:8004/docs | Swagger Documentation |

---

## 🔧 Default Credentials

**Login**: `admin@adroi.com`  
**Password**: `admin123`

---

## 🐳 Docker Option (Alternative)

```bash
# One command setup
docker-compose up -d

# Access app
http://localhost:5173
```

---

## 📊 System Requirements

- **RAM**: 4GB minimum
- **Storage**: 2GB free space
- **Python**: 3.8+
- **Node.js**: 16+

---

## 🆘 Quick Help

### Port Issues?
```bash
# Change ports in .env file
BACKEND_PORT=8005
FRONTEND_PORT=3000
```

### Database Reset?
```bash
# Delete and recreate
rm backend/app/*.db
python backend/app/complete_adroi_main.py
```

### Dependencies Issue?
```bash
# Fresh install
rm -rf node_modules venv
pip install -r backend/requirements.txt
npm install
```

---

## 🎉 Ready in 2 Minutes!

1. **Clone** → `git clone`
2. **Setup** → `setup.bat` (or `setup.sh`)
3. **Run** → Two terminal commands
4. **Access** → http://localhost:5173

**🚀 Your SEO Automation Platform is LIVE!**

---

## 📞 Need Help?

- **Documentation**: [DEPLOYMENT_GUIDE.md](./DEPLOYMENT_GUIDE.md)
- **Issues**: [GitHub Issues](https://github.com/sathishbharathiraja/adroi-app/issues)
- **Features**: Full SEO automation + Agency management

**Start optimizing your SEO campaigns today!** 🎯
