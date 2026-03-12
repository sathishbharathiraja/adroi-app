"""
AdROI | Cost-Aware AI
Real Metrics Tracking Simulation Engine
"""

import numpy as np
import pandas as pd
from typing import Dict, List
import random

class SimulationEngine:
    """Real Metrics Tracking with CTR & CPC Simulation"""
    
    def __init__(self):
        self.ad_history = None
        self.simulation_cache = {}
        
    def load_ad_history(self, csv_path: str):
        """Load ad history for realistic simulation"""
        self.ad_history = pd.read_csv(csv_path)
        return self.ad_history
    
    def calculate_ctr(self, keyword: str, relevance_score: float, competition_score: float) -> float:
        """
        Calculate CTR using probability distribution based on keyword relevance
        Logic: CTR = (RelevanceScore × 0.05) + RandomNoise
        """
        # Base CTR calculation
        base_ctr = relevance_score * 0.05
        
        # Add competition factor (higher competition = slightly lower CTR)
        competition_factor = 1.0 - (competition_score * 0.02)
        
        # Add random noise for realism
        random_noise = np.random.normal(0, 0.01)
        
        # Calculate final CTR
        ctr = base_ctr * competition_factor + random_noise
        
        # Ensure CTR is within realistic bounds (0.1% to 15%)
        ctr = max(0.001, min(0.15, ctr))
        
        return round(ctr, 4)
    
    def calculate_dynamic_cpc(self, keyword: str, competition_score: float, 
                           estimated_cpc: float) -> float:
        """
        Calculate CPC dynamically based on competition
        Higher competition keywords must result in higher predicted CPC
        """
        # Base CPC from historical data
        base_cpc = estimated_cpc
        
        # Competition multiplier (higher competition = higher CPC)
        competition_multiplier = 1.0 + (competition_score * 0.8)
        
        # Add market volatility
        volatility = np.random.normal(1.0, 0.1)
        
        # Calculate dynamic CPC
        dynamic_cpc = base_cpc * competition_multiplier * volatility
        
        # Ensure CPC is within realistic bounds ($0.50 to $20.00)
        dynamic_cpc = max(0.50, min(20.00, dynamic_cpc))
        
        return round(dynamic_cpc, 2)
    
    def simulate_ad_performance(self, ad_data: Dict, estimated_clicks: int = None) -> Dict:
        """
        Simulate complete ad performance metrics
        """
        keyword = ad_data.get('keyword', '')
        relevance_score = ad_data.get('relevance_score', 0.5)
        competition_score = ad_data.get('competition_score', 0.5)
        estimated_cpc = ad_data.get('estimated_cpc', 2.50)
        
        # Calculate CTR
        ctr = self.calculate_ctr(keyword, relevance_score, competition_score)
        
        # Calculate CPC dynamically
        dynamic_cpc = self.calculate_dynamic_cpc(keyword, competition_score, estimated_cpc)
        
        # Estimate impressions and clicks
        if estimated_clicks is None:
            # Generate realistic click estimates based on CTR and assumed impressions
            base_impressions = np.random.randint(1000, 50000)
            estimated_clicks = int(base_impressions * ctr)
        else:
            base_impressions = int(estimated_clicks / ctr) if ctr > 0 else 10000
        
        # Calculate conversions and revenue
        cvr = self._estimate_cvr(keyword, relevance_score)
        conversions = int(estimated_clicks * cvr)
        revenue_per_conversion = np.random.uniform(50, 300)  # Realistic revenue range
        total_revenue = conversions * revenue_per_conversion
        
        # Calculate financial metrics
        total_cost = estimated_clicks * dynamic_cpc
        profit = total_revenue - total_cost
        roi = (total_revenue / total_cost) if total_cost > 0 else 0
        
        # Calculate efficiency metrics
        cost_per_conversion = total_cost / conversions if conversions > 0 else dynamic_cpc
        revenue_per_click = total_revenue / estimated_clicks if estimated_clicks > 0 else 0
        
        return {
            'keyword': keyword,
            'impressions': base_impressions,
            'clicks': estimated_clicks,
            'ctr': ctr,
            'cpc': dynamic_cpc,
            'cvr': cvr,
            'conversions': conversions,
            'revenue_per_conversion': round(revenue_per_conversion, 2),
            'total_revenue': round(total_revenue, 2),
            'total_cost': round(total_cost, 2),
            'profit': round(profit, 2),
            'roi': round(roi, 2),
            'cost_per_conversion': round(cost_per_conversion, 2),
            'revenue_per_click': round(revenue_per_click, 2),
            'relevance_score': relevance_score,
            'competition_score': competition_score,
            'efficiency_score': self._calculate_efficiency_score(ctr, dynamic_cpc, cvr)
        }
    
    def _estimate_cvr(self, keyword: str, relevance_score: float) -> float:
        """Estimate CVR based on keyword relevance and patterns"""
        # Base CVR from relevance
        base_cvr = relevance_score * 0.08  # Max 8% conversion rate
        
        # Add keyword type adjustments
        keyword_lower = keyword.lower()
        if any(word in keyword_lower for word in ['buy', 'purchase', 'order', 'price']):
            base_cvr *= 1.5  # Higher CVR for transactional keywords
        elif any(word in keyword_lower for word in ['review', 'compare', 'best']):
            base_cvr *= 0.7  # Lower CVR for research keywords
        
        # Add random variation
        cvr = base_cvr * np.random.normal(1.0, 0.2)
        
        # Ensure CVR is realistic (0.5% to 20%)
        cvr = max(0.005, min(0.20, cvr))
        
        return round(cvr, 4)
    
    def _calculate_efficiency_score(self, ctr: float, cpc: float, cvr: float) -> float:
        """Calculate efficiency score for ad performance"""
        # Normalize metrics
        normalized_ctr = min(ctr / 0.10, 1.0)  # Normalize to 10% max CTR
        normalized_cpc = max(1.0 - (cpc / 10.0), 0.0)  # Lower CPC is better
        normalized_cvr = min(cvr / 0.10, 1.0)  # Normalize to 10% max CVR
        
        # Weighted efficiency score
        efficiency = (normalized_ctr * 0.3) + (normalized_cpc * 0.4) + (normalized_cvr * 0.3)
        
        return round(efficiency, 2)
    
    def simulate_campaign_batch(self, ads: List[Dict], duration_days: int = 7) -> List[Dict]:
        """Simulate performance for a batch of ads over time"""
        simulated_results = []
        
        for ad in ads:
            # Simulate daily performance
            daily_performances = []
            for day in range(duration_days):
                daily_performance = self.simulate_ad_performance(ad)
                daily_performance['day'] = day + 1
                daily_performances.append(daily_performance)
            
            # Aggregate to campaign level
            total_clicks = sum(p['clicks'] for p in daily_performances)
            total_revenue = sum(p['total_revenue'] for p in daily_performances)
            total_cost = sum(p['total_cost'] for p in daily_performances)
            total_conversions = sum(p['conversions'] for p in daily_performances)
            
            campaign_summary = {
                'ad_id': ad.get('ad_id', ''),
                'product': ad.get('product', ''),
                'keyword': ad.get('keyword', ''),
                'duration_days': duration_days,
                'total_clicks': total_clicks,
                'total_revenue': round(total_revenue, 2),
                'total_cost': round(total_cost, 2),
                'total_conversions': total_conversions,
                'avg_ctr': round(sum(p['ctr'] for p in daily_performances) / len(daily_performances), 4),
                'avg_cpc': round(sum(p['cpc'] for p in daily_performances) / len(daily_performances), 2),
                'avg_cvr': round(sum(p['cvr'] for p in daily_performances) / len(daily_performances), 4),
                'total_profit': round(total_revenue - total_cost, 2),
                'roi': round((total_revenue / total_cost) if total_cost > 0 else 0, 2),
                'daily_performances': daily_performances
            }
            
            simulated_results.append(campaign_summary)
        
        return simulated_results
    
    def get_market_insights(self) -> Dict:
        """Get market insights from simulation data"""
        if self.ad_history is None:
            return {"error": "No data loaded"}
        
        # Analyze market trends
        avg_cpc = self.ad_history['cpc'].mean()
        avg_ctr = self.ad_history['ctr'].mean()
        avg_cvr = self.ad_history['cvr'].mean()
        
        # Competition analysis
        high_competition = self.ad_history[self.ad_history['cpc'] > avg_cpc * 1.2]
        low_competition = self.ad_history[self.ad_history['cpc'] < avg_cpc * 0.8]
        
        return {
            'market_avg_cpc': round(avg_cpc, 2),
            'market_avg_ctr': round(avg_ctr, 4),
            'market_avg_cvr': round(avg_cvr, 4),
            'high_competition_keywords': len(high_competition),
            'low_competition_keywords': len(low_competition),
            'competition_ratio': round(len(high_competition) / len(self.ad_history) * 100, 1),
            'market_volatility': round(self.ad_history['cpc'].std() / avg_cpc * 100, 1)
        }
