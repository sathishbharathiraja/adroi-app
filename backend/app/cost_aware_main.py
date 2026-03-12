"""
AdROI | Cost-Aware AI
Main FastAPI Application
Modules 1-5: Complete Cost-Aware Human-in-the-Loop System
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

# Import Cost-Aware modules
from cost_analytics import CostAwareAnalytics
from cost_aware_generator import CostAwareAdGenerator

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize FastAPI
app = FastAPI(
    title="AdROI | Cost-Aware AI",
    description="Cost-Aware Human-in-the-Loop LLM System for Advertising",
    version="1.0.0",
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

# Initialize Cost-Aware components
cost_analytics = CostAwareAnalytics()
cost_generator = None

# In-memory storage for HITL workflow
pending_ads = {}
approved_ads = []
human_feedback = []
performance_metrics = []

# Pydantic models
class AdGenerationRequest(BaseModel):
    product: str
    audience: str
    keywords: List[str]
    budget: float
    estimated_clicks: int

class AdApprovalRequest(BaseModel):
    ad_id: str
    approved: bool
    edited_headline: Optional[str] = None
    edited_description: Optional[str] = None
    edited_cta: Optional[str] = None
    human_score: Optional[int] = None  # 1-10 scale
    feedback: Optional[str] = None

class PerformanceMetrics(BaseModel):
    actual_cpc: float
    actual_cvr: float
    actual_revenue: float
    ad_id: str

# Load environment variables
GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')

@app.on_event("startup")
async def startup_event():
    """Initialize the Cost-Aware system"""
    global cost_generator
    
    logger.info("🚀 Starting AdROI | Cost-Aware AI System")
    
    # Load and train analytics
    try:
        cost_analytics.load_data('data/ad_history.csv')
        logger.info("✅ Cost Analytics loaded and trained")
    except Exception as e:
        logger.error(f"❌ Failed to load analytics: {e}")
    
    # Initialize generator
    if GEMINI_API_KEY and GEMINI_API_KEY != 'your_gemini_api_key_here':
        cost_generator = CostAwareAdGenerator(GEMINI_API_KEY)
        cost_generator.set_cost_analytics(cost_analytics)
        logger.info("✅ Cost-Aware Generator initialized")
    else:
        logger.warning("⚠️ Gemini API key not configured - using fallback mode")

@app.get("/")
async def root():
    """Root endpoint with system info"""
    return {
        "application": "AdROI | Cost-Aware AI",
        "author": "Sathish B",
        "version": "1.0.0",
        "system": "Cost-Aware Human-in-the-Loop LLM System",
        "modules": [
            "Data Acquisition & Cost-Aware Generation",
            "Multi-Objective Ranking Engine",
            "Human-in-the-Loop Validation",
            "Performance Evaluation"
        ],
        "status": "operational",
        "analytics_loaded": cost_analytics.trained,
        "ai_enabled": cost_generator is not None
    }

@app.get("/api/system-status")
async def system_status():
    """Get detailed system status"""
    model_performance = cost_analytics.get_model_performance() if cost_analytics.trained else {}
    intent_distribution = cost_analytics.get_intent_distribution() if cost_analytics.trained else {}
    
    return {
        "system_health": "operational",
        "modules": {
            "data_acquisition": "active",
            "cost_aware_generation": "active" if cost_generator else "fallback",
            "multi_objective_ranking": "active" if cost_analytics.trained else "inactive",
            "hitl_validation": "active",
            "performance_evaluation": "active"
        },
        "model_performance": model_performance,
        "intent_distribution": intent_distribution,
        "pending_approvals": len(pending_ads),
        "approved_ads": len(approved_ads),
        "feedback_entries": len(human_feedback)
    }

@app.post("/api/generate-cost-aware-ads")
async def generate_cost_aware_ads(request: AdGenerationRequest):
    """
    Module 2: Cost-Aware Generation with SEA Prompt Engineering
    Generate ads with cost filtering and Pareto-optimal selection
    """
    logger.info(f"🎯 Generating cost-aware ads for {request.product}")
    
    try:
        if not cost_generator:
            # Fallback mode
            return {
                "success": True,
                "mode": "fallback",
                "message": "Using fallback generation (no API key)",
                "ads": cost_generator._generate_fallback_ads(
                    request.product, request.audience, request.keywords
                )
            }
        
        # Generate cost-aware ads
        result = cost_generator.generate_ads_with_cost_filter(
            request.product,
            request.audience,
            request.keywords,
            request.budget,
            request.estimated_clicks
        )
        
        # Store for HITL validation
        for i, ad in enumerate(result.get('ads', [])):
            ad_id = str(uuid.uuid4())
            ad['ad_id'] = ad_id
            ad['created_at'] = datetime.now().isoformat()
            ad['status'] = 'pending'
            ad['original_request'] = request.dict()
            pending_ads[ad_id] = ad
        
        logger.info(f"✅ Generated {len(result.get('ads', []))} cost-aware ads")
        return result
        
    except Exception as e:
        logger.error(f"❌ Ad generation failed: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/approve-ad")
async def approve_ad(request: AdApprovalRequest):
    """
    Module 4: Human-in-the-Loop Validation
    Process human approval and feedback
    """
    logger.info(f"👤 Processing approval for ad {request.ad_id}: {request.approved}")
    
    if request.ad_id not in pending_ads:
        raise HTTPException(status_code=404, detail="Ad not found")
    
    ad = pending_ads[request.ad_id]
    
    # Apply human edits if provided
    if request.edited_headline:
        ad['original_headline'] = ad.get('headline', '')
        ad['headline'] = request.edited_headline
    
    if request.edited_description:
        ad['original_description'] = ad.get('description', '')
        ad['description'] = request.edited_description
    
    if request.edited_cta:
        ad['original_cta'] = ad.get('call_to_action', '')
        ad['call_to_action'] = request.edited_cta
    
    # Update approval status
    ad['approved'] = request.approved
    ad['human_score'] = request.human_score
    ad['feedback'] = request.feedback
    ad['approved_at'] = datetime.now().isoformat()
    ad['status'] = 'approved' if request.approved else 'rejected'
    
    # Store feedback for learning loop
    feedback_entry = {
        'ad_id': request.ad_id,
        'human_edits': {
            'headline_edited': bool(request.edited_headline),
            'description_edited': bool(request.edited_description),
            'cta_edited': bool(request.edited_cta)
        },
        'human_score': request.human_score,
        'feedback': request.feedback,
        'timestamp': datetime.now().isoformat()
    }
    human_feedback.append(feedback_entry)
    
    # Move to approved list
    if request.approved:
        approved_ads.append(ad)
        logger.info(f"✅ Ad {request.ad_id} approved")
    else:
        logger.info(f"❌ Ad {request.ad_id} rejected")
    
    # Remove from pending
    del pending_ads[request.ad_id]
    
    return {
        "success": True,
        "message": f"Ad {'approved' if request.approved else 'rejected'} successfully",
        "ad_id": request.ad_id,
        "status": ad['status']
    }

@app.get("/api/pending-ads")
async def get_pending_ads():
    """Get ads pending human approval"""
    return {
        "pending_ads": list(pending_ads.values()),
        "count": len(pending_ads)
    }

@app.get("/api/approved-ads")
async def get_approved_ads():
    """Get approved ads"""
    return {
        "approved_ads": approved_ads,
        "count": len(approved_ads)
    }

@app.post("/api/performance-metrics")
async def submit_performance_metrics(metrics: PerformanceMetrics):
    """
    Module 5: Performance Evaluation
    Submit actual performance data for learning loop
    """
    logger.info(f"📊 Submitting performance metrics for ad {metrics.ad_id}")
    
    # Find the ad
    ad = None
    for approved_ad in approved_ads:
        if approved_ad['ad_id'] == metrics.ad_id:
            ad = approved_ad
            break
    
    if not ad:
        raise HTTPException(status_code=404, detail="Approved ad not found")
    
    # Calculate actual vs predicted performance
    predicted_cpc = ad.get('predicted_cpc', 0)
    predicted_cvr = ad.get('predicted_cvr', 0)
    
    cpc_error = abs(metrics.actual_cpc - predicted_cpc) / predicted_cpc if predicted_cpc > 0 else 0
    cvr_error = abs(metrics.actual_cvr - predicted_cvr) / predicted_cvr if predicted_cvr > 0 else 0
    
    performance_entry = {
        'ad_id': metrics.ad_id,
        'predicted_cpc': predicted_cpc,
        'actual_cpc': metrics.actual_cpc,
        'predicted_cvr': predicted_cvr,
        'actual_cvr': metrics.actual_cvr,
        'cpc_error_rate': round(cpc_error, 4),
        'cvr_error_rate': round(cvr_error, 4),
        'actual_revenue': metrics.actual_revenue,
        'timestamp': datetime.now().isoformat()
    }
    
    performance_metrics.append(performance_entry)
    
    logger.info(f"✅ Performance metrics recorded for ad {metrics.ad_id}")
    
    return {
        "success": True,
        "message": "Performance metrics recorded",
        "accuracy_metrics": {
            "cpc_error_rate": round(cpc_error, 4),
            "cvr_error_rate": round(cvr_error, 4),
            "overall_accuracy": round(1 - (cpc_error + cvr_error) / 2, 4)
        }
    }

@app.get("/api/analytics-dashboard")
async def get_analytics_dashboard():
    """
    Module 5: Analytics Dashboard
    Get comprehensive analytics for Cost-Aware vs Engagement-Only comparison
    """
    
    # Calculate model performance
    model_performance = cost_analytics.get_model_performance() if cost_analytics.trained else {}
    
    # Calculate performance metrics
    if performance_metrics:
        total_metrics = len(performance_metrics)
        avg_cpc_error = sum(m['cpc_error_rate'] for m in performance_metrics) / total_metrics
        avg_cvr_error = sum(m['cvr_error_rate'] for m in performance_metrics) / total_metrics
        total_revenue = sum(m['actual_revenue'] for m in performance_metrics)
    else:
        avg_cpc_error = avg_cvr_error = total_revenue = 0
    
    # Calculate cost-aware vs engagement-only comparison
    cost_ads = [ad for ad in approved_ads if ad.get('cost_filter_passed', False)]
    engagement_ads = [ad for ad in approved_ads if not ad.get('cost_filter_passed', False)]
    
    cost_revenue = sum(ad.get('total_revenue', 0) for ad in cost_ads)
    engagement_revenue = sum(ad.get('total_revenue', 0) for ad in engagement_ads)
    
    return {
        "model_performance": model_performance,
        "prediction_accuracy": {
            "cpc_mape": round(avg_cpc_error, 4),
            "cvr_mape": round(avg_cvr_error, 4),
            "overall_accuracy": round(1 - (avg_cpc_error + avg_cvr_error) / 2, 4)
        },
        "business_impact": {
            "cost_aware_ads": {
                "count": len(cost_ads),
                "revenue": round(cost_revenue, 2),
                "avg_profit_per_ad": round(cost_revenue / len(cost_ads), 2) if cost_ads else 0
            },
            "engagement_only_ads": {
                "count": len(engagement_ads),
                "revenue": round(engagement_revenue, 2),
                "avg_profit_per_ad": round(engagement_revenue / len(engagement_ads), 2) if engagement_ads else 0
            },
            "revenue_improvement": round(((cost_revenue - engagement_revenue) / engagement_revenue) * 100, 2) if engagement_revenue > 0 else 0
        },
        "hitl_metrics": {
            "total_feedback": len(human_feedback),
            "approval_rate": round(len(approved_ads) / (len(approved_ads) + len(pending_ads)) * 100, 2) if (approved_ads or pending_ads) else 0,
            "avg_human_score": round(sum(f.get('human_score', 0) for f in human_feedback) / len(human_feedback), 2) if human_feedback else 0,
            "edit_frequency": round(sum(1 for f in human_feedback if any(f['human_edits'].values())) / len(human_feedback) * 100, 2) if human_feedback else 0
        },
        "intent_distribution": cost_analytics.get_intent_distribution() if cost_analytics.trained else {}
    }

@app.get("/api/learning-loop-insights")
async def get_learning_loop_insights():
    """Get insights from the human-in-the-loop learning process"""
    
    insights = {
        "human_patterns": {},
        "model_improvements": [],
        "recommendations": []
    }
    
    if human_feedback:
        # Analyze human editing patterns
        headline_edits = sum(1 for f in human_feedback if f['human_edits']['headline_edited'])
        description_edits = sum(1 for f in human_feedback if f['human_edits']['description_edited'])
        cta_edits = sum(1 for f in human_feedback if f['human_edits']['cta_edited'])
        
        insights["human_patterns"] = {
            "headline_edit_rate": round(headline_edits / len(human_feedback) * 100, 2),
            "description_edit_rate": round(description_edits / len(human_feedback) * 100, 2),
            "cta_edit_rate": round(cta_edits / len(human_feedback) * 100, 2),
            "most_edited_component": max([
                ("headline", headline_edits),
                ("description", description_edits),
                ("cta", cta_edits)
            ], key=lambda x: x[1])[0]
        }
        
        # Generate recommendations
        if headline_edits > len(human_feedback) * 0.5:
            insights["recommendations"].append("Consider improving headline generation - high edit rate detected")
        
        if insights["human_patterns"]["avg_human_score"] < 6:
            insights["recommendations"].append("Overall ad quality needs improvement - low human scores")
    
    return insights

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8081, reload=True)
