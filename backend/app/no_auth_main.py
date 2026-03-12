"""
AdROI | Cost-Aware AI
Complete Backend Without Authentication - All Features Intact
"""

from fastapi import FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional, Dict
from datetime import datetime, timedelta
import uuid
import logging
import os

# Import complete modules
from complete_database import create_tables, get_db, User, Campaign, Ad, Performance
from complete_analytics import CompleteAnalytics
from keyword_generator import KeywordGenerator

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize FastAPI
app = FastAPI(
    title="AdROI | Cost-Aware AI",
    description="Complete Cost-Aware Marketing Platform - No Auth",
    version="4.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:5174"],
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],
    allow_headers=["*"],
)

# Initialize components
analytics_engine = CompleteAnalytics()
keyword_generator = None

# Demo user for database operations
DEMO_USER_ID = 1

# Load environment
GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')

# Pydantic Models
class CampaignCreate(BaseModel):
    name: str
    keyword: str
    product_price: float
    budget: float
    target_cvr: float

# Startup Event
@app.on_event("startup")
async def startup_event():
    """Initialize complete system without auth"""
    global keyword_generator
    
    logger.info("🚀 Starting AdROI | Complete System - No Auth")
    
    # Create database tables
    create_tables()
    
    # Create demo user if not exists
    db = next(get_db())
    demo_user = db.query(User).filter(User.id == DEMO_USER_ID).first()
    if not demo_user:
        demo_user = User(
            id=DEMO_USER_ID,
            email="demo@company.com",
            company_name="Demo Company",
            hashed_password="demo_hash"
        )
        db.add(demo_user)
        db.commit()
        logger.info("✅ Demo user created")
    
    # Initialize AI components
    if GEMINI_API_KEY and GEMINI_API_KEY != 'your_gemini_api_key_here':
        keyword_generator = KeywordGenerator(GEMINI_API_KEY)
        logger.info("✅ AI components initialized")
    else:
        logger.warning("⚠️ AI components disabled - No API key")
    
    logger.info("✅ Complete system ready")

# Campaign Management (No Auth Required)
@app.post("/api/campaigns")
async def create_campaign(campaign: CampaignCreate, db=Depends(get_db)):
    """Create new campaign with product price and target CVR"""
    db_campaign = Campaign(
        name=campaign.name,
        keyword=campaign.keyword,
        product_price=campaign.product_price,
        budget=campaign.budget,
        target_cvr=campaign.target_cvr,
        owner_id=DEMO_USER_ID  # Use demo user
    )
    db.add(db_campaign)
    db.commit()
    db.refresh(db_campaign)
    
    logger.info(f"✅ Campaign created: {campaign.name}")
    return {"message": "Campaign created successfully", "campaign_id": db_campaign.id}

@app.get("/api/campaigns")
async def get_campaigns(db=Depends(get_db)):
    """Get demo user's campaigns"""
    campaigns = db.query(Campaign).filter(Campaign.owner_id == DEMO_USER_ID).all()
    
    return [
        {
            "id": campaign.id,
            "name": campaign.name,
            "keyword": campaign.keyword,
            "product_price": campaign.product_price,
            "budget": campaign.budget,
            "target_cvr": campaign.target_cvr,
            "status": campaign.status,
            "created_at": campaign.created_at
        }
        for campaign in campaigns
    ]

# AI Ad Generation with Gemini (No Auth Required)
@app.post("/api/generate-ads")
async def generate_ads(campaign_id: int, db=Depends(get_db)):
    """Generate 3 ad variants using Gemini 1.5 Flash"""
    # Get campaign
    campaign = db.query(Campaign).filter(
        Campaign.id == campaign_id,
        Campaign.owner_id == DEMO_USER_ID
    ).first()
    
    if not campaign:
        raise HTTPException(status_code=404, detail="Campaign not found")
    
    if not keyword_generator:
        raise HTTPException(status_code=503, detail="AI service unavailable")
    
    try:
        # Generate 3 ad variants
        generated_ads = []
        for variant in range(1, 4):
            ad_id = f"AD_{campaign_id}_{variant}_{uuid.uuid4().hex[:8]}"
            
            # Generate ad content using AI
            ad_content = keyword_generator.generate_ad_copy(
                campaign.keyword,
                campaign.product_price,
                variant
            )
            
            # Estimate CPC based on keyword
            estimated_cpc = analytics_engine.estimate_cpc(campaign.keyword)
            
            # Calculate profit score using optimization formula
            profit_analysis = analytics_engine.calculate_ad_profit(
                {"ad_id": ad_id, "cpc": estimated_cpc}, 
                campaign
            )
            
            # Save to database
            db_ad = Ad(
                ad_id=ad_id,
                headline=ad_content["headline"],
                description=ad_content["description"],
                variant=variant,
                cpc=estimated_cpc,
                profit_score=profit_analysis["profit_score"],
                campaign_id=campaign.id
            )
            db.add(db_ad)
            
            generated_ads.append({
                "ad_id": ad_id,
                "headline": ad_content["headline"],
                "description": ad_content["description"],
                "variant": variant,
                "cpc": estimated_cpc,
                "profit_score": profit_analysis["profit_score"],
                "status": "pending"
            })
        
        db.commit()
        
        logger.info(f"✅ Generated 3 ads for campaign {campaign_id}")
        return {
            "success": True,
            "campaign_id": campaign_id,
            "ads": generated_ads
        }
        
    except Exception as e:
        logger.error(f"❌ Ad generation failed: {e}")
        raise HTTPException(status_code=500, detail=str(e))

