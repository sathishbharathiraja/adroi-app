import os
import google.generativeai as genai
from typing import Dict, Optional, List
from dotenv import load_dotenv
import json
import re
from datetime import datetime

load_dotenv()

class AdGenerationEngine:
    def __init__(self):
        api_key = os.getenv('GEMINI_API_KEY')
        if api_key and api_key != 'your_gemini_api_key_here':
            genai.configure(api_key=api_key)
            try:
                self.model = genai.GenerativeModel('gemini-1.5-flash')
                self.advanced_model = genai.GenerativeModel('gemini-1.5-pro')
                self.configured = True
                print("✅ Gemini AI models configured successfully")
            except Exception as e:
                self.model = None
                self.advanced_model = None
                self.configured = False
                print(f"❌ AI model configuration failed: {e}")
        else:
            self.model = None
            self.advanced_model = None
            self.configured = False
            print("⚠️ GEMINI_API_KEY not configured - using demo mode")
    
    def generate_ad_copy(self, parameters: Dict, profit_score: float) -> Optional[Dict]:
        """
        Generate ad copy only if profit score > 0.7
        Uses Gemini 1.5 Flash with stream=False
        Enhanced with multiple ad variations and A/B testing support
        """
        if profit_score <= 0.7:
            return {
                "generated": False,
                "reason": f"Profit score {profit_score} is below threshold (0.7)",
                "recommendation": "Optimize budget or targeting for better ROI",
                "suggestions": self._generate_optimization_suggestions(parameters, profit_score)
            }
        
        if not self.configured:
            return self._generate_demo_ad(parameters, profit_score)
        
        try:
            # Generate multiple ad variations
            ad_variations = self._generate_ad_variations(parameters)
            
            # Select best performing variation
            best_ad = self._select_best_ad_variation(ad_variations, parameters)
            
            # Generate performance predictions
            performance_predictions = self._predict_ad_performance(best_ad, parameters)
            
            return {
                "generated": True,
                "profit_score": profit_score,
                "ad_copy": best_ad,
                "variations": ad_variations[:2],  # Top 2 variations
                "performance_predictions": performance_predictions,
                "requires_approval": True,  # Human-in-the-loop
                "ai_confidence": min(0.95, profit_score + 0.1),
                "generated_at": datetime.now().isoformat()
            }
        except Exception as e:
            return {
                "generated": False,
                "reason": f"AI generation error: {str(e)}",
                "recommendation": "Check API configuration and try again",
                "fallback_used": True
            }
    
    def _generate_ad_variations(self, parameters: Dict) -> List[Dict]:
        """Generate multiple ad variations for A/B testing"""
        base_prompt = f"""Create 3 different high-converting ad copy variations for:
Product: {parameters.get('product', 'Product')}
Target Audience: {parameters.get('audience', 'General')}
Budget: ${parameters.get('budget', 1000)}
Keywords: {parameters.get('keywords', 'business, growth')}

For each variation, provide:
- Headline (max 30 chars)
- Description (max 90 chars)  
- Call-to-action (max 20 chars)
- Variation focus (e.g., urgency, value, social proof)

Format as JSON array:
[
  {{
    "headline": "...",
    "description": "...",
    "call_to_action": "...",
    "focus": "urgency/value/social_proof"
  }}
]"""

        try:
            response = self.model.generate_content(base_prompt, stream=False)
            variations = self._parse_json_response(response.text)
            return variations if variations else self._get_fallback_variations()
        except Exception as e:
            print(f"Variation generation error: {e}")
            return self._get_fallback_variations()
    
    def _select_best_ad_variation(self, variations: List[Dict], parameters: Dict) -> Dict:
        """Select the best performing ad variation based on parameters"""
        if not variations:
            return self._get_default_ad_copy()
        
        # Score each variation based on budget and audience
        best_score = 0
        best_variation = variations[0]
        
        for variation in variations:
            score = 0
            focus = variation.get('focus', '').lower()
            
            # Scoring logic based on business goals
            if parameters.get('budget', 0) > 5000 and 'value' in focus:
                score += 3
            elif parameters.get('budget', 0) <= 2000 and 'urgency' in focus:
                score += 3
            elif 'social proof' in focus:
                score += 2
            
            # Length optimization
            if len(variation.get('headline', '')) <= 25:
                score += 1
            if len(variation.get('description', '')) <= 80:
                score += 1
            
            if score > best_score:
                best_score = score
                best_variation = variation
        
        return best_variation
    
    def _predict_ad_performance(self, ad_copy: Dict, parameters: Dict) -> Dict:
        """Predict performance metrics for the generated ad"""
        budget = parameters.get('budget', 1000)
        estimated_clicks = parameters.get('estimated_clicks', 300)
        
        # AI-powered performance predictions
        prompt = f"""Analyze this ad copy and predict performance:
Headline: {ad_copy.get('headline', '')}
Description: {ad_copy.get('description', '')}
CTA: {ad_copy.get('call_to_action', '')}
Budget: ${budget}
Target clicks: {estimated_clicks}

Provide predictions (0-1 scale):
- Click-through rate
- Conversion rate  
- Engagement score
- Quality score

Return as JSON: {{"ctr": 0.0, "conversion_rate": 0.0, "engagement": 0.0, "quality_score": 0.0}}"""

        try:
            response = self.advanced_model.generate_content(prompt, stream=False)
            predictions = self._parse_json_response(response.text)
            return predictions if predictions else self._get_default_predictions()
        except:
            return self._get_default_predictions()
    
    def _parse_json_response(self, response_text: str) -> Optional[Dict]:
        """Parse JSON response from AI model"""
        try:
            # Extract JSON from response
            json_match = re.search(r'\{.*\}|\[.*\]', response_text, re.DOTALL)
            if json_match:
                return json.loads(json_match.group())
        except Exception as e:
            print(f"JSON parsing error: {e}")
        return None
    
    def _generate_optimization_suggestions(self, parameters: Dict, profit_score: float) -> List[str]:
        """Generate optimization suggestions when profit score is low"""
        suggestions = []
        
        budget = parameters.get('budget', 0)
        clicks = parameters.get('estimated_clicks', 0)
        
        if profit_score < 0.5:
            suggestions.append("Consider increasing budget for better reach")
            suggestions.append("Refine target audience for better conversion")
        elif profit_score < 0.7:
            suggestions.append("Optimize keywords for better relevance")
            suggestions.append("Test different ad formats")
        
        if budget / clicks > 5:  # High CPC
            suggestions.append("Reduce cost per click through better targeting")
        
        return suggestions
    
    def _generate_demo_ad(self, parameters: Dict, profit_score: float) -> Dict:
        """Generate demo ad when API is not configured"""
        demo_ad = {
            "headline": f"Transform {parameters.get('product', 'Business')}",
            "description": f"Maximize ROI with AI-powered {parameters.get('product', 'solutions')} for {parameters.get('audience', 'professionals')}",
            "call_to_action": "Start Free Trial"
        }
        
        return {
            "generated": True,
            "profit_score": profit_score,
            "ad_copy": demo_ad,
            "demo_mode": True,
            "performance_predictions": {
                "ctr": 0.03,
                "conversion_rate": 0.12,
                "engagement": 0.75,
                "quality_score": 0.85
            },
            "requires_approval": True,
            "ai_confidence": 0.8,
            "generated_at": datetime.now().isoformat()
        }
    
    def _get_fallback_variations(self) -> List[Dict]:
        """Fallback ad variations"""
        return [
            {
                "headline": "Boost Your Business Today",
                "description": "AI-powered solutions for maximum ROI and growth",
                "call_to_action": "Get Started Now",
                "focus": "urgency"
            },
            {
                "headline": "Smart Business Solutions",
                "description": "Transform your operations with intelligent automation",
                "call_to_action": "Learn More",
                "focus": "value"
            },
            {
                "headline": "Trusted by 10,000+ Brands",
                "description": "Join successful businesses using our AI platform",
                "call_to_action": "Join Now",
                "focus": "social_proof"
            }
        ]
    
    def _get_default_ad_copy(self) -> Dict:
        """Default ad copy"""
        return {
            "headline": "Transform Your Business",
            "description": "Maximize ROI with our AI-powered solution",
            "call_to_action": "Start Free Trial"
        }
    
    def _get_default_predictions(self) -> Dict:
        """Default performance predictions"""
        return {
            "ctr": 0.025,
            "conversion_rate": 0.1,
            "engagement": 0.7,
            "quality_score": 0.8
        }
    
    def get_ai_status(self) -> Dict:
        """Get AI configuration status"""
        return {
            "configured": self.configured,
            "model": "gemini-1.5-flash" if self.configured else "demo",
            "advanced_model": "gemini-1.5-pro" if self.advanced_model else "demo",
            "api_key_set": bool(os.getenv('GEMINI_API_KEY') and os.getenv('GEMINI_API_KEY') != 'your_gemini_api_key_here')
        }
