"""
AdROI | Cost-Aware AI
Real-Time Enhanced Backend with Live Tracking & ROAS Simulation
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
import asyncio
from collections import defaultdict

# Import keyword generator
from keyword_generator import KeywordGenerator

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize FastAPI
app = FastAPI(
    title="AdROI | Cost-Aware AI",
    description="Real-Time Enhanced Cost-Aware Marketing Platform",
    version="6.0.0",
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

# Real-time tracking storage
real_time_clicks = defaultdict(list)
real_time_impressions = defaultdict(list)
live_campaign_data = defaultdict(dict)

# Initialize SQLite database
def init_db():
    """Initialize real-time enhanced SQLite database"""
    conn = sqlite3.connect('adroi_realtime.db')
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
            target_roas REAL NOT NULL DEFAULT 3.0,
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
            roas REAL NOT NULL DEFAULT 0.0,
            profit_score REAL DEFAULT 0.0,
            status TEXT DEFAULT 'pending',
            campaign_id INTEGER NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (campaign_id) REFERENCES campaigns (id)
        )
    ''')
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS real_time_tracking (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            campaign_id INTEGER NOT NULL,
            ad_id INTEGER NOT NULL,
            event_type TEXT NOT NULL,  -- 'impression', 'click', 'conversion'
            user_id TEXT,
            timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            user_agent TEXT,
            ip_address TEXT,
            conversion_value REAL DEFAULT 0.0,
            FOREIGN KEY (campaign_id) REFERENCES campaigns (id),
            FOREIGN KEY (ad_id) REFERENCES ads (id)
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
            roas REAL DEFAULT 0.0,
            simulation_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (campaign_id) REFERENCES campaigns (id),
            FOREIGN KEY (ad_id) REFERENCES ads (id)
        )
    ''')
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS keyword_requirements (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            requirement_id TEXT UNIQUE NOT NULL,
            product_category TEXT NOT NULL,
            target_audience TEXT NOT NULL,
            budget_range TEXT NOT NULL,
            geographic_target TEXT,
            campaign_goal TEXT NOT NULL,
            generated_keywords TEXT NOT NULL,
            analysis_data TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS simulation_results (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            simulation_id TEXT UNIQUE NOT NULL,
            campaign_id INTEGER NOT NULL,
            simulation_type TEXT NOT NULL,  -- 'ctr', 'cpc', 'roas'
            input_parameters TEXT NOT NULL,
            results TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (campaign_id) REFERENCES campaigns (id)
        )
    ''')
    
    conn.commit()
    conn.close()
    logger.info("✅ Real-time enhanced database initialized")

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
    target_roas: float = 3.0

class KeywordRequirement(BaseModel):
    requirement_id: str
    product_category: str
    target_audience: str
    budget_range: str
    geographic_target: Optional[str] = None
    campaign_goal: str

class SimulationRequest(BaseModel):
    campaign_id: int
    simulation_type: str  # 'ctr', 'cpc', 'roas'
    parameters: Dict

# Helper functions
def get_db_connection():
    """Get database connection"""
    conn = sqlite3.connect('adroi_realtime.db')
    conn.row_factory = sqlite3.Row
    return conn

def generate_keywords_for_requirements(requirements: KeywordRequirement) -> Dict:
    """Generate keywords based on specific requirements"""
    if keyword_generator:
        try:
            # Use real keyword generator
            base_keywords = keyword_generator.generate_keywords(
                requirements.product_category,
                requirements.target_audience,
                requirements.campaign_goal
            )
        except:
            base_keywords = [requirements.product_category]
    else:
        # Fallback keyword generation
        base_keywords = [requirements.product_category]
    
    # Enhance based on requirements
    enhanced_keywords = []
    
    # Geographic targeting
    if requirements.geographic_target:
        geo_keywords = [
            f"{requirements.product_category} in {requirements.geographic_target}",
            f"best {requirements.product_category} {requirements.geographic_target}",
            f"{requirements.geographic_target} {requirements.product_category} deals"
        ]
        enhanced_keywords.extend(geo_keywords)
    
    # Audience-specific keywords
    audience_keywords = [
        f"{requirements.product_category} for {requirements.target_audience}",
        f"{requirements.target_audience} {requirements.product_category}",
        f"affordable {requirements.product_category} {requirements.target_audience}"
    ]
    enhanced_keywords.extend(audience_keywords)
    
    # Goal-specific keywords
    if 'sales' in requirements.campaign_goal.lower():
        goal_keywords = [
            f"buy {requirements.product_category}",
            f"{requirements.product_category} for sale",
            f"discount {requirements.product_category}",
            f"cheap {requirements.product_category}"
        ]
    elif 'leads' in requirements.campaign_goal.lower():
        goal_keywords = [
            f"{requirements.product_category} quote",
            f"{requirements.product_category} consultation",
            f"expert {requirements.product_category}",
            f"professional {requirements.product_category}"
        ]
    else:
        goal_keywords = [
            f"best {requirements.product_category}",
            f"top {requirements.product_category}",
            f"{requirements.product_category} reviews",
            f"{requirements.product_category} comparison"
        ]
    
    enhanced_keywords.extend(goal_keywords)
    
    # Combine and deduplicate
    all_keywords = list(set(base_keywords + enhanced_keywords))
    
    # Analyze each keyword
    keyword_analysis = []
    for keyword in all_keywords[:20]:  # Limit to top 20
        cpc = calculate_enhanced_cpc(keyword)
        ctr = calculate_enhanced_ctr(keyword)
        competition = random.uniform(0.3, 0.9)
        relevance = random.uniform(0.7, 1.0)
        
        keyword_analysis.append({
            "keyword": keyword,
            "estimated_cpc": round(cpc, 2),
            "estimated_ctr": round(ctr, 4),
            "competition_score": round(competition, 2),
            "relevance_score": round(relevance, 2),
            "priority": "high" if relevance > 0.8 and competition < 0.6 else "medium" if relevance > 0.6 else "low"
        })
    
    return {
        "requirement_id": requirements.requirement_id,
        "generated_keywords": keyword_analysis,
        "total_keywords": len(keyword_analysis),
        "high_priority": len([k for k in keyword_analysis if k["priority"] == "high"]),
        "medium_priority": len([k for k in keyword_analysis if k["priority"] == "medium"]),
        "low_priority": len([k for k in keyword_analysis if k["priority"] == "low"])
    }

def calculate_enhanced_cpc(keyword: str) -> float:
    """Calculate CPC using keyword generator or fallback"""
    if keyword_generator:
        try:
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
    
    return round(base_cpc * random.uniform(0.9, 1.2), 2)

def calculate_enhanced_ctr(keyword: str) -> float:
    """Calculate CTR using keyword generator or fallback"""
    if keyword_generator:
        try:
            analysis = keyword_generator.estimate_keyword_performance(keyword)
            competition = analysis.get('competition_score', 0.5)
            base_ctr = 0.02
            return round(base_ctr * (1 + competition), 4)
        except:
            pass
    
    # Enhanced fallback CTR calculation
    base_ctr = 0.02
    
    keyword_lower = keyword.lower()
    high_intent = ['buy', 'price', 'cost', 'cheap', 'best', 'deal', 'discount', 'sale']
    if any(word in keyword_lower for word in high_intent):
        base_ctr *= 1.5
    
    if 'best' in keyword_lower or 'premium' in keyword_lower:
        base_ctr *= 1.2
    
    word_count = len(keyword.split())
    if word_count > 3:
        base_ctr *= 1.1
    
    return round(min(base_ctr, 0.15), 4)

def simulate_ctr_scenarios(campaign_id: int, base_ctr: float) -> Dict:
    """Simulate different CTR scenarios"""
    scenarios = {
        "conservative": base_ctr * 0.8,
        "baseline": base_ctr,
        "optimistic": base_ctr * 1.3,
        "aggressive": base_ctr * 1.6
    }
    
    results = {}
    for scenario, ctr in scenarios.items():
        # Simulate 30 days of traffic
        daily_impressions = 1000
        total_impressions = daily_impressions * 30
        estimated_clicks = int(total_impressions * ctr)
        
        results[scenario] = {
            "ctr": round(ctr, 4),
            "daily_impressions": daily_impressions,
            "estimated_clicks": estimated_clicks,
            "monthly_clicks": estimated_clicks,
            "confidence": "high" if scenario == "baseline" else "medium"
        }
    
    return results

def simulate_cpc_scenarios(campaign_id: int, base_cpc: float, budget: float) -> Dict:
    """Simulate different CPC scenarios"""
    scenarios = {
        "low_cost": base_cpc * 0.7,
        "baseline": base_cpc,
        "high_cost": base_cpc * 1.4,
        "premium": base_cpc * 2.0
    }
    
    results = {}
    for scenario, cpc in scenarios.items():
        max_clicks = int(budget / cpc)
        
        results[scenario] = {
            "cpc": round(cpc, 2),
            "max_clicks": max_clicks,
            "daily_budget": budget / 30,
            "daily_clicks": max_clicks / 30,
            "cost_efficiency": "high" if cpc < base_cpc else "medium" if cpc == base_cpc else "low"
        }
    
    return results

def simulate_roas_scenarios(campaign_id: int, product_price: float, cvr: float, cpc: float, budget: float) -> Dict:
    """Simulate ROAS scenarios"""
    scenarios = {
        "pessimistic": cvr * 0.7,
        "baseline": cvr,
        "optimistic": cvr * 1.3,
        "best_case": cvr * 1.6
    }
    
    results = {}
    for scenario, simulated_cvr in scenarios.items():
        # Calculate metrics
        max_clicks = int(budget / cpc)
        estimated_conversions = int(max_clicks * simulated_cvr)
        revenue = estimated_conversions * product_price
        roas = revenue / budget if budget > 0 else 0
        profit = revenue - budget
        
        results[scenario] = {
            "cvr": round(simulated_cvr, 4),
            "conversions": estimated_conversions,
            "revenue": round(revenue, 2),
            "roas": round(roas, 2),
            "profit": round(profit, 2),
            "profit_margin": round((profit / revenue) * 100, 2) if revenue > 0 else 0,
            "status": "profitable" if roas > 1 else "breakeven" if roas == 1 else "loss"
        }
    
    return results

def track_real_time_event(campaign_id: int, ad_id: int, event_type: str, user_id: str = None):
    """Track real-time events"""
    timestamp = datetime.now()
    
    # Store in memory for real-time access
    if event_type == 'impression':
        real_time_impressions[campaign_id].append({
            'ad_id': ad_id,
            'timestamp': timestamp,
            'user_id': user_id or f"user_{uuid.uuid4().hex[:8]}"
        })
    elif event_type == 'click':
        real_time_clicks[campaign_id].append({
            'ad_id': ad_id,
            'timestamp': timestamp,
            'user_id': user_id or f"user_{uuid.uuid4().hex[:8]}"
        })
    
    # Store in database
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('''
        INSERT INTO real_time_tracking (campaign_id, ad_id, event_type, user_id, timestamp)
        VALUES (?, ?, ?, ?, ?)
    ''', (campaign_id, ad_id, event_type, user_id, timestamp))
    
    conn.commit()
    conn.close()

# API Endpoints
@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "application": "AdROI | Cost-Aware AI",
        "version": "6.0.0",
        "status": "realtime_enhanced",
        "author": "Sathish B",
        "description": "Real-Time Enhanced Cost-Aware Marketing Platform",
        "features": [
            "Real-Time User Tracking",
            "Keyword Generation for Requirements",
            "CTR/CPC/ROAS Simulation",
            "Live Click Tracking"
        ]
    }

@app.post("/api/campaigns")
async def create_campaign(campaign: CampaignCreate):
    """Create new campaign with ROAS tracking"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Calculate enhanced metrics
    estimated_cpc = calculate_enhanced_cpc(campaign.keyword)
    estimated_ctr = calculate_enhanced_ctr(campaign.keyword)
    
    cursor.execute('''
        INSERT INTO campaigns (name, keyword, product_price, budget, target_cvr, target_roas)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', (campaign.name, campaign.keyword, campaign.product_price, campaign.budget, campaign.target_cvr, campaign.target_roas))
    
    campaign_id = cursor.lastrowid
    conn.commit()
    conn.close()
    
    logger.info(f"✅ Campaign created with ROAS tracking: {campaign.name}")
    return {
        "message": "Campaign created successfully", 
        "campaign_id": campaign_id,
        "keyword_analysis": {
            "estimated_cpc": estimated_cpc,
            "estimated_ctr": estimated_ctr,
            "target_roas": campaign.target_roas
        }
    }

@app.post("/api/generate-keywords")
async def generate_keywords(requirements: KeywordRequirement):
    """Generate keywords based on specific requirements"""
    result = generate_keywords_for_requirements(requirements)
    
    # Save to database
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('''
        INSERT INTO keyword_requirements (requirement_id, product_category, target_audience, budget_range, geographic_target, campaign_goal, generated_keywords, analysis_data)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    ''', (
        requirements.requirement_id,
        requirements.product_category,
        requirements.target_audience,
        requirements.budget_range,
        requirements.geographic_target,
        requirements.campaign_goal,
        json.dumps(result["generated_keywords"]),
        json.dumps(result)
    ))
    
    conn.commit()
    conn.close()
    
    logger.info(f"✅ Keywords generated for requirement: {requirements.requirement_id}")
    return result

@app.post("/api/generate-ads")
async def generate_ads(campaign_id: int):
    """Generate 3 ad variants with ROAS calculations"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('SELECT * FROM campaigns WHERE id = ?', (campaign_id,))
    campaign = cursor.fetchone()
    
    if not campaign:
        conn.close()
        raise HTTPException(status_code=404, detail="Campaign not found")
    
    estimated_cpc = calculate_enhanced_cpc(campaign['keyword'])
    estimated_ctr = calculate_enhanced_ctr(campaign['keyword'])
    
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
        
        # Calculate ROAS prediction
        cvr = campaign['target_cvr']
        estimated_conversions_per_click = cvr
        revenue_per_click = estimated_conversions_per_click * campaign['product_price']
        predicted_roas = revenue_per_click / estimated_cpc if estimated_cpc > 0 else 0
        
        # Calculate profit score
        profit_per_conversion = (cvr * campaign['product_price']) - estimated_cpc
        profit_score = max(0, min(1, (profit_per_conversion + 1) / 2))
        
        cursor.execute('''
            INSERT INTO ads (ad_id, headline, description, variant, cpc, ctr, roas, profit_score, campaign_id)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (ad_id, headlines[variant-1], descriptions[variant-1], variant, estimated_cpc, estimated_ctr, predicted_roas, profit_score, campaign_id))
        
        generated_ads.append({
            "ad_id": ad_id,
            "headline": headlines[variant-1],
            "description": descriptions[variant-1],
            "variant": variant,
            "cpc": estimated_cpc,
            "ctr": estimated_ctr,
            "predicted_roas": round(predicted_roas, 2),
            "profit_score": profit_score,
            "status": "pending"
        })
    
    conn.commit()
    conn.close()
    
    logger.info(f"✅ Generated 3 ads with ROAS predictions for campaign {campaign_id}")
    return {
        "success": True,
        "campaign_id": campaign_id,
        "ads": generated_ads
    }

