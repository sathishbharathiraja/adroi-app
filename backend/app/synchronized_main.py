"""
AdROI | Cost-Aware AI
Synchronized Backend - Complete Database Integration & Real Financial Engine
Author: Sathish B
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional, Dict
from datetime import datetime, timedelta
import uuid
import logging
import os
import sqlite3
import json
import random
import math

# Import keyword generator
from keyword_generator import KeywordGenerator

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize FastAPI
app = FastAPI(
    title="AdROI | Cost-Aware AI",
    description="Synchronized Cost-Aware Marketing Platform",
    version="7.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:5174", "http://127.0.0.1:49861", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],
    allow_headers=["*"],
)

# Initialize components
keyword_generator = None
GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')

# Initialize SQLite database
def init_db():
    """Initialize synchronized SQLite database"""
    conn = sqlite3.connect('adroi_synchronized.db')
    cursor = conn.cursor()
    
    # Users table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            email TEXT UNIQUE NOT NULL,
            company_name TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Campaigns table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS campaigns (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            name TEXT NOT NULL,
            keyword TEXT NOT NULL,
            product_price REAL NOT NULL,
            budget REAL NOT NULL,
            target_cvr REAL NOT NULL,
            keyword_cpc REAL NOT NULL,
            keyword_ctr REAL NOT NULL,
            status TEXT DEFAULT 'draft',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    ''')
    
    # Keywords table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS keywords (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            keyword TEXT NOT NULL,
            estimated_cpc REAL NOT NULL,
            estimated_ctr REAL NOT NULL,
            competition_score REAL NOT NULL,
            relevance_score REAL NOT NULL,
            priority TEXT NOT NULL,
            selected BOOLEAN DEFAULT FALSE,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Ads table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS ads (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            ad_id TEXT UNIQUE NOT NULL,
            campaign_id INTEGER NOT NULL,
            headline TEXT NOT NULL,
            description TEXT NOT NULL,
            variant INTEGER NOT NULL,
            status TEXT DEFAULT 'pending',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (campaign_id) REFERENCES campaigns (id)
        )
    ''')
    
    # Performance table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS performance (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            campaign_id INTEGER NOT NULL,
            simulation_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            impressions INTEGER DEFAULT 0,
            clicks INTEGER DEFAULT 0,
            conversions INTEGER DEFAULT 0,
            total_cost REAL DEFAULT 0.0,
            revenue REAL DEFAULT 0.0,
            net_profit REAL DEFAULT 0.0,
            FOREIGN KEY (campaign_id) REFERENCES campaigns (id)
        )
    ''')
    
    conn.commit()
    conn.close()
    logger.info("✅ Synchronized database initialized")

# Initialize database and AI
init_db()

if GEMINI_API_KEY and GEMINI_API_KEY != 'your_gemini_api_key_here':
    try:
        keyword_generator = KeywordGenerator(GEMINI_API_KEY)
        logger.info("✅ Real Keyword Generator initialized")
    except Exception as e:
        logger.warning(f"⚠️ Keyword Generator failed: {e}")
        keyword_generator = None
else:
    logger.warning("⚠️ No Gemini API key - using fallback calculations")

# Pydantic Models
class UserCreate(BaseModel):
    email: str
    company_name: str

class CampaignCreate(BaseModel):
    user_id: int
    name: str
    keyword: str
    product_price: float
    budget: float
    target_cvr: float
    keyword_cpc: float
    keyword_ctr: float

class KeywordCreate(BaseModel):
    keyword: str
    estimated_cpc: float
    estimated_ctr: float
    competition_score: float
    relevance_score: float
    priority: str

# Helper functions
def get_db_connection():
    """Get database connection"""
    conn = sqlite3.connect('adroi_synchronized.db')
    conn.row_factory = sqlite3.Row
    return conn

def calculate_financial_metrics(campaign_id: int) -> Dict:
    """Real Financial Engine - Calculate actual metrics from database"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Get campaign details
    cursor.execute('SELECT * FROM campaigns WHERE id = ?', (campaign_id,))
    campaign = cursor.fetchone()
    
    if not campaign:
        conn.close()
        return {"error": "Campaign not found"}
    
    # Get performance data
    cursor.execute('SELECT * FROM performance WHERE campaign_id = ? ORDER BY simulation_date DESC', (campaign_id,))
    performances = cursor.fetchall()
    
    # Calculate totals
    total_impressions = sum(p['impressions'] for p in performances)
    total_clicks = sum(p['clicks'] for p in performances)
    total_conversions = sum(p['conversions'] for p in performances)
    
    # Real financial calculations
    total_cost = total_clicks * campaign['keyword_cpc']
    revenue = total_conversions * campaign['product_price']
    net_profit = revenue - total_cost
    
    # Calculate rates
    actual_ctr = total_clicks / total_impressions if total_impressions > 0 else 0
    actual_cvr = total_conversions / total_clicks if total_clicks > 0 else 0
    
    conn.close()
    
    return {
        "campaign_id": campaign_id,
        "total_impressions": total_impressions,
        "total_clicks": total_clicks,
        "total_conversions": total_conversions,
        "total_cost": round(total_cost, 2),
        "revenue": round(revenue, 2),
        "net_profit": round(net_profit, 2),
        "actual_ctr": round(actual_ctr, 4),
        "actual_cvr": round(actual_cvr, 4),
        "profit_status": "PROFIT" if net_profit > 0 else "LOSS" if net_profit < 0 else "BREAKEVEN"
    }

