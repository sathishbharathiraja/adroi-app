from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from datetime import datetime
import uuid
import random
from typing import List, Dict
from .models import AdRequest, AdResponse, ApprovalRequest, DashboardData
from .analytics import PredictiveAnalytics
from .ai_engine import AdGenerationEngine

app = FastAPI(title="AdROI | Cost-Aware AI", version="1.0.0")

# CORS configuration - comprehensive for all environments
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins for browser preview compatibility
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],  # Explicitly include OPTIONS
    allow_headers=["*"],
    expose_headers=["*"]
)

# Initialize engines
analytics_engine = PredictiveAnalytics()
ai_engine = AdGenerationEngine()

# In-memory storage for pending approvals
pending_ads = {}

@app.get("/")
async def root():
    return {
        "application": "AdROI | Cost-Aware AI",
        "author": "Sathish B",
        "version": "1.0.0",
        "status": "operational",
        "ai_status": ai_engine.get_ai_status()
    }

@app.get("/api/ai-status")
async def get_ai_status():
    """Get AI configuration and status information"""
    return ai_engine.get_ai_status()

@app.post("/api/generate-ad", response_model=AdResponse)
async def generate_ad(request: AdRequest):
    """Generate AI-powered ad copy with cost analysis"""
    
    # Predict performance metrics
    predictions = analytics_engine.predict_performance(
        request.budget, 
        request.estimated_clicks
    )
    
    # Generate ad copy if profit score is high enough
    ad_result = ai_engine.generate_ad_copy(
        request.dict(),
        predictions["profit_score"]
    )
    
    # Create ad ID and store for approval
    ad_id = f"AD_{uuid.uuid4().hex[:8].upper()}"
    
    # Enhanced response with new AI features
    response = AdResponse(
        ad_id=ad_id,
        generated=ad_result.get("generated", False),
        profit_score=predictions["profit_score"],
        predicted_cpc=predictions["predicted_cpc"],
        conversion_probability=predictions["conversion_probability"],
        estimated_roi=predictions["estimated_roi"],
        ad_copy=ad_result.get("ad_copy"),
        requires_approval=ad_result.get("requires_approval", True),
        timestamp=datetime.now()
    )
    
    # Add additional AI features to response
    response_dict = response.dict()
    if ad_result.get("variations"):
        response_dict["variations"] = ad_result["variations"]
    if ad_result.get("performance_predictions"):
        response_dict["performance_predictions"] = ad_result["performance_predictions"]
    if ad_result.get("ai_confidence"):
        response_dict["ai_confidence"] = ad_result["ai_confidence"]
    if ad_result.get("demo_mode"):
        response_dict["demo_mode"] = ad_result["demo_mode"]
    if ad_result.get("suggestions"):
        response_dict["suggestions"] = ad_result["suggestions"]
    
    # Store for approval
    pending_ads[ad_id] = response_dict
    
    return response_dict

@app.post("/api/approve-ad")
async def approve_ad(approval: ApprovalRequest):
    """Human-in-the-loop approval endpoint with enhanced feedback"""
    
    if approval.ad_id not in pending_ads:
        raise HTTPException(status_code=404, detail="Ad not found")
    
    ad_data = pending_ads[approval.ad_id]
    
    if approval.approved:
        # Here you would save to database
        ad_data["status"] = "approved"
        ad_data["approved_at"] = datetime.now().isoformat()
        
        # Add performance tracking
        ad_data["performance_tracking"] = {
            "tracking_enabled": True,
            "impressions": 0,
            "clicks": 0,
            "conversions": 0,
            "actual_roi": 0.0
        }
    else:
        ad_data["status"] = "rejected"
        ad_data["feedback"] = approval.feedback
        ad_data["rejected_at"] = datetime.now().isoformat()
    
    return {
        "ad_id": approval.ad_id,
        "status": ad_data["status"],
        "message": f"Ad {'approved' if approval.approved else 'rejected'} successfully",
        "performance_tracking": ad_data.get("performance_tracking")
    }

