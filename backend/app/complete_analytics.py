"""
AdROI | Cost-Aware AI
Complete Analytics Engine with Exact Formulas
"""

import numpy as np
from typing import Dict, List, Optional, Tuple
from sqlalchemy.orm import Session
from complete_database import Campaign, Ad, Performance, User
from datetime import datetime, timedelta

class CompleteAnalytics:
    """Complete Analytics with Exact Formula Implementation"""
    
    def __init__(self):
        self.profit_threshold = 0.0
        
    def calculate_total_cost(self, clicks: int, cpc: float) -> float:
        """
        Exact formula: Total Cost = Clicks × CPC
        """
        return clicks * cpc
    
    def calculate_revenue(self, conversions: int, product_price: float) -> float:
        """
        Exact formula: Revenue = Conversions × Product Price
        """
        return conversions * product_price
    
    def calculate_net_profit(self, revenue: float, total_cost: float) -> float:
        """
        Exact formula: Net Profit = Revenue - Total Cost
        """
        return revenue - total_cost
    
    def calculate_ad_profit(self, ad: Ad, campaign: Campaign) -> Dict:
        """
        Optimization formula: Profit = (CVR × Price) - CPC
        """
        # Get latest performance data for this ad
        latest_performance = None
        if ad.performances:
            latest_performance = max(ad.performances, key=lambda p: p.simulation_date)
        
        if latest_performance:
            cvr = latest_performance.cvr
            cpc = ad.cpc
        else:
            # Use target CVR from campaign if no performance data
            cvr = campaign.target_cvr
            cpc = ad.cpc
        
        # Apply exact optimization formula
        profit_per_conversion = (cvr * campaign.product_price) - cpc
        
        # Calculate total estimated profit (assuming 1000 clicks)
        estimated_clicks = 1000
        estimated_conversions = int(estimated_clicks * cvr)
        total_revenue = self.calculate_revenue(estimated_conversions, campaign.product_price)
        total_cost = self.calculate_total_cost(estimated_clicks, cpc)
        net_profit = self.calculate_net_profit(total_revenue, total_cost)
        
        # Determine profitability status
        if profit_per_conversion > 0:
            status = "PROFITABLE"
            risk_level = "LOW"
        elif profit_per_conversion > -0.5:
            status = "BREAKEVEN"
            risk_level = "MEDIUM"
        else:
            status = "LOSS_MAKING"
            risk_level = "HIGH"
        
        return {
            "profit_per_conversion": round(profit_per_conversion, 4),
            "estimated_total_profit": round(net_profit, 2),
            "cvr": cvr,
            "cpc": cpc,
            "product_price": campaign.product_price,
            "status": status,
            "risk_level": risk_level,
            "profit_score": max(0, min(1, (profit_per_conversion + 1) / 2))  # Normalize to 0-1
        }
    
    def rank_ads_by_profit(self, campaign: Campaign, db: Session) -> List[Dict]:
        """
        Rank ads by profit using optimization formula and recommend best
        """
        # Get all ads for this campaign
        ads = db.query(Ad).filter(Ad.campaign_id == campaign.id).all()
        
        # Calculate profit for each ad
        ranked_ads = []
        for ad in ads:
            profit_analysis = self.calculate_ad_profit(ad, campaign)
            ranked_ads.append({
                "ad_id": ad.ad_id,
                "headline": ad.headline,
                "description": ad.description,
                "variant": ad.variant,
                "status": ad.status,
                "cpc": ad.cpc,
                **profit_analysis
            })
        
        # Sort by profit per conversion (descending) - optimization formula
        ranked_ads.sort(key=lambda x: x["profit_per_conversion"], reverse=True)
        
        # Add ranking and winner badge
        for i, ad in enumerate(ranked_ads):
            ad["rank"] = i + 1
            ad["is_winner"] = (i == 0 and ad["status"] == "approved")
        
        return ranked_ads
    
    def simulate_traffic(self, campaign: Campaign, db: Session) -> Dict:
        """
        Click Simulator: Calculate clicks and conversions based on budget and CVR
        """
        # Get approved ads for this campaign
        approved_ads = db.query(Ad).filter(
            Ad.campaign_id == campaign.id,
            Ad.status == "approved"
        ).all()
        
        if not approved_ads:
            return {"error": "No approved ads to simulate"}
        
        simulation_results = []
        
        for ad in approved_ads:
            # Calculate clicks based on budget and CPC
            max_clicks = int(campaign.budget / ad.cpc)
            
            # Generate realistic clicks with some variation
            actual_clicks = int(max_clicks * np.random.uniform(0.8, 1.0))
            
            # Calculate conversions based on target CVR with variation
            cvr = np.random.normal(campaign.target_cvr, 0.02)
            cvr = max(0.001, min(0.5, cvr))  # Clamp to realistic range
            
            conversions = int(actual_clicks * cvr)
            
            # Apply exact formulas
            total_cost = self.calculate_total_cost(actual_clicks, ad.cpc)
            revenue = self.calculate_revenue(conversions, campaign.product_price)
            net_profit = self.calculate_net_profit(revenue, total_cost)
            
            # Calculate rates
            impressions = actual_clicks * 50  # Assume 2% CTR for impressions
            ctr = actual_clicks / impressions if impressions > 0 else 0
            roi = (revenue / total_cost) if total_cost > 0 else 0
            
            # Save to database
            performance = Performance(
                campaign_id=campaign.id,
                ad_id=ad.id,
                impressions=impressions,
                clicks=actual_clicks,
                conversions=conversions,
                revenue=revenue,
                total_cost=total_cost,
                net_profit=net_profit,
                ctr=ctr,
                cvr=cvr,
                roi=roi
            )
            db.add(performance)
            
            simulation_results.append({
                "ad_id": ad.ad_id,
                "headline": ad.headline,
                "impressions": impressions,
                "clicks": actual_clicks,
                "conversions": conversions,
                "cpc": ad.cpc,
                "ctr": round(ctr, 4),
                "cvr": round(cvr, 4),
                "revenue": round(revenue, 2),
                "total_cost": round(total_cost, 2),
                "net_profit": round(net_profit, 2),
                "roi": round(roi, 2),
                "profit_status": "PROFIT" if net_profit > 0 else "LOSS" if net_profit < 0 else "BREAKEVEN"
            })
        
        db.commit()
        
        return {
            "success": True,
            "campaign_id": campaign.id,
            "simulation_date": datetime.now().isoformat(),
            "results": simulation_results
        }
    
    def get_campaign_summary(self, campaign: Campaign, db: Session) -> Dict:
        """
        Get complete campaign summary with profit/loss indicators
        """
        # Get all performance data for this campaign
        performances = db.query(Performance).filter(Performance.campaign_id == campaign.id).all()
        
        if not performances:
            return {
                "campaign": {
                    "id": campaign.id,
                    "name": campaign.name,
                    "keyword": campaign.keyword,
                    "product_price": campaign.product_price,
                    "budget": campaign.budget,
                    "target_cvr": campaign.target_cvr,
                    "status": campaign.status
                },
                "total_impressions": 0,
                "total_clicks": 0,
                "total_conversions": 0,
                "total_revenue": 0.0,
                "total_cost": 0.0,
                "net_profit": 0.0,
                "avg_ctr": 0.0,
                "avg_cvr": 0.0,
                "avg_roi": 0.0,
                "profit_status": "NO_DATA",
                "profit_indicator": "⚪"
            }
        
        # Calculate totals using exact formulas
        total_impressions = sum(p.impressions for p in performances)
        total_clicks = sum(p.clicks for p in performances)
        total_conversions = sum(p.conversions for p in performances)
        total_revenue = sum(p.revenue for p in performances)
        total_cost = sum(p.total_cost for p in performances)
        net_profit = sum(p.net_profit for p in performances)
        
        # Calculate averages
        avg_ctr = total_clicks / total_impressions if total_impressions > 0 else 0
        avg_cvr = total_conversions / total_clicks if total_clicks > 0 else 0
        avg_roi = (total_revenue / total_cost) if total_cost > 0 else 0
        
        # Determine profit status and indicator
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
            "campaign": {
                "id": campaign.id,
                "name": campaign.name,
                "keyword": campaign.keyword,
                "product_price": campaign.product_price,
                "budget": campaign.budget,
                "target_cvr": campaign.target_cvr,
                "status": campaign.status
            },
            "total_impressions": total_impressions,
            "total_clicks": total_clicks,
            "total_conversions": total_conversions,
            "total_revenue": round(total_revenue, 2),
            "total_cost": round(total_cost, 2),
            "net_profit": round(net_profit, 2),
            "avg_ctr": round(avg_ctr, 4),
            "avg_cvr": round(avg_cvr, 4),
            "avg_roi": round(avg_roi, 2),
            "profit_status": profit_status,
            "profit_indicator": profit_indicator
        }
    
    def get_dashboard_data(self, user: User, db: Session) -> Dict:
        """
        Get dashboard data with profit/loss trend data for Recharts
        """
        # Get user's campaigns
        campaigns = db.query(Campaign).filter(Campaign.owner_id == user.id).all()
        
        campaign_summaries = []
        profit_trend = []
        
        for campaign in campaigns:
            summary = self.get_campaign_summary(campaign, db)
            campaign_summaries.append(summary)
            
            # Add to profit trend data
            if summary["net_profit"] != 0:
                profit_trend.append({
                    "campaign_name": campaign.name,
                    "net_profit": summary["net_profit"],
                    "revenue": summary["total_revenue"],
                    "cost": summary["total_cost"],
                    "profit_status": summary["profit_status"],
                    "date": campaign.created_at.strftime("%Y-%m-%d")
                })
        
        # Calculate overall totals
        total_campaigns = len(campaigns)
        total_budget = sum(c.budget for c in campaigns)
        total_revenue = sum(s["total_revenue"] for s in campaign_summaries)
        total_cost = sum(s["total_cost"] for s in campaign_summaries)
        total_net_profit = sum(s["net_profit"] for s in campaign_summaries)
        
        # Overall profit indicator
        if total_net_profit > 0:
            overall_status = "PROFIT"
            overall_indicator = "✅"
        elif total_net_profit < 0:
            overall_status = "LOSS"
            overall_indicator = "❌"
        else:
            overall_status = "BREAKEVEN"
            overall_indicator = "⚪"
        
        return {
            "summary": {
                "total_campaigns": total_campaigns,
                "total_budget": round(total_budget, 2),
                "total_revenue": round(total_revenue, 2),
                "total_cost": round(total_cost, 2),
                "total_net_profit": round(total_net_profit, 2),
                "profit_status": overall_status,
                "profit_indicator": overall_indicator
            },
            "campaigns": campaign_summaries,
            "profit_trend": sorted(profit_trend, key=lambda x: x["date"]),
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
