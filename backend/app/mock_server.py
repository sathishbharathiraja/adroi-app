#!/usr/bin/env python3
"""Simple Mock Backend for AdROI using http.server"""
import json
from http.server import HTTPServer, BaseHTTPRequestHandler
import threading
import time

# Mock data
DASHBOARD_DATA = {
    "total_campaigns": 5,
    "active_campaigns": 3,
    "total_spend": 2500,
    "total_revenue": 8500,
    "avg_roi": 240
}

CAMPAIGNS = [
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

KEYWORDS = [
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

PENDING_ADS = [
    {
        "id": 1,
        "headline": "Best Running Shoes 2024",
        "description": "Shop our collection of premium running shoes",
        "status": "pending",
        "created_at": "2024-01-15T10:30:00Z"
    }
]

REPORTS = [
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

class APIHandler(BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        print(f"[{time.strftime('%H:%M:%S')}] {format % args}")
    
    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', '*')
        self.end_headers()
        
        response = {}
        
        if self.path == '/':
            response = {"message": "AdROI Backend is running"}
        elif '/api/dashboard' in self.path:
            response = DASHBOARD_DATA
        elif '/api/campaigns' in self.path:
            response = CAMPAIGNS
        elif '/api/keywords' in self.path:
            response = KEYWORDS
        elif '/api/pending-ads' in self.path:
            response = PENDING_ADS
        elif '/api/reports' in self.path:
            response = REPORTS
        else:
            response = {"error": "Not found"}
            self.send_response(404)
        
        self.wfile.write(json.dumps(response).encode())
        print(f"✅ Served: {self.path}")
    
    def do_POST(self):
        content_length = int(self.headers.get('Content-Length', 0))
        body = self.rfile.read(content_length) if content_length > 0 else b'{}'
        
        self.send_response(200)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', '*')
        self.end_headers()
        
        response = {}
        
        if '/api/seo/site-analysis' in self.path:
            response = {
                "website_url": "https://example.com",
                "site_intent": "e-commerce",
                "primary_keywords": ["running shoes", "athletic footwear"],
                "content_gaps": ["shoe reviews", "best shoes 2024"],
                "recommended_strategy": "Focus on product reviews"
            }
        elif '/api/seo/automation-package' in self.path:
            response = {
                "search_ads": [{"headline": "Best Running Shoes", "description": "Shop now", "seo_score": 85}],
                "meta_tags": {"title": "Best Shoes", "description": "Shop now", "seo_score": 82},
                "keywords": [{"keyword": "running shoes", "seo_score": 88}],
                "overall_score": 85
            }
        else:
            response = {"message": "POST request received"}
        
        self.wfile.write(json.dumps(response).encode())
        print(f"✅ Served POST: {self.path}")
    
    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', '*')
        self.end_headers()

def run_server():
    server = HTTPServer(('0.0.0.0', 8004), APIHandler)
    print("🚀 Starting AdROI Mock Backend...")
    print("📡 Server running at: http://localhost:8004")
    print("📚 API Endpoints:")
    print("   - GET /api/dashboard")
    print("   - GET /api/campaigns")
    print("   - GET /api/keywords")
    print("   - GET /api/pending-ads")
    print("   - GET /api/reports")
    print("   - POST /api/seo/site-analysis")
    print("   - POST /api/seo/automation-package")
    print("\n✅ Backend ready! Press Ctrl+C to stop.")
    server.serve_forever()

if __name__ == "__main__":
    run_server()
