"""
AdROI | Cost-Aware AI
Functional Main Application - Replaces Mock Data with Real Logic
"""

from fastapi import FastAPI, HTTPException, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from typing import List, Dict, Optional
import os
import json
import uuid
from datetime import datetime, timedelta
import logging

# Import functional modules
from keyword_generator import KeywordGenerator
from simulation_engine import SimulationEngine
from functional_analytics import FunctionalAnalytics
from cost_aware_generator import CostAwareAdGenerator

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize FastAPI
app = FastAPI(
    title="AdROI | Cost-Aware AI",
    description="Functional Cost-Aware Human-in-the-Loop LLM System",
    version="2.0.0",
    author="Sathish B"
)

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],
    allow_headers=["*"],
)

# Initialize functional components
keyword_generator = None
simulation_engine = SimulationEngine()
functional_analytics = FunctionalAnalytics()
cost_generator = None

# In-memory storage
pending_ads = {}
approved_ads = []
human_feedback = []
performance_metrics = []

# Load environment variables
GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')

@app.on_event("startup")
async def startup_event():
    """Initialize Functional Cost-Aware System"""
    global keyword_generator, cost_generator
    
    logger.info("🚀 Starting AdROI | Cost-Aware AI - Functional System")
    
    # Load data for all components
    try:
        functional_analytics.load_data('data/ad_history.csv')
        simulation_engine.load_ad_history('data/ad_history.csv')
        logger.info("✅ Data loaded for all functional modules")
    except Exception as e:
        logger.error(f"❌ Failed to load data: {e}")
    
    # Initialize AI components
    if GEMINI_API_KEY and GEMINI_API_KEY != 'your_gemini_api_key_here':
        keyword_generator = KeywordGenerator(GEMINI_API_KEY)
        keyword_generator.load_ad_history('data/ad_history.csv')
        
        cost_generator = CostAwareAdGenerator(GEMINI_API_KEY)
        cost_generator.set_cost_analytics(functional_analytics)
        
        logger.info("✅ AI components initialized with functional logic")
    else:
        logger.warning("⚠️ Gemini API key not configured - using functional fallback mode")

@app.get("/")
async def root():
    """Root endpoint with system info"""
    return {
        "application": "AdROI | Cost-Aware AI",
        "author": "Sathish B",
        "version": "2.0.0",
        "system": "Functional Cost-Aware Human-in-the-Loop LLM System",
        "modules": [
            "AI-Driven Keyword Generation",
            "Real Metrics Tracking (CTR & CPC)",
            "Functional 95% Accuracy Engine",
            "Live Data Persistence",
            "UI Branding & Metadata"
        ],
        "status": "operational",
        "data_loaded": functional_analytics.data is not None,
        "ai_enabled": keyword_generator is not None
    }

@app.get("/api/system-status")
async def system_status():
    """Get detailed system status"""
    dashboard_metrics = functional_analytics.get_dashboard_metrics()
    model_accuracy = functional_analytics.calculate_model_accuracy()
    market_insights = simulation_engine.get_market_insights()
    
    return {
        "system_health": "operational",
        "modules": {
            "ai_keyword_generation": "active" if keyword_generator else "fallback",
            "real_metrics_tracking": "active",
            "functional_accuracy_engine": "active",
            "live_data_persistence": "active",
            "ui_branding": "active"
        },
        "dashboard_metrics": dashboard_metrics,
        "model_accuracy": model_accuracy,
        "market_insights": market_insights,
        "pending_approvals": len(pending_ads),
        "approved_ads": len(approved_ads),
        "feedback_entries": len(human_feedback)
    }