@app.post("/api/simulate/{campaign_id}")
async def run_simulation(campaign_id: int, request: SimulationRequest):
    """Run CTR/CPC/ROAS simulations"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('SELECT * FROM campaigns WHERE id = ?', (campaign_id,))
    campaign = cursor.fetchone()
    
    if not campaign:
        conn.close()
        raise HTTPException(status_code=404, detail="Campaign not found")
    
    simulation_id = f"SIM_{campaign_id}_{request.simulation_type}_{uuid.uuid4().hex[:8]}"
    
    if request.simulation_type == "ctr":
        base_ctr = calculate_enhanced_ctr(campaign['keyword'])
        results = simulate_ctr_scenarios(campaign_id, base_ctr)
    elif request.simulation_type == "cpc":
        base_cpc = calculate_enhanced_cpc(campaign['keyword'])
        results = simulate_cpc_scenarios(campaign_id, base_cpc, campaign['budget'])
    elif request.simulation_type == "roas":
        base_cpc = calculate_enhanced_cpc(campaign['keyword'])
        results = simulate_roas_scenarios(campaign_id, campaign['product_price'], campaign['target_cvr'], base_cpc, campaign['budget'])
    else:
        conn.close()
        raise HTTPException(status_code=400, detail="Invalid simulation type")
    
    # Save simulation results
    cursor.execute('''
        INSERT INTO simulation_results (simulation_id, campaign_id, simulation_type, input_parameters, results)
        VALUES (?, ?, ?, ?, ?)
    ''', (simulation_id, campaign_id, request.simulation_type, json.dumps(request.parameters), json.dumps(results)))
    
    conn.commit()
    conn.close()
    
    logger.info(f"✅ {request.simulation_type.upper()} simulation completed for campaign {campaign_id}")
    return {
        "simulation_id": simulation_id,
        "simulation_type": request.simulation_type,
        "campaign_id": campaign_id,
        "results": results
    }

@app.post("/api/simulate/{campaign_id}/{simulation_type}")
async def run_simulation_simple(campaign_id: int, simulation_type: str, parameters: Dict):
    """Simple simulation endpoint"""
    request = SimulationRequest(
        campaign_id=campaign_id,
        simulation_type=simulation_type,
        parameters=parameters
    )
    return await run_simulation(campaign_id, request)

@app.get("/api/real-time/{campaign_id}")
async def get_real_time_data(campaign_id: int):
    """Get real-time tracking data"""
    # Get recent real-time data
    now = datetime.now()
    one_hour_ago = now - timedelta(hours=1)
    
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Get recent events
    cursor.execute('''
        SELECT event_type, COUNT(*) as count, timestamp
        FROM real_time_tracking 
        WHERE campaign_id = ? AND timestamp > ?
        GROUP BY event_type, strftime('%Y-%m-%d %H:00', timestamp)
        ORDER BY timestamp DESC
        LIMIT 20
    ''', (campaign_id, one_hour_ago))
    
    events = cursor.fetchall()
    conn.close()
    
    # Calculate real-time metrics
    impressions = sum(e['count'] for e in events if e['event_type'] == 'impression')
    clicks = sum(e['count'] for e in events if e['event_type'] == 'click')
    conversions = sum(e['count'] for e in events if e['event_type'] == 'conversion')
    
    real_time_ctr = clicks / impressions if impressions > 0 else 0
    real_time_cvr = conversions / clicks if clicks > 0 else 0
    
    return {
        "campaign_id": campaign_id,
        "current_hour": {
            "impressions": impressions,
            "clicks": clicks,
            "conversions": conversions,
            "ctr": round(real_time_ctr, 4),
            "cvr": round(real_time_cvr, 4),
            "active_users": len(set([f"user_{i}" for i in range(clicks)]))
        },
        "trending_events": [
            {
                "event_type": e['event_type'],
                "count": e['count'],
                "timestamp": e['timestamp']
            }
            for e in events
        ]
    }

@app.post("/api/track/{campaign_id}/{ad_id}")
async def track_event(campaign_id: int, ad_id: int, event_data: Dict):
    """Track real-time events"""
    event_type = event_data.get("event_type", "impression")
    user_id = event_data.get("user_id")
    
    track_real_time_event(campaign_id, ad_id, event_type, user_id)
    
    return {
        "status": "tracked",
        "campaign_id": campaign_id,
        "ad_id": ad_id,
        "event_type": event_type,
        "timestamp": datetime.now().isoformat()
    }

@app.get("/api/dashboard")
async def get_dashboard():
    """Get enhanced dashboard with real-time data"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('SELECT * FROM campaigns ORDER BY created_at DESC')
    campaigns = cursor.fetchall()
    
    cursor.execute('SELECT * FROM performance ORDER BY simulation_date DESC')
    performances = cursor.fetchall()
    
    cursor.execute('''
        SELECT campaign_id, COUNT(*) as total_events,
               SUM(CASE WHEN event_type = 'impression' THEN 1 ELSE 0 END) as impressions,
               SUM(CASE WHEN event_type = 'click' THEN 1 ELSE 0 END) as clicks,
               SUM(CASE WHEN event_type = 'conversion' THEN 1 ELSE 0 END) as conversions
        FROM real_time_tracking 
        GROUP BY campaign_id
    ''')
    real_time_data = cursor.fetchall()
    conn.close()
    
    # Calculate summary
    total_campaigns = len(campaigns)
    total_budget = sum(c['budget'] for c in campaigns)
    
    if performances:
        total_revenue = sum(p['revenue'] for p in performances)
        total_cost = sum(p['total_cost'] for p in performances)
        net_profit = total_revenue - total_cost
        avg_roas = total_revenue / total_cost if total_cost > 0 else 0
    else:
        total_revenue = 0.0
        total_cost = 0.0
        net_profit = 0.0
        avg_roas = 0.0
    
    # Real-time metrics
    total_impressions = sum(r['impressions'] for r in real_time_data)
    total_clicks = sum(r['clicks'] for r in real_time_data)
    total_conversions = sum(r['conversions'] for r in real_time_data)
    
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
        "summary": {
            "total_campaigns": total_campaigns,
            "total_budget": round(total_budget, 2),
            "total_revenue": round(total_revenue, 2),
            "total_cost": round(total_cost, 2),
            "total_net_profit": round(net_profit, 2),
            "avg_roas": round(avg_roas, 2),
            "real_time_metrics": {
                "total_impressions": total_impressions,
                "total_clicks": total_clicks,
                "total_conversions": total_conversions,
                "live_ctr": round(total_clicks / total_impressions, 4) if total_impressions > 0 else 0,
                "live_cvr": round(total_conversions / total_clicks, 4) if total_clicks > 0 else 0
            },
            "profit_status": profit_status,
            "profit_indicator": profit_indicator
        },
        "campaigns": [
            {
                "id": c["id"],
                "name": c["name"],
                "keyword": c["keyword"],
                "status": c["status"],
                "target_roas": c["target_roas"]
            }
            for c in campaigns
        ]
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8085)
