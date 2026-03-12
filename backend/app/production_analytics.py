"""
AdROI | Cost-Aware AI
Production Analytics Engine with Revenue & Profit Logic
"""

import numpy as np
from typing import Dict, List, Optional, Tuple
from sqlalchemy.orm import Session
from database import Campaign, Ad, Performance, User
from datetime import datetime, timedelta

class ProductionAnalytics:
    """Production Analytics with Financial Calculations"""
    
    def __init__(self):
        self.profit_threshold = 0.0
        
    def calculate_ad_profitability(self, ad: Ad, campaign: Campaign) -> Dict:
        """
        Calculate ad profitability using the formula:
        Profit = (CVR × ProductPrice) - CPC
        """
        # Get latest performance data
        latest_performance = None
        if ad.performances:
            latest_performance = max(ad.performances, key=lambda p: p.simulation_date)
        
        if not latest_performance:
            # Use predicted values if no performance data
            cvr = campaign.target_cvr
            cpc = self.estimate_cpc(campaign.keyword)
        else:
            cvr = latest_performance.cvr
            cpc = latest_performance.cpc
        
        # Calculate profit per click
        profit_per_click = (cvr * campaign.product_price) - cpc
        
        # Calculate total profit (estimated)
        estimated_clicks = 1000  # Base assumption for comparison
        total_profit = profit_per_click * estimated_clicks
        
        # Determine profitability status
        if profit_per_click > 0:
            status = "PROFITABLE"
            risk_level = "LOW"
        elif profit_per_click > -0.5:
            status = "BREAKEVEN"
            risk_level = "MEDIUM"
        else:
            status = "LOSS_MAKING"
            risk_level = "HIGH"
        
        return {
            "profit_per_click": round(profit_per_click, 4),
            "estimated_total_profit": round(total_profit, 2),
            "cvr": cvr,
            "cpc": cpc,
            "product_price": campaign.product_price,
            "status": status,
            "risk_level": risk_level,
            "profit_score": max(0, min(1, (profit_per_click + 1) / 2))  # Normalize to 0-1
        }
    
    def rank_ads_for_optimization(self, campaign: Campaign, db: Session) -> List[Dict]:
        """
        Rank all ads by profitability and recommend winner
        Uses formula: Profit = (CVR × ProductPrice) - CPC
        """
        # Get all ads for this campaign
        ads = db.query(Ad).filter(Ad.campaign_id == campaign.id).all()
        
        # Calculate profitability for each ad
        ranked_ads = []
        for ad in ads:
            profitability = self.calculate_ad_profitability(ad, campaign)
            ranked_ads.append({
                "ad_id": ad.ad_id,
                "headline": ad.headline,
                "description": ad.description,
                "variant": ad.variant,
                "status": ad.status,
                **profitability
            })
        
        # Sort by profit per click (descending)
        ranked_ads.sort(key=lambda x: x["profit_per_click"], reverse=True)
        
        # Add ranking and winner badge
        for i, ad in enumerate(ranked_ads):
            ad["rank"] = i + 1
            ad["is_winner"] = (i == 0 and ad["status"] == "approved")
        
        return ranked_ads
    
    def calculate_campaign_totals(self, campaign: Campaign, db: Session) -> Dict:
        """
        Calculate total campaign metrics from database
        """
        # Get all performance data for this campaign
        performances = db.query(Performance).filter(Performance.campaign_id == campaign.id).all()
        
        if not performances:
            return {
                "total_impressions": 0,
                "total_clicks": 0,
                "total_conversions": 0,
                "avg_cpc": 0.0,
                "avg_ctr": 0.0,
                "avg_cvr": 0.0,
                "total_cost": 0.0,
                "total_revenue": 0.0,
                "net_profit": 0.0,
                "roi": 0.0,
                "profit_status": "NO_DATA"
            }
        
        # Calculate totals
        total_impressions = sum(p.impressions for p in performances)
        total_clicks = sum(p.clicks for p in performances)
        total_conversions = sum(p.conversions for p in performances)
        total_cost = sum(p.total_cost for p in performances)
        total_revenue = sum(p.total_revenue for p in performances)
        net_profit = total_revenue - total_cost
        
        # Calculate averages
        avg_cpc = total_cost / total_clicks if total_clicks > 0 else 0.0
        avg_ctr = total_clicks / total_impressions if total_impressions > 0 else 0.0
        avg_cvr = total_conversions / total_clicks if total_clicks > 0 else 0.0
        roi = (total_revenue / total_cost) if total_cost > 0 else 0.0
        
        # Determine profit status
        if net_profit > 0:
            profit_status = "PROFIT"
        elif net_profit < 0:
            profit_status = "LOSS"
        else:
            profit_status = "BREAKEVEN"
        
        return {
            "total_impressions": total_impressions,
            "total_clicks": total_clicks,
            "total_conversions": total_conversions,
            "avg_cpc": round(avg_cpc, 2),
            "avg_ctr": round(avg_ctr, 4),
            "avg_cvr": round(avg_cvr, 4),
            "total_cost": round(total_cost, 2),
            "total_revenue": round(total_revenue, 2),
            "net_profit": round(net_profit, 2),
            "roi": round(roi, 2),
            "profit_status": profit_status
        }
    
    def estimate_cpc(self, keyword: str) -> float:
        """Estimate CPC based on keyword characteristics"""
        # Base CPC estimation
        base_cpc = 2.50
        
        # Adjust based on keyword length and competition indicators
        if len(keyword.split()) > 3:
            base_cpc *= 1.2  # Long-tail keywords often cheaper
        elif any(word in keyword.lower() for word in ['insurance', 'lawyer', 'loan']):
            base_cpc *= 3.0  # High competition industries
        
        # Add some randomness for realism
        return round(base_cpc * np.random.uniform(0.8, 1.2), 2)
    
    def run_simulation(self, campaign: Campaign, db: Session) -> Dict:
        """
        Run simulation with random distribution based on Target CVR
        """
        # Get approved ads for this campaign
        approved_ads = db.query(Ad).filter(
            Ad.campaign_id == campaign.id,
            Ad.status == "approved"
        ).all()
        
        if not approved_ads:
            return {"error": "No approved ads to simulate"}
        
        # Simulation parameters
        base_impressions = np.random.randint(1000, 50000)
        
        # Generate performance metrics with random distribution
        simulation_results = []
        
        for ad in approved_ads:
            # CTR based on ad quality (random around industry average)
            ctr = np.random.normal(0.02, 0.01)  # 2% average CTR
            ctr = max(0.001, min(0.15, ctr))  # Clamp to realistic range
            
            # Calculate clicks
            clicks = int(base_impressions * ctr)
            
            # CVR based on target with variation
            cvr = np.random.normal(campaign.target_cvr, 0.02)
            cvr = max(0.001, min(0.5, cvr))  # Clamp to realistic range
            
            # Calculate conversions
            conversions = int(clicks * cvr)
            
            # Calculate financial metrics
            cpc = self.estimate_cpc(campaign.keyword)
            total_cost = clicks * cpc
            total_revenue = conversions * campaign.product_price
            net_profit = total_revenue - total_cost
            roi = (total_revenue / total_cost) if total_cost > 0 else 0
            
            # Save to database
            performance = Performance(
                campaign_id=campaign.id,
                ad_id=ad.id,
                impressions=base_impressions,
                clicks=clicks,
                conversions=conversions,
                cpc=cpc,
                ctr=ctr,
                cvr=cvr,
                total_cost=total_cost,
                total_revenue=total_revenue,
                net_profit=net_profit,
                roi=roi
            )
            db.add(performance)
            
            simulation_results.append({
                "ad_id": ad.ad_id,
                "headline": ad.headline,
                "impressions": base_impressions,
                "clicks": clicks,
                "conversions": conversions,
                "cpc": round(cpc, 2),
                "ctr": round(ctr, 4),
                "cvr": round(cvr, 4),
                "total_cost": round(total_cost, 2),
                "total_revenue": round(total_revenue, 2),
                "net_profit": round(net_profit, 2),
                "roi": round(roi, 2)
            })
        
        db.commit()
        
        return {
            "success": True,
            "campaign_id": campaign.id,
            "simulation_date": datetime.now().isoformat(),
            "results": simulation_results
        }
