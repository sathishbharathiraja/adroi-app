"""
AdROI | Cost-Aware AI
Module 2: Cost-Aware Generation Layer
SEA Prompt Engineering with Cost-Aware Filter
"""

import os
import google.generativeai as genai
from typing import Dict, List, Optional
import json
import re
from datetime import datetime

class CostAwareAdGenerator:
    """Cost-Aware Ad Generation with SEA Prompt Engineering"""
    
    def __init__(self, api_key: str):
        """Initialize with Gemini API key"""
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel('gemini-1.5-flash')
        self.cost_analytics = None
        
    def set_cost_analytics(self, cost_analytics):
        """Set cost analytics instance for predictions"""
        self.cost_analytics = cost_analytics
        
    def generate_sea_prompts(self, product: str, audience: str, keywords: List[str], 
                           budget: float) -> List[str]:
        """Generate Search Engine Advertising (SEA) prompts"""
        
        base_prompt = f"""
You are an expert Search Engine Advertising copywriter specializing in cost-aware ad generation.

PRODUCT: {product}
TARGET AUDIENCE: {audience}
KEYWORDS: {', '.join(keywords)}
BUDGET: ${budget}

Generate 3 different ad copy variations following these SEA best practices:

1. Headline: 30 characters max, include primary keyword
2. Description: 90 characters max, highlight unique value proposition
3. Call-to-Action: Clear, action-oriented
4. Focus on cost-effectiveness and ROI

Format as JSON:
{{
  "variations": [
    {{
      "headline": "...",
      "description": "...",
      "call_to_action": "...",
      "focus": "value/urgency/trust"
    }}
  ]
}}

Make each variation target different psychological triggers:
- Variation 1: Value-focused (ROI, savings, efficiency)
- Variation 2: Urgency-focused (limited time, scarcity)
- Variation 3: Trust-focused (quality, guarantee, expertise)
"""
        
        return [base_prompt]
    
    def generate_ads_with_cost_filter(self, product: str, audience: str, 
                                   keywords: List[str], budget: float,
                                   estimated_clicks: int) -> Dict:
        """Generate ads with cost-aware filtering"""
        
        try:
            # Generate SEA prompts
            prompts = self.generate_sea_prompts(product, audience, keywords, budget)
            
            # Generate ad copy using Gemini
            response = self.model.generate_content(prompts[0])
            
            # Parse response
            try:
                ad_data = json.loads(response.text)
                variations = ad_data.get('variations', [])
            except json.JSONDecodeError:
                # Fallback if JSON parsing fails
                variations = self._generate_fallback_ads(product, audience, keywords)
            
            # Apply cost-aware filter
            filtered_ads = []
            
            for variation in variations:
                # Predict metrics
                if self.cost_analytics:
                    # Use primary keyword for prediction
                    primary_keyword = keywords[0] if keywords else "advertising"
                    predictions = self.cost_analytics.predict_metrics(
                        primary_keyword, product, audience
                    )
                    
                    # Calculate financial impact
                    profit_metrics = self.cost_analytics.calculate_profit(
                        predictions['predicted_cpc'],
                        predictions['predicted_cvr'],
                        100.0,  # Estimated revenue per conversion
                        estimated_clicks
                    )
                    
                    # Cost-aware filter: Only allow ads with positive profit
                    if profit_metrics['profit'] > 0:
                        variation.update(predictions)
                        variation.update(profit_metrics)
                        variation['cost_filter_passed'] = True
                        filtered_ads.append(variation)
                    else:
                        variation.update(predictions)
                        variation.update(profit_metrics)
                        variation['cost_filter_passed'] = False
                        variation['rejection_reason'] = 'Negative projected profit'
                else:
                    # Fallback without cost analytics
                    variation['cost_filter_passed'] = True
                    variation['predicted_cpc'] = 2.5
                    variation['predicted_cvr'] = 0.05
                    variation['profit'] = 50.0
                    filtered_ads.append(variation)
            
            # Apply Pareto-optimal selection
            if self.cost_analytics:
                pareto_optimal = self.cost_analytics.pareto_optimal_selection(filtered_ads)
            else:
                pareto_optimal = filtered_ads
            
            return {
                'success': True,
                'product': product,
                'audience': audience,
                'keywords': keywords,
                'budget': budget,
                'estimated_clicks': estimated_clicks,
                'generated_variations': len(variations),
                'cost_filtered_variations': len(filtered_ads),
                'pareto_optimal_variations': len(pareto_optimal),
                'ads': pareto_optimal[:3],  # Return top 3
                'generation_timestamp': datetime.now().isoformat(),
                'cost_aware_filter_active': self.cost_analytics is not None
            }
            
        except Exception as e:
            return {
                'success': False,
                'error': str(e),
                'fallback_used': True,
                'ads': self._generate_fallback_ads(product, audience, keywords)
            }
    
    def _generate_fallback_ads(self, product: str, audience: str, keywords: List[str]) -> List[Dict]:
        """Generate fallback ads when AI generation fails"""
        
        fallback_ads = [
            {
                'headline': f"Transform {product} Today",
                'description': f"Professional {product.lower()} solutions for {audience}",
                'call_to_action': "Get Started Now",
                'focus': "value",
                'predicted_cpc': 3.5,
                'predicted_cvr': 0.08,
                'profit': 75.0,
                'cost_filter_passed': True
            },
            {
                'headline': f"Premium {product} Solutions",
                'description': f"Expert {product.lower()} services tailored for {audience}",
                'call_to_action': "Learn More",
                'focus': "trust",
                'predicted_cpc': 4.2,
                'predicted_cvr': 0.06,
                'profit': 60.0,
                'cost_filter_passed': True
            },
            {
                'headline': f"Limited Time {product} Offer",
                'description': f"Special {product.lower()} pricing for {audience} - Act fast",
                'call_to_action': "Claim Your Spot",
                'focus': "urgency",
                'predicted_cpc': 2.8,
                'predicted_cvr': 0.10,
                'profit': 85.0,
                'cost_filter_passed': True
            }
        ]
        
        return fallback_ads
    
    def optimize_ad_for_cost(self, ad_copy: Dict, target_cpc: float, target_cvr: float) -> Dict:
        """Optimize ad copy for target CPC and CVR"""
        
        optimization_prompt = f"""
Optimize this ad copy for cost-effectiveness:

Current Ad:
Headline: {ad_copy.get('headline', '')}
Description: {ad_copy.get('description', '')}
CTA: {ad_copy.get('call_to_action', '')}

Target Metrics:
- Target CPC: ${target_cpc}
- Target CVR: {target_cvr * 100:.1f}%

Optimize the copy to:
1. Attract high-intent clicks (lower CPC)
2. Improve conversion likelihood (higher CVR)
3. Maintain brand voice and clarity

Return optimized JSON:
{{
  "optimized_headline": "...",
  "optimized_description": "...",
  "optimized_cta": "...",
  "optimization_notes": "..."
}}
"""
        
        try:
            response = self.model.generate_content(optimization_prompt)
            optimized = json.loads(response.text)
            
            return {
                'original': ad_copy,
                'optimized': {
                    'headline': optimized.get('optimized_headline', ad_copy.get('headline', '')),
                    'description': optimized.get('optimized_description', ad_copy.get('description', '')),
                    'call_to_action': optimized.get('optimized_cta', ad_copy.get('call_to_action', '')),
                    'optimization_notes': optimized.get('optimization_notes', '')
                }
            }
        except Exception as e:
            return {
                'original': ad_copy,
                'optimized': ad_copy,
                'error': str(e)
            }
    
    def analyze_cost_effectiveness(self, ads: List[Dict]) -> Dict:
        """Analyze cost-effectiveness of generated ads"""
        
        if not ads:
            return {'error': 'No ads to analyze'}
        
        total_profit = sum(ad.get('profit', 0) for ad in ads)
        avg_cpc = sum(ad.get('predicted_cpc', 0) for ad in ads) / len(ads)
        avg_cvr = sum(ad.get('predicted_cvr', 0) for ad in ads) / len(ads)
        
        # Sort by profit
        ads_by_profit = sorted(ads, key=lambda x: x.get('profit', 0), reverse=True)
        
        return {
            'total_ads': len(ads),
            'total_projected_profit': round(total_profit, 2),
            'average_cpc': round(avg_cpc, 2),
            'average_cvr': round(avg_cvr, 4),
            'best_performing_ad': ads_by_profit[0] if ads_by_profit else None,
            'worst_performing_ad': ads_by_profit[-1] if ads_by_profit else None,
            'profit_distribution': {
                'high_profit': len([ad for ad in ads if ad.get('profit', 0) > 50]),
                'medium_profit': len([ad for ad in ads if 10 <= ad.get('profit', 0) <= 50]),
                'low_profit': len([ad for ad in ads if ad.get('profit', 0) < 10])
            }
        }
