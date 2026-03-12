"""
AdROI | Research Framework Alignment
Enhanced Backend with Scikit-learn CPC Prediction & Performance Balancing
Author: Sathish B
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
from datetime import datetime, timedelta
import uuid
import logging
import os
import sqlite3
import json
import random
import math

# Import CPC predictor
from cpc_predictor import cpc_predictor
from keyword_generator import KeywordGenerator

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize FastAPI
app = FastAPI(
    title="AdROI | Research Framework Alignment",
    description="Enhanced Cost-Aware Marketing Platform with CPC Prediction",
    version="8.0.0",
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
def init_research_db():
    """Initialize research-aligned SQLite database"""
    conn = sqlite3.connect('adroi_research.db')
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
    
    # Campaigns table (enhanced)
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
            predicted_cpc REAL NOT NULL,
            performance_warning TEXT,
            status TEXT DEFAULT 'draft',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    ''')
    
    # Keywords table (enhanced)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS keywords (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            keyword TEXT NOT NULL,
            estimated_cpc REAL NOT NULL,
            estimated_ctr REAL NOT NULL,
            competition_score REAL NOT NULL,
            relevance_score REAL NOT NULL,
            priority TEXT NOT NULL,
            predicted_cpc REAL NOT NULL,
            performance_warning TEXT,
            selected BOOLEAN DEFAULT FALSE,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Ads table (enhanced)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS ads (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            ad_id TEXT UNIQUE NOT NULL,
            campaign_id INTEGER NOT NULL,
            headline TEXT NOT NULL,
            description TEXT NOT NULL,
            variant INTEGER NOT NULL,
            predicted_cpc REAL NOT NULL,
            performance_forecast TEXT,
            status TEXT DEFAULT 'pending',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (campaign_id) REFERENCES campaigns (id)
        )
    ''')
    
    # Performance table (enhanced with ROAS)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS performance (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            campaign_id INTEGER NOT NULL,
            simulation_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            impressions INTEGER DEFAULT 0,
            clicks INTEGER DEFAULT 0,
            conversions INTEGER DEFAULT 0,
            cpc REAL DEFAULT 0.0,
            total_cost REAL DEFAULT 0.0,
            revenue REAL DEFAULT 0.0,
            roas REAL DEFAULT 0.0,
            net_profit REAL DEFAULT 0.0,
            performance_warning TEXT,
            FOREIGN KEY (campaign_id) REFERENCES campaigns (id)
        )
    ''')
    
    conn.commit()
    conn.close()
    logger.info("✅ Research-aligned database initialized")

# Initialize database and AI
init_research_db()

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
    predicted_cpc: float

class KeywordCreate(BaseModel):
    keyword: str
    estimated_cpc: float
    estimated_ctr: float
    competition_score: float
    relevance_score: float
    priority: str
    predicted_cpc: float

class AdEdit(BaseModel):
    headline: str
    description: str

# Helper functions
def get_db_connection():
    """Get database connection"""
    conn = sqlite3.connect('adroi_research.db')
    conn.row_factory = sqlite3.Row
    return conn

def calculate_enhanced_financial_metrics(campaign_id: int) -> Dict:
    """Enhanced Financial Engine with ROAS calculation"""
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
    
    # Enhanced financial calculations
    avg_cpc = campaign['predicted_cpc']  # Use predicted CPC
    total_cost = total_clicks * avg_cpc
    revenue = total_conversions * campaign['product_price']
    
    # ROAS calculation (ensure never 0.00x if revenue > 0)
    roas = revenue / total_cost if total_cost > 0 and revenue > 0 else 0.0
    roas = max(roas, 0.01) if revenue > 0 else 0.0  # Minimum 0.01x if revenue exists
    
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
        "avg_cpc": round(avg_cpc, 2),
        "total_cost": round(total_cost, 2),
        "revenue": round(revenue, 2),
        "roas": round(roas, 2),
        "net_profit": round(net_profit, 2),
        "actual_ctr": round(actual_ctr, 4),
        "actual_cvr": round(actual_cvr, 4),
        "profit_status": "PROFIT" if net_profit > 0 else "LOSS" if net_profit < 0 else "BREAKEVEN"
    }

def get_average_cpc() -> float:
    """Get average CPC from database"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('SELECT AVG(predicted_cpc) as avg_cpc FROM keywords')
    result = cursor.fetchone()
    avg_cpc = result['avg_cpc'] if result and result['avg_cpc'] else 2.0
    
    conn.close()
    return avg_cpc