# Human-in-the-Loop Approval (No Auth Required)
@app.get("/api/pending-ads")
async def get_pending_ads(db=Depends(get_db)):
    """Get pending ads for approval"""
    # Get demo user's campaigns
    campaign_ids = [c.id for c in db.query(Campaign).filter(Campaign.owner_id == DEMO_USER_ID).all()]
    
    # Get pending ads
    pending_ads = db.query(Ad).filter(
        Ad.campaign_id.in_(campaign_ids),
        Ad.status == "pending"
    ).all()
    
    return [
        {
            "ad_id": ad.ad_id,
            "headline": ad.headline,
            "description": ad.description,
            "variant": ad.variant,
            "cpc": ad.cpc,
            "profit_score": ad.profit_score,
            "campaign_name": ad.campaign.name,
            "created_at": ad.created_at
        }
        for ad in pending_ads
    ]

@app.post("/api/approve-ad/{ad_id}")
async def approve_ad(ad_id: str, db=Depends(get_db)):
    """Approve an ad"""
    # Get ad
    ad = db.query(Ad).filter(Ad.ad_id == ad_id).first()
    if not ad:
        raise HTTPException(status_code=404, detail="Ad not found")
    
    # Verify it belongs to demo user
    campaign = db.query(Campaign).filter(
        Campaign.id == ad.campaign_id,
        Campaign.owner_id == DEMO_USER_ID
    ).first()
    
    if not campaign:
        raise HTTPException(status_code=403, detail="Access denied")
    
    # Approve ad
    ad.status = "approved"
    db.commit()
    
    logger.info(f"✅ Ad approved: {ad_id}")
    return {"message": "Ad approved successfully"}

@app.post("/api/reject-ad/{ad_id}")
async def reject_ad(ad_id: str, db=Depends(get_db)):
    """Reject an ad"""
    # Get ad
    ad = db.query(Ad).filter(Ad.ad_id == ad_id).first()
    if not ad:
        raise HTTPException(status_code=404, detail="Ad not found")
    
    # Verify it belongs to demo user
    campaign = db.query(Campaign).filter(
        Campaign.id == ad.campaign_id,
        Campaign.owner_id == DEMO_USER_ID
    ).first()
    
    if not campaign:
        raise HTTPException(status_code=403, detail="Access denied")
    
    # Reject ad
    ad.status = "rejected"
    db.commit()
    
    logger.info(f"❌ Ad rejected: {ad_id}")
    return {"message": "Ad rejected successfully"}

# Click Simulator (No Auth Required)
@app.post("/api/simulate-traffic/{campaign_id}")
async def simulate_traffic(campaign_id: int, db=Depends(get_db)):
    """Click Simulator: Calculate clicks and conversions based on budget and CVR"""
    # Get campaign
    campaign = db.query(Campaign).filter(
        Campaign.id == campaign_id,
        Campaign.owner_id == DEMO_USER_ID
    ).first()
    
    if not campaign:
        raise HTTPException(status_code=404, detail="Campaign not found")
    
    # Run simulation
    result = analytics_engine.simulate_traffic(campaign, db)
    
    logger.info(f"🎯 Traffic simulation completed for campaign {campaign_id}")
    return result

# Analytics & Dashboard (No Auth Required)
@app.get("/api/campaign-analytics/{campaign_id}")
async def get_campaign_analytics(campaign_id: int, db=Depends(get_db)):
    """Get campaign analytics with profit/loss indicators"""
    # Get campaign
    campaign = db.query(Campaign).filter(
        Campaign.id == campaign_id,
        Campaign.owner_id == DEMO_USER_ID
    ).first()
    
    if not campaign:
        raise HTTPException(status_code=404, detail="Campaign not found")
    
    # Get analytics
    summary = analytics_engine.get_campaign_summary(campaign, db)
    ranked_ads = analytics_engine.rank_ads_by_profit(campaign, db)
    
    return {
        "summary": summary,
        "ranked_ads": ranked_ads
    }

@app.get("/api/dashboard")
async def get_dashboard(db=Depends(get_db)):
    """Get dashboard with profit/loss trend data for Recharts"""
    # Get demo user
    demo_user = db.query(User).filter(User.id == DEMO_USER_ID).first()
    if not demo_user:
        raise HTTPException(status_code=404, detail="Demo user not found")
    
    dashboard_data = analytics_engine.get_dashboard_data(demo_user, db)
    return dashboard_data

# Root endpoint
@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "application": "AdROI | Cost-Aware AI",
        "version": "4.0.0",
        "status": "complete_no_auth",
        "author": "Sathish B",
        "description": "Complete Cost-Aware Marketing Platform - No Authentication Required"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8081)
