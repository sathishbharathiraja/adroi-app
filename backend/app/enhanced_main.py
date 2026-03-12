"""
AdROI | Cost-Aware AI
Enhanced Backend with Real Keyword Generator & Automatic Calculations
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
    description="Enhanced Cost-Aware Marketing Platform with Real Keyword Generator",
    version="5.0.0",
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
    """Initialize enhanced SQLite database"""
    conn = sqlite3.connect('adroi_enhanced.db')
    cursor = conn.cursor()
    
    # Create enhanced tables
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS campaigns (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            keyword TEXT NOT NULL,
            product_price REAL NOT NULL,
            budget REAL NOT NULL,
            target_cvr REAL NOT NULL,
            status TEXT DEFAULT 'draft',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS ads (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            ad_id TEXT UNIQUE NOT NULL,
            headline TEXT NOT NULL,
            description TEXT NOT NULL,
            variant INTEGER NOT NULL,
            cpc REAL NOT NULL,
            ctr REAL NOT NULL,
            profit_score REAL DEFAULT 0.0,
            status TEXT DEFAULT 'pending',
            campaign_id INTEGER NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (campaign_id) REFERENCES campaigns (id)
        )
    ''')
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS performance (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            campaign_id INTEGER NOT NULL,
            ad_id INTEGER NOT NULL,
            impressions INTEGER DEFAULT 0,
            clicks INTEGER DEFAULT 0,
            conversions INTEGER DEFAULT 0,
            revenue REAL DEFAULT 0.0,
            total_cost REAL DEFAULT 0.0,
            net_profit REAL DEFAULT 0.0,
            ctr REAL DEFAULT 0.0,
            cvr REAL DEFAULT 0.0,
            cpc REAL DEFAULT 0.0,
            roi REAL DEFAULT 0.0,
            simulation_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (campaign_id) REFERENCES campaigns (id),
            FOREIGN KEY (ad_id) REFERENCES ads (id)
        )
    ''')
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS keyword_analytics (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            keyword TEXT NOT NULL,
            estimated_cpc REAL NOT NULL,
            estimated_ctr REAL NOT NULL,
            competition_score REAL NOT NULL,
            relevance_score REAL NOT NULL,
            similar_keywords_count INTEGER NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    conn.commit()
    conn.close()
    logger.info("✅ Enhanced database initialized")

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
class CampaignCreate(BaseModel):
    name: str
    keyword: str
    product_price: float
    budget: float
    target_cvr: float

# Helper functions
def get_db_connection():
    """Get database connection"""
    conn = sqlite3.connect('adroi_enhanced.db')
    conn.row_factory = sqlite3.Row
    return conn

def calculate_enhanced_cpc(keyword: str) -> float:
    """Calculate CPC using keyword generator or fallback"""
    if keyword_generator:
        try:
            # Use real keyword generator
            analysis = keyword_generator.estimate_keyword_performance(keyword)
            return analysis['estimated_cpc']
        except:
            pass
    
    # Enhanced fallback calculation
    base_cpc = 2.50
    
    # Industry multipliers
    high_cpc_keywords = ['insurance', 'lawyer', 'loan', 'mortgage', 'attorney', 'credit']
    medium_cpc_keywords = ['software', 'training', 'course', 'education', 'health']
    
    keyword_lower = keyword.lower()
    
    if any(word in keyword_lower for word in high_cpc_keywords):
        base_cpc *= 4.0
    elif any(word in keyword_lower for word in medium_cpc_keywords):
        base_cpc *= 2.0
    
    # Length-based adjustment
    word_count = len(keyword.split())
    if word_count > 4:
        base_cpc *= 0.8  # Long-tail keywords cheaper
    elif word_count == 1:
        base_cpc *= 1.5  # Single word expensive
    
    # Add realistic variation
    return round(base_cpc * random.uniform(0.9, 1.2), 2)

def calculate_enhanced_ctr(keyword: str) -> float:
    """Calculate CTR using keyword generator or fallback"""
    if keyword_generator:
        try:
            analysis = keyword_generator.estimate_keyword_performance(keyword)
            # Convert competition score to CTR estimate
            competition = analysis.get('competition_score', 0.5)
            # Higher competition = higher CTR (more valuable)
            base_ctr = 0.02  # 2% base CTR
            return round(base_ctr * (1 + competition), 4)
        except:
            pass
    
    # Enhanced fallback CTR calculation
    base_ctr = 0.02  # 2% industry average
    
    # Keyword characteristics
    keyword_lower = keyword.lower()
    
    # High-intent keywords have higher CTR
    high_intent = ['buy', 'price', 'cost', 'cheap', 'best', 'deal', 'discount', 'sale']
    if any(word in keyword_lower for word in high_intent):
        base_ctr *= 1.5
    
    # Brand vs generic
    if 'best' in keyword_lower or 'premium' in keyword_lower:
        base_ctr *= 1.2
    
    # Length adjustment
    word_count = len(keyword.split())
    if word_count > 3:
        base_ctr *= 1.1  # Long-tail often higher CTR
    
    return round(min(base_ctr, 0.15), 4)  # Cap at 15%

def calculate_profit_metrics(campaign_data: List[Dict]) -> Dict:
    """Calculate comprehensive profit metrics"""
    total_campaigns = len(campaign_data)
    total_budget = sum(c['budget'] for c in campaign_data)
    
    # Get performance data
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM performance')
    performances = cursor.fetchall()
    conn.close()
    
    if performances:
        total_revenue = sum(p['revenue'] for p in performances)
        total_cost = sum(p['total_cost'] for p in performances)
        net_profit = total_revenue - total_cost
        total_clicks = sum(p['clicks'] for p in performances)
        total_impressions = sum(p['impressions'] for p in performances)
        avg_cpc = total_cost / total_clicks if total_clicks > 0 else 0
        avg_ctr = total_clicks / total_impressions if total_impressions > 0 else 0
    else:
        total_revenue = 0.0
        total_cost = 0.0
        net_profit = 0.0
        total_clicks = 0
        total_impressions = 0
        avg_cpc = 0.0
        avg_ctr = 0.0
    
    # Determine profit status
    if net_profit > 0:
        profit_status = "PROFIT"
        profit_indicator = "✅"
    elif net_profit < 0:
        profit_status = "LOSS"
        profit_indicator = "❌"
    else:
        profit_status = "BREAKEVEN"
        profit_indicator = "⚪"
    
    return {
        "total_campaigns": total_campaigns,
        "total_budget": round(total_budget, 2),
        "total_revenue": round(total_revenue, 2),
        "total_cost": round(total_cost, 2),
        "total_net_profit": round(net_profit, 2),
        "total_clicks": total_clicks,
        "total_impressions": total_impressions,
        "avg_cpc": round(avg_cpc, 2),
        "avg_ctr": round(avg_ctr, 4),
        "profit_status": profit_status,
        "profit_indicator": profit_indicator
    }

def save_keyword_analytics(keyword: str, cpc: float, ctr: float):
    """Save keyword analytics to database"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('''
        INSERT INTO keyword_analytics (keyword, estimated_cpc, estimated_ctr, competition_score, relevance_score, similar_keywords_count)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', (keyword, cpc, ctr, 0.5, 0.8, 5))
    
    conn.commit()
    conn.close()