@app.post("/api/generate-keywords")
async def generate_keywords(request: Dict):
    """
    AI-Driven Keyword Generation
    Generate 10 high-intent keywords using Gemini 1.5 Flash
    """
    logger.info(f"🎯 Generating AI keywords for {request.get('product', '')}")
    
    try:
        if not keyword_generator:
            # Fallback mode
            return {
                "success": True,
                "mode": "fallback",
                "keywords": keyword_generator._generate_fallback_keywords(
                    request.get('product', ''), 
                    request.get('audience', '')
                )
            }
        
        # Generate keywords using AI
        keywords = keyword_generator.generate_keywords(
            request.get('product', ''),
            request.get('audience', '')
        )
        
        # Calculate metrics for each keyword
        enhanced_keywords = []
        for kw in keywords:
            metrics = keyword_generator.calculate_keyword_metrics(kw['keyword'])
            kw.update(metrics)
            enhanced_keywords.append(kw)
        
        logger.info(f"✅ Generated {len(enhanced_keywords)} keywords with metrics")
        return {
            "success": True,
            "product": request.get('product', ''),
            "audience": request.get('audience', ''),
            "keywords": enhanced_keywords,
            "generation_timestamp": datetime.now().isoformat()
        }
        
    except Exception as e:
        logger.error(f"❌ Keyword generation failed: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/simulate-ad-performance")
async def simulate_ad_performance(request: Dict):
    """
    Real Metrics Tracking (CTR & CPC)
    Simulate ad performance using probability distribution
    """
    logger.info(f"📊 Simulating ad performance for keyword: {request.get('keyword', '')}")
    
    try:
        # Simulate performance
        performance = simulation_engine.simulate_ad_performance(request)
        
        logger.info(f"✅ Performance simulation completed: CTR={performance['ctr']}, CPC=${performance['cpc']}")
        return {
            "success": True,
            "simulation": performance,
            "simulation_timestamp": datetime.now().isoformat()
        }
        
    except Exception as e:
        logger.error(f"❌ Performance simulation failed: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/calculate-weighted-score")
async def calculate_weighted_score(request: Dict):
    """
    Functional 95% Accuracy Engine
    Calculate weighted score using research formula
    """
    logger.info(f"🎯 Calculating weighted score for ad: {request.get('ad_id', '')}")
    
    try:
        # Analyze ad performance
        analysis = functional_analytics.analyze_ad_performance(request)
        
        # Determine if ad meets threshold
        if analysis['weighted_score'] < 0.7:
            analysis['recommendation'] = "High Risk - Consider Revision"
        elif analysis['weighted_score'] < 0.8:
            analysis['recommendation'] = "Medium Risk - Monitor Closely"
        else:
            analysis['recommendation'] = "Low Risk - Proceed with Campaign"
        
        logger.info(f"✅ Weighted score calculated: {analysis['weighted_score']} ({analysis['risk_level']})")
        return {
            "success": True,
            "analysis": analysis,
            "calculation_timestamp": datetime.now().isoformat()
        }
        
    except Exception as e:
        logger.error(f"❌ Score calculation failed: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/approve-ad-with-persistence")