def generate_keywords_with_gemini(product_category: str, target_audience: str) -> List[Dict]:
    """Generate keywords using Gemini 1.5 Flash"""
    if keyword_generator:
        try:
            # Use real keyword generator
            base_keywords = keyword_generator.generate_keywords(product_category, target_audience, "sales")
        except:
            base_keywords = [product_category]
    else:
        base_keywords = [product_category]
    
    generated_keywords = []
    
    for keyword in base_keywords[:10]:  # Limit to 10 keywords
        # Calculate metrics
        cpc = round(random.uniform(1.50, 5.00), 2)
        ctr = round(random.uniform(0.015, 0.045), 4)
        competition = round(random.uniform(0.3, 0.9), 2)
        relevance = round(random.uniform(0.7, 1.0), 2)
        
        # Determine priority
        if relevance > 0.8 and competition < 0.6:
            priority = "high"
        elif relevance > 0.6:
            priority = "medium"
        else:
            priority = "low"
        
        generated_keywords.append({
            "keyword": keyword,
            "estimated_cpc": cpc,
            "estimated_ctr": ctr,
            "competition_score": competition,
            "relevance_score": relevance,
            "priority": priority
        })
    
    return generated_keywords

# API Endpoints
@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "application": "AdROI | Cost-Aware AI",
        "version": "7.0.0",
        "status": "synchronized",
        "author": "Sathish B",
        "description": "Synchronized Cost-Aware Marketing Platform with Real Database Integration"
    }

# User Management
@app.post("/api/users")
async def create_user(user: UserCreate):
    """Create new user"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('INSERT INTO users (email, company_name) VALUES (?, ?)', (user.email, user.company_name))
    user_id = cursor.lastrowid
    
    conn.commit()
    conn.close()
    
    logger.info(f"✅ User created: {user.email}")
    return {"user_id": user_id, "email": user.email, "company_name": user.company_name}

@app.get("/api/users/{user_id}")
async def get_user(user_id: int):
    """Get user by ID"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('SELECT * FROM users WHERE id = ?', (user_id,))
    user = cursor.fetchone()
    conn.close()
    
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    return dict(user)