# API Endpoints
@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "application": "AdROI | Cost-Aware AI",
        "version": "5.0.0",
        "status": "enhanced",
        "author": "Sathish B",
        "description": "Enhanced Cost-Aware Marketing Platform with Real Keyword Generator",
        "features": ["Real Keyword Generator", "Automatic CTR/CPC Calculation", "Enhanced Profit Analytics"]
    }

@app.post("/api/campaigns")
async def create_campaign(campaign: CampaignCreate):
    """Create new campaign with automatic keyword analysis"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Calculate enhanced metrics
    estimated_cpc = calculate_enhanced_cpc(campaign.keyword)
    estimated_ctr = calculate_enhanced_ctr(campaign.keyword)
    
    # Save keyword analytics
    save_keyword_analytics(campaign.keyword, estimated_cpc, estimated_ctr)
    
    cursor.execute('''
        INSERT INTO campaigns (name, keyword, product_price, budget, target_cvr)
        VALUES (?, ?, ?, ?, ?)
    ''', (campaign.name, campaign.keyword, campaign.product_price, campaign.budget, campaign.target_cvr))
    
    campaign_id = cursor.lastrowid
    conn.commit()
    conn.close()
    
    logger.info(f"✅ Campaign created with keyword analysis: {campaign.name}")
    return {
        "message": "Campaign created successfully", 
        "campaign_id": campaign_id,
        "keyword_analysis": {
            "estimated_cpc": estimated_cpc,
            "estimated_ctr": estimated_ctr
        }
    }

@app.get("/api/campaigns")
async def get_campaigns():
    """Get all campaigns with keyword analytics"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('SELECT * FROM campaigns ORDER BY created_at DESC')
    campaigns = cursor.fetchall()
    conn.close()
    
    return [
        {
            "id": c["id"],
            "name": c["name"],
            "keyword": c["keyword"],
            "product_price": c["product_price"],
            "budget": c["budget"],
            "target_cvr": c["target_cvr"],
            "status": c["status"],
            "created_at": c["created_at"]
        }
        for c in campaigns
    ]

