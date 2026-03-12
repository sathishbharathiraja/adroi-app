"""
Simple Working Backend for AdROI
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import uvicorn

app = FastAPI(title="AdROI Backend", version="1.0.0")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:64566"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {"message": "AdROI Backend is running"}

@app.get("/api/dashboard")
async def get_dashboard():
    return {
        "total_campaigns": 5,
        "active_campaigns": 3,
        "total_spend": 2500,
        "total_revenue": 8500,
        "avg_roi": 240
    }

@app.get("/api/campaigns/{user_id}")
async def get_campaigns(user_id: int):
    return [
        {
            "id": 1,
            "name": "Summer Sale Campaign",
            "keyword": "running shoes",
            "product_price": 120,
            "budget": 500,
            "target_cvr": 0.04,
            "predicted_cpc": 2.5,
            "predicted_ctr": 0.05,
            "status": "active"
        }
    ]

@app.get("/api/keywords")
async def get_keywords():
    return [
        {
            "keyword": "running shoes",
            "predicted_cpc": 2.5,
            "predicted_ctr": 0.05,
            "search_volume": 12000,
            "competition": "medium",
            "search_intent": "commercial",
            "quality_score": 8
        }
    ]

@app.get("/api/pending-ads")
async def get_pending_ads():
    return [
        {
            "id": 1,
            "headline": "Best Running Shoes 2024",
            "description": "Shop our collection of premium running shoes",
            "status": "pending",
            "created_at": "2024-01-15T10:30:00Z"
        }
    ]

@app.get("/api/reports/{user_id}")
async def get_reports(user_id: int):
    return [
        {
            "id": 1,
            "campaign_name": "Summer Sale Campaign",
            "date": "2024-01-15",
            "impressions": 10000,
            "clicks": 500,
            "conversions": 25,
            "spend": 250,
            "revenue": 850,
            "roi": 240
        }
    ]

if __name__ == "__main__":
    print("🚀 Starting AdROI Backend...")
    print("📡 Server will be available at: http://localhost:8004")
    print("📚 API Documentation: http://localhost:8004/docs")
    uvicorn.run(app, host="0.0.0.0", port=8004)