def generate_keywords_with_prediction(product_category: str, target_audience: str) -> List[Dict]:
    """Generate keywords with CPC prediction"""
    if keyword_generator:
        try:
            base_keywords = keyword_generator.generate_keywords(product_category, target_audience, "sales")
        except:
            base_keywords = [product_category]
    else:
        base_keywords = [product_category]
    
    generated_keywords = []
    average_cpc = get_average_cpc()
    
    for keyword in base_keywords[:10]:
        # Calculate metrics
        estimated_cpc = round(random.uniform(1.50, 5.00), 2)
        estimated_ctr = round(random.uniform(0.015, 0.045), 4)
        competition = round(random.uniform(0.3, 0.9), 2)
        relevance = round(random.uniform(0.7, 1.0), 2)
        
        # Predict CPC using Linear Regression
        predicted_cpc = cpc_predictor.predict_cpc(keyword, competition, relevance, estimated_ctr)
        
        # Get performance warning
        warning = cpc_predictor.get_performance_warning(predicted_cpc, average_cpc, estimated_ctr)
        
        # Determine priority
        if relevance > 0.8 and competition < 0.6:
            priority = "high"
        elif relevance > 0.6:
            priority = "medium"
        else:
            priority = "low"
        
        generated_keywords.append({
            "keyword": keyword,
            "estimated_cpc": estimated_cpc,
            "estimated_ctr": estimated_ctr,
            "competition_score": competition,
            "relevance_score": relevance,
            "priority": priority,
            "predicted_cpc": predicted_cpc,
            "performance_warning": json.dumps(warning)
        })
    
    return generated_keywords

# API Endpoints
@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "application": "AdROI | Research Framework Alignment",
        "version": "8.0.0",
        "status": "research_aligned",
        "author": "Sathish B",
        "description": "Enhanced Cost-Aware Marketing Platform with CPC Prediction",
        "features": ["Scikit-learn CPC Prediction", "Performance Balancing", "ROAS Engine", "Research Aligned"]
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

# Enhanced Campaign Management
@app.post("/api/campaigns")
async def create_campaign(campaign: CampaignCreate):
    """Create campaign with CPC prediction"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Get performance warning
    average_cpc = get_average_cpc()
    warning = cpc_predictor.get_performance_warning(campaign.predicted_cpc, average_cpc, campaign.keyword_ctr)
    
    cursor.execute('''
        INSERT INTO campaigns (user_id, name, keyword, product_price, budget, target_cvr, keyword_cpc, keyword_ctr, predicted_cpc, performance_warning)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', (campaign.user_id, campaign.name, campaign.keyword, campaign.product_price, campaign.budget, campaign.target_cvr, campaign.keyword_cpc, campaign.keyword_ctr, campaign.predicted_cpc, json.dumps(warning)))
    
    campaign_id = cursor.lastrowid
    conn.commit()
    conn.close()
    
    logger.info(f"✅ Campaign created with CPC prediction: {campaign.name}")
    return {"campaign_id": campaign_id, "message": "Campaign created successfully", "predicted_cpc": campaign.predicted_cpc}

@app.get("/api/campaigns")
async def get_campaigns():
    """Get all campaigns with predictions"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('SELECT * FROM campaigns ORDER BY created_at DESC')
    campaigns = cursor.fetchall()
    conn.close()
    
    return [dict(c) for c in campaigns]