@app.post("/api/generate-ads")
async def generate_ads(campaign_id: int):
    """Generate 3 ad variants using real keyword generator"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Check if campaign exists
    cursor.execute('SELECT * FROM campaigns WHERE id = ?', (campaign_id,))
    campaign = cursor.fetchone()
    
    if not campaign:
        conn.close()
        raise HTTPException(status_code=404, detail="Campaign not found")
    
    # Get keyword analytics
    estimated_cpc = calculate_enhanced_cpc(campaign['keyword'])
    estimated_ctr = calculate_enhanced_ctr(campaign['keyword'])
    
    # Generate 3 ad variants
    generated_ads = []
    for variant in range(1, 4):
        ad_id = f"AD_{campaign_id}_{variant}_{uuid.uuid4().hex[:8]}"
        
        # Generate ad content using keyword generator or fallback
        if keyword_generator:
            try:
                ad_content = keyword_generator.generate_ad_copy(
                    campaign['keyword'],
                    campaign['product_price'],
                    variant
                )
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
        
        # Calculate profit score using optimization formula
        cvr = campaign['target_cvr']
        profit_per_conversion = (cvr * campaign['product_price']) - estimated_cpc
        profit_score = max(0, min(1, (profit_per_conversion + 1) / 2))
        
        # Save to database with enhanced metrics
        cursor.execute('''
            INSERT INTO ads (ad_id, headline, description, variant, cpc, ctr, profit_score, campaign_id)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        ''', (ad_id, headline, description, variant, estimated_cpc, estimated_ctr, profit_score, campaign_id))
        
        generated_ads.append({
            "ad_id": ad_id,
            "headline": headline,
            "description": description,
            "variant": variant,
            "cpc": estimated_cpc,
            "ctr": estimated_ctr,
            "profit_score": profit_score,
            "status": "pending"
        })
    
    conn.commit()
    conn.close()
    
    logger.info(f"✅ Generated 3 ads with keyword analysis for campaign {campaign_id}")
    return {
        "success": True,
        "campaign_id": campaign_id,
        "keyword_analysis": {
            "keyword": campaign['keyword'],
            "estimated_cpc": estimated_cpc,
            "estimated_ctr": estimated_ctr
        },
        "ads": generated_ads
    }

@app.get("/api/pending-ads")
async def get_pending_ads():
    """Get pending ads with enhanced metrics"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('''
        SELECT a.*, c.name as campaign_name, c.keyword as campaign_keyword
        FROM ads a 
        JOIN campaigns c ON a.campaign_id = c.id 
        WHERE a.status = 'pending'
        ORDER BY a.created_at DESC
    ''')
    
    pending_ads = cursor.fetchall()
    conn.close()
    
    return [
        {
            "ad_id": ad["ad_id"],
            "headline": ad["headline"],
            "description": ad["description"],
            "variant": ad["variant"],
            "cpc": ad["cpc"],
            "ctr": ad["ctr"],
            "profit_score": ad["profit_score"],
            "campaign_name": ad["campaign_name"],
            "campaign_keyword": ad["campaign_keyword"],
            "created_at": ad["created_at"]
        }
        for ad in pending_ads
    ]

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

@app.post("/api/simulate-traffic/{campaign_id}")
async def simulate_traffic(campaign_id: int):
    """Enhanced Traffic Simulator with CTR/CPC calculations"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Get campaign
    cursor.execute('SELECT * FROM campaigns WHERE id = ?', (campaign_id,))
    campaign = cursor.fetchone()
    
    if not campaign:
        conn.close()
        raise HTTPException(status_code=404, detail="Campaign not found")
    
    # Get approved ads with their CTR/CPC
    cursor.execute('SELECT * FROM ads WHERE campaign_id = ? AND status = ?', (campaign_id, 'approved'))
    approved_ads = cursor.fetchall()
    
    if not approved_ads:
        conn.close()
        return {"error": "No approved ads to simulate"}
    
    simulation_results = []
    
    for ad in approved_ads:
        # Use the ad's specific CTR and CPC
        ad_ctr = ad['ctr']
        ad_cpc = ad['cpc']
        
        # Calculate impressions based on budget and CPC
        max_clicks = int(campaign['budget'] / ad_cpc)
        estimated_impressions = int(max_clicks / ad_ctr) if ad_ctr > 0 else max_clicks * 50
        
        # Generate realistic click variation
        click_variation = random.uniform(0.8, 1.2)
        actual_clicks = int(max_clicks * click_variation)
        
        # Calculate impressions from actual clicks and CTR
        actual_impressions = int(actual_clicks / ad_ctr) if ad_ctr > 0 else estimated_impressions
        
        # Calculate conversions based on target CVR with variation
        cvr = campaign['target_cvr']
        cvr_variation = random.uniform(0.9, 1.1)
        actual_cvr = max(0.001, min(0.5, cvr * cvr_variation))
        conversions = int(actual_clicks * actual_cvr)
        
        # Apply exact formulas
        total_cost = actual_clicks * ad_cpc
        revenue = conversions * campaign['product_price']
        net_profit = revenue - total_cost
        
        # Calculate rates
        actual_ctr = actual_clicks / actual_impressions if actual_impressions > 0 else 0
        roi = (revenue / total_cost) if total_cost > 0 else 0
        
        # Save to database
        cursor.execute('''
            INSERT INTO performance (campaign_id, ad_id, impressions, clicks, conversions, revenue, total_cost, net_profit, ctr, cvr, cpc, roi)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (campaign_id, ad['id'], actual_impressions, actual_clicks, conversions, revenue, total_cost, net_profit, actual_ctr, actual_cvr, ad_cpc, roi))
        
        simulation_results.append({
            "ad_id": ad["ad_id"],
            "headline": ad["headline"],
            "impressions": actual_impressions,
            "clicks": actual_clicks,
            "conversions": conversions,
            "cpc": ad_cpc,
            "ctr": round(actual_ctr, 4),
            "cvr": round(actual_cvr, 4),
            "revenue": round(revenue, 2),
            "total_cost": round(total_cost, 2),
            "net_profit": round(net_profit, 2),
            "roi": round(roi, 2),
            "profit_status": "PROFIT" if net_profit > 0 else "LOSS" if net_profit < 0 else "BREAKEVEN"
        })
    
    conn.commit()
    conn.close()
    
    logger.info(f"🎯 Enhanced traffic simulation completed for campaign {campaign_id}")
    return {
        "success": True,
        "campaign_id": campaign_id,
        "simulation_date": datetime.now().isoformat(),
        "results": simulation_results
    }

