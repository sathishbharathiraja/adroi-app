"""
AdROI | Cost-Aware AI
Test Backend - Simple Working Version
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Dict
import uuid
import hashlib
from datetime import datetime

# Initialize FastAPI
app = FastAPI(
    title="AdROI | Cost-Aware AI",
    description="Test Backend",
    version="3.0.0"
)

# CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:5174"],
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],
    allow_headers=["*"],
)

# Simple in-memory storage
users = {}
campaigns = {}
ads = {}

# Pydantic Models
class UserRegister(BaseModel):
    email: str
    company_name: str
    password: str

class UserLogin(BaseModel):
    email: str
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

# Simple auth functions
def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode()).hexdigest()

def verify_password(password: str, hashed: str) -> bool:
    return hash_password(password) == hashed

def create_token(email: str) -> str:
    return f"token_{uuid.uuid4().hex}_{email}"

# Authentication Endpoints
@app.post("/api/auth/register", response_model=Token)
async def register(user: UserRegister):
    """Register new user"""
    if user.email in users:
        raise HTTPException(status_code=400, detail="Email already registered")
    
    # Create user
    users[user.email] = {
        "email": user.email,
        "company_name": user.company_name,
        "password": hash_password(user.password),
        "created_at": datetime.now()
    }
    
    # Create token
    token = create_token(user.email)
    
    return {"access_token": token, "token_type": "bearer"}

@app.post("/api/auth/login", response_model=Token)
async def login(user: UserLogin):
    """Login user"""
    if user.email not in users:
        raise HTTPException(status_code=401, detail="Incorrect email or password")
    
    if not verify_password(user.password, users[user.email]["password"]):
        raise HTTPException(status_code=401, detail="Incorrect email or password")
    
    token = create_token(user.email)
    return {"access_token": token, "token_type": "bearer"}

@app.get("/api/auth/me")
async def get_current_user_info():
    """Get current user info (simplified)"""
    return {
        "email": "test@example.com",
        "company_name": "Test Company",
        "is_active": True,
        "created_at": datetime.now()
    }

# Campaign Management
@app.post("/api/campaigns")
async def create_campaign(campaign: CampaignCreate):
    """Create new campaign"""
    campaign_id = len(campaigns) + 1
    campaigns[campaign_id] = {
        "id": campaign_id,
        "name": campaign.name,
        "keyword": campaign.keyword,
        "product_price": campaign.product_price,
        "budget": campaign.budget,
        "target_cvr": campaign.target_cvr,
        "status": "draft",
        "created_at": datetime.now()
    }
    
    return {"message": "Campaign created successfully", "campaign_id": campaign_id}

@app.get("/api/campaigns")
async def get_campaigns():
    """Get campaigns"""
    return list(campaigns.values())

# Ad Generation
@app.post("/api/generate-ads")
async def generate_ads(campaign_id: int):
    """Generate 3 ad variants"""
    if campaign_id not in campaigns:
        raise HTTPException(status_code=404, detail="Campaign not found")
    
    campaign = campaigns[campaign_id]
    generated_ads = []
    
    for variant in range(1, 4):
        ad_id = f"AD_{campaign_id}_{variant}_{uuid.uuid4().hex[:8]}"
        
        headlines = [
            f"Best {campaign.keyword.title()} - ${campaign.product_price}",
            f"Premium {campaign.keyword.title()} - Only ${campaign.product_price}",
            f"Amazing {campaign.keyword.title()} - ${campaign.product_price} Off"
        ]
        
        descriptions = [
            f"Get amazing deals on {campaign.keyword}. Limited time offer at just ${campaign.product_price}. Shop now!",
            f"Discover the best {campaign.keyword} at unbeatable prices. Only ${campaign.product_price} for a limited time!",
            f"Shop our premium {campaign.keyword} collection. Starting from just ${campaign.product_price}. Don't miss out!"
        ]
        
        ads[ad_id] = {
            "ad_id": ad_id,
            "headline": headlines[variant-1],
            "description": descriptions[variant-1],
            "variant": variant,
            "profit_score": 0.8,
            "status": "pending",
            "campaign_id": campaign_id,
            "created_at": datetime.now()
        }
        
        generated_ads.append({
            "ad_id": ad_id,
            "headline": headlines[variant-1],
            "description": descriptions[variant-1],
            "variant": variant,
            "profit_score": 0.8,
            "status": "pending"
        })
    
    return {
        "success": True,
        "campaign_id": campaign_id,
        "ads": generated_ads
    }

@app.get("/api/pending-ads")
async def get_pending_ads():
    """Get pending ads"""
    pending = [ad for ad in ads.values() if ad["status"] == "pending"]
    
    return [
        {
            "ad_id": ad["ad_id"],
            "headline": ad["headline"],
            "description": ad["description"],
            "variant": ad["variant"],
            "profit_score": ad["profit_score"],
            "campaign_name": campaigns[ad["campaign_id"]]["name"],
            "created_at": ad["created_at"]
        }
        for ad in pending
    ]

@app.post("/api/approve-ad/{ad_id}")
async def approve_ad(ad_id: str):
    """Approve an ad"""
    if ad_id not in ads:
        raise HTTPException(status_code=404, detail="Ad not found")
    
    ads[ad_id]["status"] = "approved"
    return {"message": "Ad approved successfully"}

@app.post("/api/reject-ad/{ad_id}")
async def reject_ad(ad_id: str):
    """Reject an ad"""
    if ad_id not in ads:
        raise HTTPException(status_code=404, detail="Ad not found")
    
    ads[ad_id]["status"] = "rejected"
    return {"message": "Ad rejected successfully"}

@app.get("/api/dashboard")
async def get_dashboard():
    """Get dashboard summary"""
    return {
        "summary": {
            "total_campaigns": len(campaigns),
            "total_budget": sum(c["budget"] for c in campaigns.values()),
            "total_impressions": 0,
            "total_clicks": 0,
            "total_conversions": 0,
            "avg_cpc": 0.0,
            "avg_ctr": 0.0,
            "avg_cvr": 0.0,
            "total_cost": 0.0,
            "total_revenue": 0.0,
            "net_profit": 0.0,
            "profit_status": "NO_DATA"
        },
        "recent_campaigns": [
            {
                "id": c["id"],
                "name": c["name"],
                "status": c["status"],
                "created_at": c["created_at"]
            }
            for c in sorted(campaigns.values(), key=lambda x: x["created_at"], reverse=True)[:5]
        ]
    }

@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "application": "AdROI | Cost-Aware AI",
        "version": "3.0.0",
        "status": "test_backend",
        "author": "Sathish B",
        "description": "Test Backend - Working Version"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8081)