# Enhanced Keyword Generation with Prediction
@app.post("/api/generate-keywords")
async def generate_keywords(product_category: str, target_audience: str):
    """Generate keywords with CPC prediction"""
    keywords = generate_keywords_with_prediction(product_category, target_audience)
    
    # Save to database
    conn = get_db_connection()
    cursor = conn.cursor()
    
    for kw in keywords:
        cursor.execute('''
            INSERT INTO keywords (keyword, estimated_cpc, estimated_ctr, competition_score, relevance_score, priority, predicted_cpc, performance_warning)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        ''', (kw['keyword'], kw['estimated_cpc'], kw['estimated_ctr'], kw['competition_score'], kw['relevance_score'], kw['priority'], kw['predicted_cpc'], kw['performance_warning']))
    
    conn.commit()
    conn.close()
    
    logger.info(f"✅ Generated {len(keywords)} keywords with CPC prediction")
    return {"keywords": keywords}

@app.get("/api/keywords")
async def get_keywords():
    """Get all keywords with predictions"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('SELECT * FROM keywords ORDER BY created_at DESC')
    keywords = cursor.fetchall()
    conn.close()
    
    # Parse performance warnings
    result = []
    for kw in keywords:
        kw_dict = dict(kw)
        if kw_dict['performance_warning']:
            try:
                kw_dict['performance_warning'] = json.loads(kw_dict['performance_warning'])
            except:
                kw_dict['performance_warning'] = {"warning": False, "message": "No warning"}
        result.append(kw_dict)
    
    return result

@app.post("/api/select-keyword/{keyword_id}")
async def select_keyword(keyword_id: int):
    """Select keyword with auto-fill CPC/CTR"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('UPDATE keywords SET selected = TRUE WHERE id = ?', (keyword_id,))
    cursor.execute('SELECT * FROM keywords WHERE id = ?', (keyword_id,))
    keyword = cursor.fetchone()
    
    conn.commit()
    conn.close()
    
    if not keyword:
        raise HTTPException(status_code=404, detail="Keyword not found")
    
    keyword_dict = dict(keyword)
    if keyword_dict['performance_warning']:
        try:
            keyword_dict['performance_warning'] = json.loads(keyword_dict['performance_warning'])
        except:
            pass
    
    logger.info(f"✅ Keyword selected with prediction: {keyword_dict['keyword']}")
    return {
        "keyword_id": keyword_id,
        "keyword": keyword_dict['keyword'],
        "estimated_cpc": keyword_dict['estimated_cpc'],
        "estimated_ctr": keyword_dict['estimated_ctr'],
        "predicted_cpc": keyword_dict['predicted_cpc'],
        "performance_warning": keyword_dict.get('performance_warning')
    }

