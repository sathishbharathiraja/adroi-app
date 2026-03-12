"""
AdROI | Cost-Aware AI
Working Backend - Simplified but Complete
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

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize FastAPI
app = FastAPI(
    title="AdROI | Cost-Aware AI",
    description="Working Cost-Aware Marketing Platform",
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

# Initialize SQLite database directly
def init_db():
    """Initialize SQLite database"""
    conn = sqlite3.connect('adroi_working.db')
    cursor = conn.cursor()
    
    # Create tables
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
            roi REAL DEFAULT 0.0,
            simulation_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (campaign_id) REFERENCES campaigns (id),
            FOREIGN KEY (ad_id) REFERENCES ads (id)
        )
    ''')
    
    conn.commit()
    conn.close()
    logger.info("✅ Database initialized")

# Initialize database on startup
init_db()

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
    conn = sqlite3.connect('adroi_working.db')
    conn.row_factory = sqlite3.Row
    return conn

def estimate_cpc(keyword: str) -> float:
    """Estimate CPC based on keyword"""
    base_cpc = 2.50
    if len(keyword.split()) > 3:
        base_cpc *= 1.2
    elif any(word in keyword.lower() for word in ['insurance', 'lawyer', 'loan']):
        base_cpc *= 3.0
    return round(base_cpc * 1.1, 2)  # Add some variation

def calculate_profit_metrics(campaign_data: List[Dict]) -> Dict:
    """Calculate profit metrics for dashboard"""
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
    else:
        total_revenue = 0.0
        total_cost = 0.0
        net_profit = 0.0
    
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
        "profit_status": profit_status,
        "profit_indicator": profit_indicator
    }

# API Endpoints
@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "application": "AdROI | Cost-Aware AI",
        "version": "4.0.0",
        "status": "working",
        "author": "Sathish B",
        "description": "Working Cost-Aware Marketing Platform"
    }

@app.post("/api/campaigns")
async def create_campaign(campaign: CampaignCreate):
    """Create new campaign"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('''
        INSERT INTO campaigns (name, keyword, product_price, budget, target_cvr)
        VALUES (?, ?, ?, ?, ?)
    ''', (campaign.name, campaign.keyword, campaign.product_price, campaign.budget, campaign.target_cvr))
    
    campaign_id = cursor.lastrowid
    conn.commit()
    conn.close()
    
    logger.info(f"✅ Campaign created: {campaign.name}")
    return {"message": "Campaign created successfully", "campaign_id": campaign_id}

@app.get("/api/campaigns")
async def get_campaigns():
    """Get all campaigns"""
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
    """Generate 3 ad variants"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Check if campaign exists
    cursor.execute('SELECT * FROM campaigns WHERE id = ?', (campaign_id,))
    campaign = cursor.fetchone()
    
    if not campaign:
        conn.close()
        raise HTTPException(status_code=404, detail="Campaign not found")
    
    # Generate 3 ad variants
    generated_ads = []
    for variant in range(1, 4):
        ad_id = f"AD_{campaign_id}_{variant}_{uuid.uuid4().hex[:8]}"
        
        # Generate ad content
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
        
        estimated_cpc = estimate_cpc(campaign['keyword'])
        
        # Calculate profit score using optimization formula
        cvr = campaign['target_cvr']
        profit_per_conversion = (cvr * campaign['product_price']) - estimated_cpc
        profit_score = max(0, min(1, (profit_per_conversion + 1) / 2))
        
        # Save to database
        cursor.execute('''
            INSERT INTO ads (ad_id, headline, description, variant, cpc, profit_score, campaign_id)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', (ad_id, headlines[variant-1], descriptions[variant-1], variant, estimated_cpc, profit_score, campaign_id))
        
        generated_ads.append({
            "ad_id": ad_id,
            "headline": headlines[variant-1],
            "description": descriptions[variant-1],
            "variant": variant,
            "cpc": estimated_cpc,
            "profit_score": profit_score,
            "status": "pending"
        })
    
    conn.commit()
    conn.close()
    
    logger.info(f"✅ Generated 3 ads for campaign {campaign_id}")
    return {
        "success": True,
        "campaign_id": campaign_id,
        "ads": generated_ads
    }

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
    
    return [
        {
            "ad_id": ad["ad_id"],
            "headline": ad["headline"],
            "description": ad["description"],
            "variant": ad["variant"],
            "cpc": ad["cpc"],
            "profit_score": ad["profit_score"],
            "campaign_name": ad["campaign_name"],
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
    """Click Simulator: Calculate clicks and conversions based on budget and CVR"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Get campaign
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
    
    simulation_results = []
    
    for ad in approved_ads:
        # Calculate clicks based on budget and CPC
        max_clicks = int(campaign['budget'] / ad['cpc'])
        actual_clicks = int(max_clicks * 0.9)  # Use 90% of budget
        
        # Calculate conversions based on target CVR
        cvr = campaign['target_cvr']
        conversions = int(actual_clicks * cvr)
        
        # Apply exact formulas
        total_cost = actual_clicks * ad['cpc']
        revenue = conversions * campaign['product_price']
        net_profit = revenue - total_cost
        
        # Calculate rates
        impressions = actual_clicks * 50  # Assume 2% CTR
        ctr = actual_clicks / impressions if impressions > 0 else 0
        roi = (revenue / total_cost) if total_cost > 0 else 0
        
        # Save to database
        cursor.execute('''
            INSERT INTO performance (campaign_id, ad_id, impressions, clicks, conversions, revenue, total_cost, net_profit, ctr, cvr, roi)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (campaign_id, ad['id'], impressions, actual_clicks, conversions, revenue, total_cost, net_profit, ctr, cvr, roi))
        
        simulation_results.append({
            "ad_id": ad["ad_id"],
            "headline": ad["headline"],
            "impressions": impressions,
            "clicks": actual_clicks,
            "conversions": conversions,
            "cpc": ad["cpc"],
            "ctr": round(ctr, 4),
            "cvr": round(cvr, 4),
            "revenue": round(revenue, 2),
            "total_cost": round(total_cost, 2),
            "net_profit": round(net_profit, 2),
            "roi": round(roi, 2),
            "profit_status": "PROFIT" if net_profit > 0 else "LOSS" if net_profit < 0 else "BREAKEVEN"
        })
    
    conn.commit()
    conn.close()
    
    logger.info(f"🎯 Traffic simulation completed for campaign {campaign_id}")
    return {
        "success": True,
        "campaign_id": campaign_id,
        "simulation_date": datetime.now().isoformat(),
        "results": simulation_results
    }

@app.get("/api/dashboard")
async def get_dashboard():
    """Get dashboard with profit/loss trend data"""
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
    
    # Calculate summary
    summary = calculate_profit_metrics([dict(c) for c in campaigns])
    
    # Create campaign summaries with performance data
    campaign_summaries = []
    for campaign in campaigns:
        campaign_data = dict(campaign)
        
        # Add performance data for this campaign
        campaign_performances = [p for p in performances if p['campaign_id'] == campaign['id']]
        
        if campaign_performances:
            total_revenue = sum(p['revenue'] for p in campaign_performances)
            total_cost = sum(p['total_cost'] for p in campaign_performances)
            net_profit = total_revenue - total_cost
            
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
            "total_impressions": sum(p['impressions'] for p in campaign_performances),
            "total_clicks": sum(p['clicks'] for p in campaign_performances),
            "total_conversions": sum(p['conversions'] for p in campaign_performances),
            "total_revenue": round(total_revenue, 2),
            "total_cost": round(total_cost, 2),
            "net_profit": round(net_profit, 2),
            "avg_ctr": 0.0,
            "avg_cvr": 0.0,
            "avg_roi": 0.0,
            "profit_status": profit_status,
            "profit_indicator": profit_indicator
        })
    
    # Create profit trend data
    profit_trend = []
    for perf in performances:
        profit_trend.append({
            "campaign_name": perf["campaign_name"],
            "net_profit": perf["net_profit"],
            "revenue": perf["revenue"],
            "cost": perf["total_cost"],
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

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8081)
