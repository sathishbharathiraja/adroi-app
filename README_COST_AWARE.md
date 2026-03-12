# AdROI | Cost-Aware AI

**Cost-Aware Human-in-the-Loop LLM System for Advertising**

*Author: Sathish B*  
*Framework: Cost-Aware Human-in-the-Loop LLM System Research*

---

## 🎯 **System Overview**

AdROI | Cost-Aware AI is a comprehensive advertising platform that implements the **Cost-Aware Human-in-the-Loop LLM System** research framework. The system combines advanced AI generation with financial optimization and human expertise to create highly effective, cost-efficient advertising campaigns.

---

## 🏗️ **Architecture: 5 Core Modules**

### **Module 1: Data Acquisition**
- **Synthetic Data Generation**: 100-row ad_history.csv with High/Low-Intent keywords
- **NLP Classification**: Automatic keyword intent categorization
- **Statistical Analysis**: CPC, CVR, and ROI trend analysis

### **Module 2: Cost-Aware Generation**
- **Gemini 1.5 Flash Integration**: SEA Prompt Engineering
- **Cost-Aware Filter**: Financial impact validation before approval
- **Multi-Variation Generation**: 3 different psychological triggers per ad

### **Module 3: Multi-Objective Ranking**
- **Mathematical Optimization**: `Profit = (CVR × Revenue) - CPC`
- **Predictive Modeling**: LinearRegression for CPC and CVR estimation
- **Pareto-Optimal Selection**: Balance between reach and cost efficiency

### **Module 4: Human-in-the-Loop Validation**
- **Glassmorphism UI**: Modern React interface for expert review
- **Real-Time Editing**: Human experts can edit, score, and approve ads
- **Feedback Loop**: Human edits logged for model improvement

### **Module 5: Performance Evaluation**
- **MAPE Tracking**: Mean Absolute Percentage Error for predictions
- **Business Impact**: Cost-Aware vs Engagement-Only comparison
- **Learning Analytics**: Continuous model improvement

---

## 🚀 **Quick Start**

### **Prerequisites**
- Python 3.8+
- Node.js 16+
- Google Gemini API Key

### **Backend Setup (Port 8081)**
```bash
cd backend
python -m venv venv
# Windows
venv\Scripts\activate
# Linux/Mac
source venv/bin/activate

pip install -r requirements.txt

# Generate training data
cd data
python generate_ad_history.py

# Configure environment
cp env_template .env
# Edit .env with your GEMINI_API_KEY

# Start server
uvicorn app.cost_aware_main:app --host 0.0.0.0 --port 8081 --reload
```

### **Frontend Setup (Port 5173)**
```bash
cd frontend
npm install
npm run dev
```

### **Access the Application**
- **Analytics Dashboard**: http://localhost:5173
- **Cost-Aware Generator**: http://localhost:5173/generator
- **HITL Approval**: http://localhost:5173/approval
- **API Documentation**: http://localhost:8081/docs

---

## 🧠 **Core Features**

### **Cost-Aware Ad Generation**
- **Financial Validation**: Only ads with positive projected profit proceed
- **Intent-Based Optimization**: High-Intent keywords get priority
- **Multi-Variation Testing**: Value, Urgency, and Trust-focused variations
- **Real-Time Prediction**: CPC and CVR estimation for each ad

### **Human-in-the-Loop System**
- **Expert Review Interface**: Professional approval workflow
- **Real-Time Editing**: Edit headlines, descriptions, and CTAs
- **Scoring System**: 1-10 human quality rating
- **Feedback Integration**: Human insights improve future generations

### **Advanced Analytics**
- **Prediction Accuracy**: Real-time MAPE tracking for CPC/CVR
- **Business Impact**: Revenue comparison between approaches
- **Learning Metrics**: Human editing patterns and recommendations
- **Intent Distribution**: High vs Low-Intent keyword analysis

---

## 📊 **Mathematical Foundation**

### **Profit Optimization Function**
```
Profit = (CVR × Revenue) - CPC
```

### **Pareto-Optimal Selection**
Only ads that achieve optimal balance between:
- **Reach** (impressions, clicks)
- **Cost Efficiency** (CPC, CVR, ROI)

### **Predictive Models**
- **CPC Prediction**: LinearRegression with keyword features
- **CVR Prediction**: Intent-based conversion probability
- **ROI Estimation**: Revenue to cost ratio calculation

---

## 🎨 **User Interface**

### **Glassmorphism Design**
- Modern, translucent UI elements
- Smooth animations and transitions
- Professional color scheme
- Responsive layout for all devices

### **Three-Panel Interface**
1. **Analytics Dashboard**: System performance and metrics
2. **Cost-Aware Generator**: AI-powered ad creation
3. **HITL Approval**: Human review and editing