# Enhanced Ad Generation with Performance Forecast
@app.post("/api/generate-ads/{campaign_id}")
async def generate_ads(campaign_id: int):
    """Generate ads with performance forecast"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Get campaign details
    cursor.execute('SELECT * FROM campaigns WHERE id = ?', (campaign_id,))
    campaign = cursor.fetchone()
    
    if not campaign:
        conn.close()
        raise HTTPException(status_code=404, detail="Campaign not found")
    
    # Generate 3 ad variants with performance forecast
    generated_ads = []
    for variant in range(1, 4):
        ad_id = f"AD_{campaign_id}_{variant}_{uuid.uuid4().hex[:8]}"
        
        # Generate ad content
        if keyword_generator:
            try:
                ad_content = keyword_generator.generate_ad_copy(campaign['keyword'], campaign['product_price'], variant)
                headline = ad_content["headline"]
                description = ad_content["description"]
            except:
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
        
        # Predict CPC for this ad
        predicted_cpc = cpc_predictor.predict_cpc(headline, 0.7, 0.8, campaign['keyword_ctr'])
        
        # Generate performance forecast
        forecast = {
            "predicted_cpc": predicted_cpc,
            "estimated_ctr": campaign['keyword_ctr'],
            "estimated_conversions": int((campaign['budget'] / predicted_cpc) * campaign['keyword_ctr'] * campaign['target_cvr']),
            "estimated_revenue": 0,
            "estimated_roas": 0,
            "performance_warning": {}
        }
        
        # Calculate forecast metrics
        estimated_clicks = campaign['budget'] / predicted_cpc
        estimated_conversions = estimated_clicks * campaign['keyword_ctr'] * campaign['target_cvr']
        estimated_revenue = estimated_conversions * campaign['product_price']
        estimated_roas = estimated_revenue / campaign['budget'] if campaign['budget'] > 0 else 0
        
        forecast.update({
            "estimated_conversions": int(estimated_conversions),
            "estimated_revenue": round(estimated_revenue, 2),
            "estimated_roas": round(estimated_roas, 2)
        })
        
        # Get performance warning
        average_cpc = get_average_cpc()
        forecast["performance_warning"] = cpc_predictor.get_performance_warning(predicted_cpc, average_cpc, campaign['keyword_ctr'])
        
        # Save to database
        cursor.execute('''
            INSERT INTO ads (ad_id, campaign_id, headline, description, variant, predicted_cpc, performance_forecast)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', (ad_id, campaign_id, headline, description, variant, predicted_cpc, json.dumps(forecast)))
        
        generated_ads.append({
            "ad_id": ad_id,
            "headline": headline,
            "description": description,
            "variant": variant,
            "predicted_cpc": predicted_cpc,
            "performance_forecast": forecast,
            "status": "pending"
        })
    
    conn.commit()
    conn.close()
    
    logger.info(f"✅ Generated 3 ads with performance forecast for campaign {campaign_id}")
    return {"ads": generated_ads}

@app.get("/api/pending-ads")
async def get_pending_ads():
    """Get pending ads with performance forecasts"""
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
    
    # Parse performance forecasts
    result = []
    for ad in pending_ads:
        ad_dict = dict(ad)
        if ad_dict['performance_forecast']:
            try:
                ad_dict['performance_forecast'] = json.loads(ad_dict['performance_forecast'])
            except:
                ad_dict['performance_forecast'] = {}
        result.append(ad_dict)
    
    return result

# Human-in-the-Loop with Re-prediction
@app.post("/api/edit-ad/{ad_id}")
async def edit_ad(ad_id: str, ad_edit: AdEdit):
    """Edit ad and re-run CPC prediction"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Get current ad
    cursor.execute('SELECT * FROM ads WHERE ad_id = ?', (ad_id,))
    ad = cursor.fetchone()
    
    if not ad:
        conn.close()
        raise HTTPException(status_code=404, detail="Ad not found")
    
    # Get campaign for CTR
    cursor.execute('SELECT keyword_ctr FROM campaigns WHERE id = ?', (ad['campaign_id'],))
    campaign = cursor.fetchone()
    
    # Re-predict CPC for new headline
    new_predicted_cpc = cpc_predictor.predict_cpc(ad_edit.headline, 0.7, 0.8, campaign['keyword_ctr'])
    
    # Update ad
    cursor.execute('''
        UPDATE ads SET headline = ?, description = ?, predicted_cpc = ?
        WHERE ad_id = ?
    ''', (ad_edit.headline, ad_edit.description, new_predicted_cpc, ad_id))
    
    # Generate new performance forecast
    forecast = {
        "predicted_cpc": new_predicted_cpc,
        "re_predicted": True,
        "original_cpc": ad['predicted_cpc']
    }
    
    cursor.execute('UPDATE ads SET performance_forecast = ? WHERE ad_id = ?', (json.dumps(forecast), ad_id))
    
    conn.commit()
    conn.close()
    
    logger.info(f"✅ Ad edited and CPC re-predicted: {ad_id}")
    return {
        "message": "Ad updated successfully",
        "new_predicted_cpc": new_predicted_cpc,
        "performance_forecast": forecast
    }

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