@app.get("/api/dashboard")
async def get_dashboard():
    """Get enhanced dashboard with comprehensive analytics"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Get campaigns
    cursor.execute('SELECT * FROM campaigns ORDER BY created_at DESC')
    campaigns = cursor.fetchall()
    
    # Get performance data
    cursor.execute('''
        SELECT p.*, c.name as campaign_name 
        FROM performance p 
        JOIN campaigns c ON p.campaign_id = c.id 
        ORDER BY p.simulation_date DESC
    ''')
    performances = cursor.fetchall()
    conn.close()
    
    # Calculate enhanced summary
    summary = calculate_profit_metrics([dict(c) for c in campaigns])
    
    # Create campaign summaries with enhanced performance data
    campaign_summaries = []
    for campaign in campaigns:
        campaign_data = dict(campaign)
        
        # Add performance data for this campaign
        campaign_performances = [p for p in performances if p['campaign_id'] == campaign['id']]
        
        if campaign_performances:
            total_revenue = sum(p['revenue'] for p in campaign_performances)
            total_cost = sum(p['total_cost'] for p in campaign_performances)
            net_profit = total_revenue - total_cost
            total_clicks = sum(p['clicks'] for p in campaign_performances)
            total_impressions = sum(p['impressions'] for p in campaign_performances)
            avg_cpc = total_cost / total_clicks if total_clicks > 0 else 0
            avg_ctr = total_clicks / total_impressions if total_impressions > 0 else 0
            
            if net_profit > 0:
                profit_status = "PROFIT"
                profit_indicator = "✅"
            elif net_profit < 0:
                profit_status = "LOSS"
                profit_indicator = "❌"
            else:
                profit_status = "BREAKEVEN"
                profit_indicator = "⚪"
        else:
            total_revenue = 0.0
            total_cost = 0.0
            net_profit = 0.0
            total_clicks = 0
            total_impressions = 0
            avg_cpc = 0.0
            avg_ctr = 0.0
            profit_status = "NO_DATA"
            profit_indicator = "⚪"
        
        campaign_summaries.append({
            "campaign": {
                "id": campaign["id"],
                "name": campaign["name"],
                "keyword": campaign["keyword"],
                "product_price": campaign["product_price"],
                "budget": campaign["budget"],
                "target_cvr": campaign["target_cvr"],
                "status": campaign["status"]
            },
            "total_impressions": total_impressions,
            "total_clicks": total_clicks,
            "total_conversions": sum(p['conversions'] for p in campaign_performances),
            "total_revenue": round(total_revenue, 2),
            "total_cost": round(total_cost, 2),
            "net_profit": round(net_profit, 2),
            "avg_cpc": round(avg_cpc, 2),
            "avg_ctr": round(avg_ctr, 4),
            "avg_cvr": 0.0,
            "avg_roi": 0.0,
            "profit_status": profit_status,
            "profit_indicator": profit_indicator
        })
    
    # Create enhanced profit trend data
    profit_trend = []
    for perf in performances:
        profit_trend.append({
            "campaign_name": perf["campaign_name"],
            "net_profit": perf["net_profit"],
            "revenue": perf["revenue"],
            "cost": perf["total_cost"],
            "ctr": perf["ctr"],
            "cpc": perf["cpc"],
            "profit_status": "PROFIT" if perf["net_profit"] > 0 else "LOSS" if perf["net_profit"] < 0 else "BREAKEVEN",
            "date": perf["simulation_date"].split()[0] if perf["simulation_date"] else datetime.now().strftime("%Y-%m-%d")
        })
    
    return {
        "summary": summary,
        "campaigns": campaign_summaries,
        "profit_trend": profit_trend,
        "recent_campaigns": [
            {
                "id": c["id"],
                "name": c["name"],
                "status": c["status"],
                "created_at": c["created_at"]
            }
            for c in campaigns[:5]
        ]
    }

@app.get("/api/keyword-analytics")
async def get_keyword_analytics():
    """Get keyword analytics data"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('SELECT * FROM keyword_analytics ORDER BY created_at DESC')
    analytics = cursor.fetchall()
    conn.close()
    
    return [
        {
            "keyword": a["keyword"],
            "estimated_cpc": a["estimated_cpc"],
            "estimated_ctr": a["estimated_ctr"],
            "competition_score": a["competition_score"],
            "relevance_score": a["relevance_score"],
            "similar_keywords_count": a["similar_keywords_count"],
            "created_at": a["created_at"]
        }
        for a in analytics
    ]

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8083)