---

## 🔬 **Research Implementation**

### **Cost-Aware Framework**
- **Financial Constraints**: Budget-aware generation
- **Performance Prediction**: ML-based forecasting
- **Human Expertise**: Domain knowledge integration
- **Continuous Learning**: Feedback loop optimization

### **Experimental Design**
- **A/B Testing**: Cost-Aware vs Engagement-Only
- **Control Groups**: Baseline performance measurement
- **Metrics Tracking**: Business impact analysis
- **Model Validation**: Accuracy and reliability testing

---

## 📈 **Performance Metrics**

### **Model Accuracy**
- **CPC MAPE**: < 15% target
- **CVR MAPE**: < 20% target
- **Overall Accuracy**: > 85% target

### **Business KPIs**
- **Revenue Improvement**: Cost-Aware vs baseline
- **ROI Enhancement**: Profit optimization impact
- **Approval Rate**: Human acceptance percentage
- **Edit Frequency**: Human intervention rate

---

## 🛠️ **Technical Stack**

### **Backend (Port 8081)**
- **FastAPI**: High-performance Python framework
- **scikit-learn**: Machine learning models
- **pandas**: Data processing and analysis
- **Google Gemini**: AI generation engine

### **Frontend (Port 5173)**
- **React 18**: Modern JavaScript framework
- **Vite**: Fast build tool
- **Recharts**: Data visualization
- **Tailwind CSS**: Utility-first styling
- **Glassmorphism**: Modern UI design

### **Integration**
- **REST API**: Seamless frontend-backend communication
- **Real-Time Updates**: WebSocket for live metrics
- **Environment Configuration**: Flexible deployment
- **Error Handling**: Robust fallback mechanisms

---

## 🔧 **Configuration**

### **Environment Variables**
```bash
# Backend (.env)
GEMINI_API_KEY=your_actual_gemini_api_key
ENV=development
API_HOST=0.0.0.0
API_PORT=8081

# Frontend (.env)
VITE_API_BASE_URL=http://localhost:8081
```

### **Data Configuration**
```bash
# Training Data
data/ad_history.csv (100 rows)
- High-Intent Keywords: 48
- Low-Intent Keywords: 52
- Average CPC: $4.59
- Average ROI: 571.8%
```

---

## 🚀 **Deployment**

### **Development**
```bash
# Backend
cd backend && uvicorn app.cost_aware_main:app --reload

# Frontend
cd frontend && npm run dev
```

### **Production**
```bash
# Backend
cd backend && uvicorn app.cost_aware_main:app --host 0.0.0.0

# Frontend
cd frontend && npm run build && npm run preview
```

---

## 📚 **API Documentation**

### **Core Endpoints**
- `GET /api/system-status` - System health and metrics
- `POST /api/generate-cost-aware-ads` - AI ad generation
- `POST /api/approve-ad` - Human approval workflow
- `POST /api/performance-metrics` - Performance tracking
- `GET /api/analytics-dashboard` - Comprehensive analytics
- `GET /api/learning-loop-insights` - Human feedback analysis

### **Data Models**
- **AdGenerationRequest**: Product, audience, keywords, budget
- **AdApprovalRequest**: Ad ID, approval status, edits, score
- **PerformanceMetrics**: Actual CPC, CVR, revenue data

---

## 🎯 **Use Cases**

### **Digital Marketing Agencies**
- Automated ad generation with cost optimization
- Human expert review for quality assurance
- Performance tracking and ROI analysis

### **E-commerce Platforms**
- Product-specific advertising campaigns
- Budget-conscious ad creation
- Conversion optimization

### **SaaS Companies**
- B2B lead generation campaigns
- Cost-effective customer acquisition
- Performance-based ad optimization

---

## 🔮 **Future Enhancements**

### **Advanced AI Models**
- GPT-4 integration for enhanced generation
- Custom fine-tuned models for specific industries
- Multi-modal ad generation (images + text)

### **Expanded Analytics**
- Real-time bidding integration
- Cross-platform performance tracking
- Advanced attribution modeling

### **Enterprise Features**
- Multi-tenant architecture
- Advanced user permissions
- API rate limiting and scaling

---

## 📞 **Support**

### **Author**
- **Sathish B** - AI Architect & Full-Stack Developer
- **Expertise**: Cost-Aware AI Systems, Human-in-the-Loop Learning
- **Framework**: Cost-Aware Human-in-the-Loop LLM System

### **Contributions**
- Fork the repository
- Create feature branches
- Submit pull requests
- Report issues and suggestions

---

## 📄 **License**

This project is part of the Cost-Aware Human-in-the-Loop LLM System research framework.

---

**AdROI | Cost-Aware AI** - Where AI meets financial optimization and human expertise. 🚀