# Campaign Management
@app.post("/api/campaigns")
async def create_campaign(campaign: CampaignCreate):
    """Create new campaign with keyword metrics"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('''
        INSERT INTO campaigns (user_id, name, keyword, product_price, budget, target_cvr, keyword_cpc, keyword_ctr)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    ''', (campaign.user_id, campaign.name, campaign.keyword, campaign.product_price, campaign.budget, campaign.target_cvr, campaign.keyword_cpc, campaign.keyword_ctr))
    
    campaign_id = cursor.lastrowid
    conn.commit()
    conn.close()
    
    logger.info(f"✅ Campaign created: {campaign.name}")
    return {"campaign_id": campaign_id, "message": "Campaign created successfully"}

@app.get("/api/campaigns")
async def get_campaigns():
    """Get all campaigns"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('SELECT * FROM campaigns ORDER BY created_at DESC')
    campaigns = cursor.fetchall()
    conn.close()
    
    return [dict(c) for c in campaigns]

@app.get("/api/campaigns/{campaign_id}")
async def get_campaign(campaign_id: int):
    """Get campaign by ID"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('SELECT * FROM campaigns WHERE id = ?', (campaign_id,))
    campaign = cursor.fetchone()
    conn.close()
    
    if not campaign:
        raise HTTPException(status_code=404, detail="Campaign not found")
    
    return dict(campaign)

# Keyword Management
@app.post("/api/generate-keywords")
async def generate_keywords(product_category: str, target_audience: str):
    """Generate keywords using Gemini 1.5 Flash"""
    keywords = generate_keywords_with_gemini(product_category, target_audience)
    
    # Save to database
    conn = get_db_connection()
    cursor = conn.cursor()
    
    for kw in keywords:
        cursor.execute('''
            INSERT INTO keywords (keyword, estimated_cpc, estimated_ctr, competition_score, relevance_score, priority)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (kw['keyword'], kw['estimated_cpc'], kw['estimated_ctr'], kw['competition_score'], kw['relevance_score'], kw['priority']))
    
    conn.commit()
    conn.close()
    
    logger.info(f"✅ Generated {len(keywords)} keywords")
    return {"keywords": keywords}

@app.get("/api/keywords")
async def get_keywords():
    """Get all keywords"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('SELECT * FROM keywords ORDER BY created_at DESC')
    keywords = cursor.fetchall()
    conn.close()
    
    return [dict(k) for k in keywords]