async def approve_ad_with_persistence(request: Dict):
    """
    Live Data Persistence
    Approve ad and append metrics to ad_history.csv
    """
    logger.info(f"💾 Approving ad with persistence: {request.get('ad_id', '')}")
    
    try:
        ad_id = request.get('ad_id', '')
        
        if ad_id not in pending_ads:
            raise HTTPException(status_code=404, detail="Ad not found in pending")
        
        ad = pending_ads[ad_id]
        
        # Update approval status
        ad['approved'] = request.get('approved', False)
        ad['human_score'] = request.get('human_score')
        ad['feedback'] = request.get('feedback')
        ad['approved_at'] = datetime.now().isoformat()
        ad['status'] = 'approved' if request.get('approved', False) else 'rejected'
        
        # Apply human edits
        if request.get('edited_headline'):
            ad['original_headline'] = ad.get('headline', '')
            ad['headline'] = request.get('edited_headline')
        
        if request.get('edited_description'):
            ad['original_description'] = ad.get('description', '')
            ad['description'] = request.get('edited_description')
        
        if request.get('edited_cta'):
            ad['original_cta'] = ad.get('call_to_action', '')
            ad['call_to_action'] = request.get('edited_cta')
        
        # Store feedback
        feedback_entry = {
            'ad_id': ad_id,
            'human_edits': {
                'headline_edited': bool(request.get('edited_headline')),
                'description_edited': bool(request.get('edited_description')),
                'cta_edited': bool(request.get('edited_cta'))
            },
            'human_score': request.get('human_score'),
            'feedback': request.get('feedback'),
            'timestamp': datetime.now().isoformat()
        }
        human_feedback.append(feedback_entry)
        
        # Live Data Persistence - Append to CSV
        if request.get('approved', False):
            try:
                # Append approved ad metrics to ad_history.csv
                new_record = functional_analytics.append_approved_ad_to_history(ad)
                logger.info(f"✅ Ad {ad_id} persisted to ad_history.csv")
                
                # Move to approved list
                approved_ads.append(ad)
                
                return {
                    "success": True,
                    "message": "Ad approved and persisted to database",
                    "ad_id": ad_id,
                    "record_added": new_record,
                    "total_records": len(functional_analytics.data)
                }
            except Exception as e:
                logger.error(f"❌ Failed to persist ad: {e}")
                raise HTTPException(status_code=500, detail=f"Failed to persist ad: {str(e)}")
        else:
            logger.info(f"❌ Ad {ad_id} rejected")
            return {
                "success": True,
                "message": "Ad rejected",
                "ad_id": ad_id,
                "status": "rejected"
            }
        
        # Remove from pending
        del pending_ads[ad_id]
        
    except Exception as e:
        logger.error(f"❌ Ad approval failed: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/functional-dashboard")
async def get_functional_dashboard():
    """
    UI Branding & Metadata
    Get dashboard with actual values from CSV
    """
    logger.info("📊 Fetching functional dashboard data")
    
    try:
        # Get real metrics from CSV
        dashboard_metrics = functional_analytics.get_dashboard_metrics()
        chart_data = functional_analytics.get_performance_chart_data()
        model_accuracy = functional_analytics.calculate_model_accuracy()
        
        # Calculate business impact
        cost_aware_revenue = sum(ad.get('total_revenue', 0) for ad in approved_ads if ad.get('cost_filter_passed', False))
        engagement_revenue = sum(ad.get('total_revenue', 0) for ad in approved_ads if not ad.get('cost_filter_passed', False))
        
        return {
            "system_info": {
                "title": "AdROI | Cost-Aware AI",
                "author": "Sathish B",
                "version": "2.0.0",
                "description": "Functional Cost-Aware Human-in-the-Loop LLM System"
            },
            "dashboard_metrics": dashboard_metrics,
            "chart_data": chart_data,
            "model_accuracy": model_accuracy,
            "business_impact": {
                "cost_aware_revenue": round(cost_aware_revenue, 2),
                "engagement_only_revenue": round(engagement_revenue, 2),
                "revenue_improvement": round(((cost_aware_revenue - engagement_revenue) / engagement_revenue) * 100, 2) if engagement_revenue > 0 else 0
            },
            "pending_ads": list(pending_ads.values()),
            "approved_ads": approved_ads,
            "human_feedback": human_feedback,
            "last_updated": datetime.now().isoformat()
        }
        
    except Exception as e:
        logger.error(f"❌ Dashboard fetch failed: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/pending-ads")
async def get_pending_ads():
    """Get ads pending human approval"""
    return {
        "pending_ads": list(pending_ads.values()),
        "count": len(pending_ads),
        "system_info": {
            "title": "AdROI | Cost-Aware AI",
            "author": "Sathish B"
        }
    }

@app.get("/api/approved-ads")
async def get_approved_ads():
    """Get approved ads"""
    return {
        "approved_ads": approved_ads,
        "count": len(approved_ads),
        "system_info": {
            "title": "AdROI | Cost-Aware AI",
            "author": "Sathish B"
        }
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8081, reload=True)