# Enhanced Traffic Simulation with ROAS
@app.post("/api/simulate-traffic/{campaign_id}")
async def simulate_traffic(campaign_id: int):
    """Enhanced traffic simulation with ROAS tracking"""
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
    
    # Use predicted CPC for simulation
    predicted_cpc = campaign['predicted_cpc']
    keyword_ctr = campaign['keyword_ctr']
    target_cvr = campaign['target_cvr']
    budget = campaign['budget']
    product_price = campaign['product_price']
    
    # Calculate realistic metrics
    max_clicks = int(budget / predicted_cpc)
    estimated_impressions = int(max_clicks / keyword_ctr) if keyword_ctr > 0 else max_clicks * 50
    
    # Add variation
    click_variation = random.uniform(0.8, 1.2)
    actual_clicks = int(max_clicks * click_variation)
    actual_impressions = int(actual_clicks / keyword_ctr) if keyword_ctr > 0 else estimated_impressions
    
    # Calculate conversions
    cvr_variation = random.uniform(0.9, 1.1)
    actual_cvr = max(0.001, min(0.5, target_cvr * cvr_variation))
    conversions = int(actual_clicks * actual_cvr)
    
    # Enhanced financial calculations
    total_cost = actual_clicks * predicted_cpc
    revenue = conversions * product_price
    roas = revenue / total_cost if total_cost > 0 and revenue > 0 else 0.0
    roas = max(roas, 0.01) if revenue > 0 else 0.0
    net_profit = revenue - total_cost
    
    # Get performance warning
    average_cpc = get_average_cpc()
    warning = cpc_predictor.get_performance_warning(predicted_cpc, average_cpc, keyword_ctr)
    
    # Save to performance table
    cursor.execute('''
        INSERT INTO performance (campaign_id, impressions, clicks, conversions, cpc, total_cost, revenue, roas, net_profit, performance_warning)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', (campaign_id, actual_impressions, actual_clicks, conversions, predicted_cpc, total_cost, revenue, roas, net_profit, json.dumps(warning)))
    
    conn.commit()
    conn.close()
    
    logger.info(f"🎯 Enhanced traffic simulation completed for campaign {campaign_id}")
    return {
        "success": True,
        "campaign_id": campaign_id,
        "simulation_date": datetime.now().isoformat(),
        "results": {
            "impressions": actual_impressions,
            "clicks": actual_clicks,
            "conversions": conversions,
            "cpc": round(predicted_cpc, 2),
            "total_cost": round(total_cost, 2),
            "revenue": round(revenue, 2),
            "roas": round(roas, 2),
            "net_profit": round(net_profit, 2),
            "profit_status": "PROFIT" if net_profit > 0 else "LOSS" if net_profit < 0 else "BREAKEVEN",
            "performance_warning": warning
        }
    }

# Enhanced Dashboard with ROAS
@app.get("/api/dashboard")
async def get_dashboard():
    """Enhanced dashboard with ROAS and predictions"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Get all campaigns
    cursor.execute('SELECT * FROM campaigns ORDER BY created_at DESC')
    campaigns = cursor.fetchall()
    
    # Calculate totals
    total_campaigns = len(campaigns)
    total_budget = sum(c['budget'] for c in campaigns)
    
    # Get performance data
    cursor.execute('SELECT * FROM performance ORDER BY simulation_date DESC')
    performances = cursor.fetchall()
    
    # Calculate enhanced financial totals
    total_cost = sum(p['total_cost'] for p in performances)
    total_revenue = sum(p['revenue'] for p in performances)
    total_net_profit = total_revenue - total_cost
    
    # Calculate average ROAS
    valid_roas_values = [p['roas'] for p in performances if p['roas'] > 0]
    avg_roas = sum(valid_roas_values) / len(valid_roas_values) if valid_roas_values else 0.0
    
    # Get campaign summaries with enhanced metrics
    campaign_summaries = []
    for campaign in campaigns:
        metrics = calculate_enhanced_financial_metrics(campaign['id'])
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
            "avg_roas": round(avg_roas, 2),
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
                "predicted_cpc": c["predicted_cpc"],
                "created_at": c["created_at"]
            }
            for c in campaigns[:5]
        ]
    }

# CPC Predictor Info
@app.get("/api/cpc-predictor/info")
async def get_cpc_predictor_info():
    """Get CPC predictor model information"""
    return cpc_predictor.get_model_info()

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8081)