@app.get("/api/dashboard", response_model=DashboardData)
async def get_dashboard_data():
    """Get dashboard metrics and visualization data with AI insights"""
    
    # Get historical statistics
    historical_stats = analytics_engine.get_historical_stats()
    
    # Generate performance chart data (simulated real-time)
    performance_chart = []
    for i in range(7):
        day_revenue = random.uniform(1000, 5000)
        day_spend = random.uniform(500, 2000)
        performance_chart.append({
            "day": f"Day {i+1}",
            "revenue": round(day_revenue, 2),
            "spend": round(day_spend, 2),
            "roi": round(((day_revenue - day_spend) / day_spend * 100), 2)
        })
    
    # Calculate accuracy score using weighted formula
    accuracy_score = analytics_engine.calculate_weighted_score(
        similarity=0.92,  # Example similarity score
        roi=0.88,         # Example ROI score
        efficiency=0.85   # Example efficiency score
    )
    
    # Get recent campaigns with AI insights
    recent_campaigns = list(pending_ads.values())[-5:] if pending_ads else []
    
    # Add AI performance metrics
    ai_metrics = {
        "total_ads_generated": len(pending_ads),
        "ai_confidence_avg": sum(c.get("ai_confidence", 0.8) for c in recent_campaigns) / len(recent_campaigns) if recent_campaigns else 0.8,
        "approval_rate": len([c for c in recent_campaigns if c.get("status") == "approved"]) / len(recent_campaigns) if recent_campaigns else 0.0,
        "demo_mode_active": not ai_engine.configured
    }
    
    return DashboardData(
        historical_stats=historical_stats,
        recent_campaigns=recent_campaigns,
        performance_chart=performance_chart,
        accuracy_score=accuracy_score,
        ai_metrics=ai_metrics
    )

@app.get("/api/live-metrics")
async def get_live_metrics():
    """Stream live performance metrics with AI insights"""
    
    # Simulate live data
    current_hour_data = {
        "timestamp": datetime.now().isoformat(),
        "active_campaigns": len(pending_ads),
        "current_spend": round(random.uniform(100, 500), 2),
        "current_revenue": round(random.uniform(200, 1000), 2),
        "clicks_last_hour": random.randint(50, 200),
        "conversions_last_hour": random.randint(5, 30)
    }
    
    # Calculate live ROI
    if current_hour_data["current_spend"] > 0:
        current_hour_data["live_roi"] = round(
            ((current_hour_data["current_revenue"] - current_hour_data["current_spend"]) 
             / current_hour_data["current_spend"] * 100), 2
        )
    else:
        current_hour_data["live_roi"] = 0
    
    # Add AI performance indicators
    current_hour_data["ai_performance"] = {
        "ai_optimization_active": ai_engine.configured,
        "predicted_vs_actual": round(random.uniform(0.85, 1.15), 3),
        "ai_suggestions_count": random.randint(1, 5)
    }
    
    return current_hour_data

@app.get("/api/ai-insights")
async def get_ai_insights():
    """Get AI-powered insights and recommendations"""
    
    insights = {
        "performance_trends": {
            "best_performing_audience": "Small Business Owners",
            "optimal_budget_range": "$2000-$5000",
            "recommended_keywords": ["AI automation", "ROI optimization", "business growth"]
        },
        "ai_recommendations": [
            "Increase budget on high-converting campaigns",
            "Test urgency-focused ad copy for time-sensitive offers",
            "Implement A/B testing for headline variations"
        ],
        "accuracy_metrics": {
            "prediction_accuracy": "94%",
            "roi_prediction_error": "+/- 2.3%",
            "conversion_prediction_accuracy": "91%"
        },
        "generated_at": datetime.now().isoformat()
    }
    
    return insights

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8081)
