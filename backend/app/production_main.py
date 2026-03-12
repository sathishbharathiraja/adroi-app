"""
AdROI | Cost-Aware AI
Production FastAPI Backend - Commercial Grade MVP
"""

from fastapi import FastAPI, HTTPException, Depends, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import HTTPBearer
from pydantic import BaseModel, EmailStr
from typing import List, Optional, Dict
from datetime import datetime, timedelta
import uuid
import logging
import os

# Import production modules
from database import create_tables, get_db, User, Campaign, Ad, Performance
from auth import authenticate_user, create_access_token, get_password_hash, get_current_user
from production_analytics import ProductionAnalytics
from keyword_generator import KeywordGenerator

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize FastAPI
app = FastAPI(
    title="AdROI | Cost-Aware AI",
    description="Production-Grade Cost-Aware Marketing Platform",
    version="3.0.0",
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
analytics_engine = ProductionAnalytics()
keyword_generator = None

# Load environment
GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')

# Pydantic Models
class UserRegister(BaseModel):
    email: EmailStr
    company_name: str
    password: str

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class CampaignCreate(BaseModel):
    name: str
    keyword: str
    product_price: float
    budget: float
    target_cvr: float

class Token(BaseModel):
    access_token: str
    token_type: str

class AdResponse(BaseModel):
    ad_id: str
    headline: str
    description: str
    variant: int
    profit_score: float
    status: str

# Startup Event
@app.on_event("startup")
async def startup_event():
    """Initialize production system"""
    global keyword_generator
    
    logger.info("🚀 Starting AdROI | Production System")
    
    # Create database tables
    create_tables()
    logger.info("✅ Database tables created")
    
    # Initialize AI components
    if GEMINI_API_KEY and GEMINI_API_KEY != 'your_gemini_api_key_here':
        keyword_generator = KeywordGenerator(GEMINI_API_KEY)
        logger.info("✅ AI components initialized")
    else:
        logger.warning("⚠️ AI components disabled - No API key")

# Authentication Endpoints
@app.post("/api/auth/register", response_model=Token)
async def register(user: UserRegister, db=Depends(get_db)):
    """Register new user"""
    # Check if user exists
    existing_user = db.query(User).filter(User.email == user.email).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    
    # Create new user
    hashed_password = get_password_hash(user.password)
    db_user = User(
        email=user.email,
        company_name=user.company_name,
        hashed_password=hashed_password
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    
    # Create access token
    access_token = create_access_token(data={"sub": user.email})
    
    logger.info(f"✅ User registered: {user.email}")
    return {"access_token": access_token, "token_type": "bearer"}

@app.post("/api/auth/login", response_model=Token)
async def login(user: UserLogin, db=Depends(get_db)):
    """Login user"""
    # Authenticate user
    db_user = authenticate_user(db, user.email, user.password)
    if not db_user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password"
        )
    
    # Create access token
    access_token = create_access_token(data={"sub": user.email})
    
    logger.info(f"✅ User logged in: {user.email}")
    return {"access_token": access_token, "token_type": "bearer"}

@app.get("/api/auth/me")
async def get_current_user_info(current_user: User = Depends(get_current_user)):
    """Get current user info"""
    return {
        "email": current_user.email,
        "company_name": current_user.company_name,
        "is_active": current_user.is_active,
        "created_at": current_user.created_at
    }

# Campaign Management
@app.post("/api/campaigns")
async def create_campaign(
    campaign: CampaignCreate,
    current_user: User = Depends(get_current_user),
    db=Depends(get_db)
):
    """Create new campaign"""
    db_campaign = Campaign(
        name=campaign.name,
        keyword=campaign.keyword,
        product_price=campaign.product_price,
        budget=campaign.budget,
        target_cvr=campaign.target_cvr,
        owner_id=current_user.id
    )
    db.add(db_campaign)
    db.commit()
    db.refresh(db_campaign)
    
    logger.info(f"✅ Campaign created: {campaign.name} by {current_user.email}")
    return {"message": "Campaign created successfully", "campaign_id": db_campaign.id}

@app.get("/api/campaigns")
async def get_campaigns(
    current_user: User = Depends(get_current_user),
    db=Depends(get_db)
):
    """Get user's campaigns"""
    campaigns = db.query(Campaign).filter(Campaign.owner_id == current_user.id).all()
    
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

# AI Ad Generation
@app.post("/api/generate-ads")
async def generate_ads(
    campaign_id: int,
    current_user: User = Depends(get_current_user),
    db=Depends(get_db)
):
    """Generate 3 ad variants using AI"""
    # Get campaign
    campaign = db.query(Campaign).filter(
        Campaign.id == campaign_id,
        Campaign.owner_id == current_user.id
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
            
            # Calculate profit score
            profitability = analytics_engine.calculate_ad_profitability(
                {"ad_id": ad_id, "headline": ad_content["headline"]}, 
                campaign
            )
            
            # Save to database
            db_ad = Ad(
                ad_id=ad_id,
                headline=ad_content["headline"],
                description=ad_content["description"],
                variant=variant,
                profit_score=profitability["profit_score"],
                campaign_id=campaign.id
            )
            db.add(db_ad)
            
            generated_ads.append({
                "ad_id": ad_id,
                "headline": ad_content["headline"],
                "description": ad_content["description"],
                "variant": variant,
                "profit_score": profitability["profit_score"],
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

# Human-in-the-Loop Approval
@app.get("/api/pending-ads")
async def get_pending_ads(
    current_user: User = Depends(get_current_user),
    db=Depends(get_db)
):
    """Get pending ads for approval"""
    # Get user's campaigns
    campaign_ids = [c.id for c in db.query(Campaign).filter(Campaign.owner_id == current_user.id).all()]
    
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
            "profit_score": ad.profit_score,
            "campaign_name": ad.campaign.name,
            "created_at": ad.created_at
        }
        for ad in pending_ads
    ]

@app.post("/api/approve-ad/{ad_id}")
async def approve_ad(
    ad_id: str,
    current_user: User = Depends(get_current_user),
    db=Depends(get_db)
):
    """Approve an ad"""
    # Get ad and verify ownership
    ad = db.query(Ad).filter(Ad.ad_id == ad_id).first()
    if not ad:
        raise HTTPException(status_code=404, detail="Ad not found")
    
    # Verify user owns this campaign
    campaign = db.query(Campaign).filter(
        Campaign.id == ad.campaign_id,
        Campaign.owner_id == current_user.id
    ).first()
    
    if not campaign:
        raise HTTPException(status_code=403, detail="Access denied")
    
    # Approve ad
    ad.status = "approved"
    db.commit()
    
    logger.info(f"✅ Ad approved: {ad_id} by {current_user.email}")
    return {"message": "Ad approved successfully"}

@app.post("/api/reject-ad/{ad_id}")
async def reject_ad(
    ad_id: str,
    current_user: User = Depends(get_current_user),
    db=Depends(get_db)
):
    """Reject an ad"""
    # Get ad and verify ownership
    ad = db.query(Ad).filter(Ad.ad_id == ad_id).first()
    if not ad:
        raise HTTPException(status_code=404, detail="Ad not found")
    
    # Verify user owns this campaign
    campaign = db.query(Campaign).filter(
        Campaign.id == ad.campaign_id,
        Campaign.owner_id == current_user.id
    ).first()
    
    if not campaign:
        raise HTTPException(status_code=403, detail="Access denied")
    
    # Reject ad
    ad.status = "rejected"
    db.commit()
    
    logger.info(f"❌ Ad rejected: {ad_id} by {current_user.email}")
    return {"message": "Ad rejected successfully"}

# Simulation & Analytics
@app.post("/api/run-simulation/{campaign_id}")
async def run_simulation(
    campaign_id: int,
    current_user: User = Depends(get_current_user),
    db=Depends(get_db)
):
    """Run simulation for campaign"""
    # Get campaign and verify ownership
    campaign = db.query(Campaign).filter(
        Campaign.id == campaign_id,
        Campaign.owner_id == current_user.id
    ).first()
    
    if not campaign:
        raise HTTPException(status_code=404, detail="Campaign not found")
    
    # Run simulation
    result = analytics_engine.run_simulation(campaign, db)
    
    logger.info(f"🎯 Simulation completed for campaign {campaign_id}")
    return result

@app.get("/api/campaign-analytics/{campaign_id}")
async def get_campaign_analytics(
    campaign_id: int,
    current_user: User = Depends(get_current_user),
    db=Depends(get_db)
):
    """Get campaign analytics"""
    # Get campaign and verify ownership
    campaign = db.query(Campaign).filter(
        Campaign.id == campaign_id,
        Campaign.owner_id == current_user.id
    ).first()
    
    if not campaign:
        raise HTTPException(status_code=404, detail="Campaign not found")
    
    # Get analytics
    totals = analytics_engine.calculate_campaign_totals(campaign, db)
    ranked_ads = analytics_engine.rank_ads_for_optimization(campaign, db)
    
    return {
        "campaign": {
            "id": campaign.id,
            "name": campaign.name,
            "keyword": campaign.keyword,
            "product_price": campaign.product_price,
            "budget": campaign.budget,
            "target_cvr": campaign.target_cvr
        },
        "totals": totals,
        "ranked_ads": ranked_ads
    }

@app.get("/api/dashboard")
async def get_dashboard(
    current_user: User = Depends(get_current_user),
    db=Depends(get_db)
):
    """Get dashboard summary"""
    # Get user's campaigns
    campaigns = db.query(Campaign).filter(Campaign.owner_id == current_user.id).all()
    
    # Calculate totals across all campaigns
    total_campaigns = len(campaigns)
    total_budget = sum(c.budget for c in campaigns)
    
    # Get performance data
    all_performances = []
    for campaign in campaigns:
        performances = db.query(Performance).filter(Performance.campaign_id == campaign.id).all()
        all_performances.extend(performances)
    
    if all_performances:
        total_impressions = sum(p.impressions for p in all_performances)
        total_clicks = sum(p.clicks for p in all_performances)
        total_conversions = sum(p.conversions for p in all_performances)
        total_cost = sum(p.total_cost for p in all_performances)
        total_revenue = sum(p.total_revenue for p in all_performances)
        net_profit = total_revenue - total_cost
        
        avg_cpc = total_cost / total_clicks if total_clicks > 0 else 0
        avg_ctr = total_clicks / total_impressions if total_impressions > 0 else 0
        avg_cvr = total_conversions / total_clicks if total_clicks > 0 else 0
    else:
        total_impressions = total_clicks = total_conversions = 0
        total_cost = total_revenue = net_profit = 0
        avg_cpc = avg_ctr = avg_cvr = 0
    
    return {
        "summary": {
            "total_campaigns": total_campaigns,
            "total_budget": round(total_budget, 2),
            "total_impressions": total_impressions,
            "total_clicks": total_clicks,
            "total_conversions": total_conversions,
            "avg_cpc": round(avg_cpc, 2),
            "avg_ctr": round(avg_ctr, 4),
            "avg_cvr": round(avg_cvr, 4),
            "total_cost": round(total_cost, 2),
            "total_revenue": round(total_revenue, 2),
            "net_profit": round(net_profit, 2),
            "profit_status": "PROFIT" if net_profit > 0 else "LOSS" if net_profit < 0 else "BREAKEVEN"
        },
        "recent_campaigns": [
            {
                "id": c.id,
                "name": c.name,
                "status": c.status,
                "created_at": c.created_at
            }
            for c in sorted(campaigns, key=lambda x: x.created_at, reverse=True)[:5]
        ]
    }

# Root endpoint
@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "application": "AdROI | Cost-Aware AI",
        "version": "3.0.0",
        "status": "production",
        "author": "Sathish B",
        "description": "Production-Grade Cost-Aware Marketing Platform"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8081)