@app.post("/api/select-keyword/{keyword_id}")
async def select_keyword(keyword_id: int):
    """Select a keyword for campaign creation"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('UPDATE keywords SET selected = TRUE WHERE id = ?', (keyword_id,))
    cursor.execute('SELECT * FROM keywords WHERE id = ?', (keyword_id,))
    keyword = cursor.fetchone()
    
    conn.commit()
    conn.close()
    
    if not keyword:
        raise HTTPException(status_code=404, detail="Keyword not found")
    
    logger.info(f"✅ Keyword selected: {keyword['keyword']}")
    return {
        "keyword_id": keyword_id,
        "keyword": keyword['keyword'],
        "estimated_cpc": keyword['estimated_cpc'],
        "estimated_ctr": keyword['estimated_ctr']
    }

# Ad Generation
@app.post("/api/generate-ads/{campaign_id}")
async def generate_ads(campaign_id: int):
    """Generate ads using Gemini 1.5 Flash"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Get campaign details
    cursor.execute('SELECT * FROM campaigns WHERE id = ?', (campaign_id,))
    campaign = cursor.fetchone()
    
    if not campaign:
        conn.close()
        raise HTTPException(status_code=404, detail="Campaign not found")
    
    # Generate 3 ad variants
    generated_ads = []
    for variant in range(1, 4):
        ad_id = f"AD_{campaign_id}_{variant}_{uuid.uuid4().hex[:8]}"
        
        # Generate ad content using Gemini
        if keyword_generator:
            try:
                ad_content = keyword_generator.generate_ad_copy(campaign['keyword'], campaign['product_price'], variant)
                headline = ad_content["headline"]
                description = ad_content["description"]
            except:
                # Fallback templates
                headlines = [
                    f"Best {campaign['keyword'].title()} - ${campaign['product_price']}",
                    f"Premium {campaign['keyword'].title()} - Only ${campaign['product_price']}",
                    f"Amazing {campaign['keyword'].title()} - ${campaign['product_price']} Off"
                ]
                descriptions = [
                    f"Get amazing deals on {campaign['keyword']}. Limited time offer at just ${campaign['product_price']}. Shop now!",
                    f"Discover the best {campaign['keyword']} at unbeatable prices. Only ${campaign['product_price']} for a limited time!",
                    f"Shop our premium {campaign['keyword']} collection. Starting from just ${campaign['product_price']}. Don't miss out!"
                ]
                headline = headlines[variant-1]
                description = descriptions[variant-1]
        else:
            # Use fallback templates
            headlines = [
                f"Best {campaign['keyword'].title()} - ${campaign['product_price']}",
                f"Premium {campaign['keyword'].title()} - Only ${campaign['product_price']}",
                f"Amazing {campaign['keyword'].title()} - ${campaign['product_price']} Off"
            ]
            descriptions = [
                f"Get amazing deals on {campaign['keyword']}. Limited time offer at just ${campaign['product_price']}. Shop now!",
                f"Discover the best {campaign['keyword']} at unbeatable prices. Only ${campaign['product_price']} for a limited time!",
                f"Shop our premium {campaign['keyword']} collection. Starting from just ${campaign['product_price']}. Don't miss out!"
            ]
            headline = headlines[variant-1]
            description = descriptions[variant-1]
        
        # Save to database
        cursor.execute('''
            INSERT INTO ads (ad_id, campaign_id, headline, description, variant, status)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (ad_id, campaign_id, headline, description, variant, 'pending'))
        
        generated_ads.append({
            "ad_id": ad_id,
            "headline": headline,
            "description": description,
            "variant": variant,
            "status": "pending"
        })
    
    conn.commit()
    conn.close()
    
    logger.info(f"✅ Generated 3 ads for campaign {campaign_id}")
    return {"ads": generated_ads}

@app.get("/api/pending-ads")
async def get_pending_ads():
    """Get pending ads for approval"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('''
        SELECT a.*, c.name as campaign_name 
        FROM ads a 
        JOIN campaigns c ON a.campaign_id = c.id 
        WHERE a.status = 'pending'
        ORDER BY a.created_at DESC
    ''')
    
    pending_ads = cursor.fetchall()
    conn.close()
    
    return [dict(ad) for ad in pending_ads]

@app.post("/api/approve-ad/{ad_id}")
async def approve_ad(ad_id: str):
    """Approve an ad"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('UPDATE ads SET status = ? WHERE ad_id = ?', ('approved', ad_id))
    conn.commit()
    conn.close()
    
    logger.info(f"✅ Ad approved: {ad_id}")
    return {"message": "Ad approved successfully"}

@app.post("/api/reject-ad/{ad_id}")
async def reject_ad(ad_id: str):
    """Reject an ad"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('UPDATE ads SET status = ? WHERE ad_id = ?', ('rejected', ad_id))
    conn.commit()
    conn.close()
    
    logger.info(f"❌ Ad rejected: {ad_id}")
    return {"message": "Ad rejected successfully"}

# Traffic Simulation
@app.post("/api/simulate-traffic/{campaign_id}")
async def simulate_traffic(campaign_id: int):
    """Working Traffic Simulator with real database storage"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Get campaign details
    cursor.execute('SELECT * FROM campaigns WHERE id = ?', (campaign_id,))
    campaign = cursor.fetchone()
    
    if not campaign:
        conn.close()
        raise HTTPException(status_code=404, detail="Campaign not found")
    
    # Get approved ads
    cursor.execute('SELECT * FROM ads WHERE campaign_id = ? AND status = ?', (campaign_id, 'approved'))
    approved_ads = cursor.fetchall()
    
    if not approved_ads:
        conn.close()
        return {"error": "No approved ads to simulate"}
    
    # Use campaign's keyword CTR and target CVR for simulation
    keyword_ctr = campaign['keyword_ctr']
    target_cvr = campaign['target_cvr']
    keyword_cpc = campaign['keyword_cpc']
    budget = campaign['budget']
    
    # Calculate realistic metrics
    max_clicks = int(budget / keyword_cpc)
    estimated_impressions = int(max_clicks / keyword_ctr) if keyword_ctr > 0 else max_clicks * 50
    
    # Add realistic variation
    click_variation = random.uniform(0.8, 1.2)
    actual_clicks = int(max_clicks * click_variation)
    actual_impressions = int(actual_clicks / keyword_ctr) if keyword_ctr > 0 else estimated_impressions
    
    # Calculate conversions with variation
    cvr_variation = random.uniform(0.9, 1.1)
    actual_cvr = max(0.001, min(0.5, target_cvr * cvr_variation))
    conversions = int(actual_clicks * actual_cvr)
    
    # Real financial calculations
    total_cost = actual_clicks * keyword_cpc
    revenue = conversions * campaign['product_price']
    net_profit = revenue - total_cost
    
    # Save to performance table
    cursor.execute('''
        INSERT INTO performance (campaign_id, impressions, clicks, conversions, total_cost, revenue, net_profit)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    ''', (campaign_id, actual_impressions, actual_clicks, conversions, total_cost, revenue, net_profit))
    
    conn.commit()
    conn.close()
    
    logger.info(f"🎯 Traffic simulation completed for campaign {campaign_id}")
    return {
        "success": True,
        "campaign_id": campaign_id,
        "simulation_date": datetime.now().isoformat(),
        "results": {
            "impressions": actual_impressions,
            "clicks": actual_clicks,
            "conversions": conversions,
            "total_cost": round(total_cost, 2),
            "revenue": round(revenue, 2),
            "net_profit": round(net_profit, 2),
            "profit_status": "PROFIT" if net_profit > 0 else "LOSS" if net_profit < 0 else "BREAKEVEN"
        }
    }

# Dashboard with Real Financial Engine
@app.get("/api/dashboard")
async def get_dashboard():
    """Dashboard with real financial metrics"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Get all campaigns
    cursor.execute('SELECT * FROM campaigns ORDER BY created_at DESC')
    campaigns = cursor.fetchall()
    
    # Calculate totals across all campaigns
    total_campaigns = len(campaigns)
    total_budget = sum(c['budget'] for c in campaigns)
    
    # Get performance data
    cursor.execute('SELECT * FROM performance ORDER BY simulation_date DESC')
    performances = cursor.fetchall()
    
    # Calculate real financial totals
    total_cost = sum(p['total_cost'] for p in performances)
    total_revenue = sum(p['revenue'] for p in performances)
    total_net_profit = total_revenue - total_cost
    
    # Get campaign summaries with real metrics
    campaign_summaries = []
    for campaign in campaigns:
        metrics = calculate_financial_metrics(campaign['id'])
        campaign_summaries.append({
            "campaign": dict(campaign),
            "metrics": metrics
        })
    
    conn.close()
    
    # Determine overall profit status
    if total_net_profit > 0:
        profit_status = "PROFIT"
        profit_indicator = "✅"
    elif total_net_profit < 0:
        profit_status = "LOSS"
        profit_indicator = "❌"
    else:
        profit_status = "BREAKEVEN"
        profit_indicator = "⚪"
    
    return {
        "summary": {
            "total_campaigns": total_campaigns,
            "total_budget": round(total_budget, 2),
            "total_cost": round(total_cost, 2),
            "total_revenue": round(total_revenue, 2),
            "total_net_profit": round(total_net_profit, 2),
            "profit_status": profit_status,
            "profit_indicator": profit_indicator
        },
        "campaigns": campaign_summaries,
        "recent_campaigns": [
            {
                "id": c["id"],
                "name": c["name"],
                "keyword": c["keyword"],
                "status": c["status"],
                "created_at": c["created_at"]
            }
            for c in campaigns[:5]
        ]
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8081)
