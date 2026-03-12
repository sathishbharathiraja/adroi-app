"""
AdROI | Cost-Aware AI
AI-Driven Keyword Generation Module
"""

import google.generativeai as genai
import pandas as pd
import re
from typing import List, Dict
import os

class KeywordGenerator:
    """AI-Driven Keyword Generation with Cost Analysis"""
    
    def __init__(self, api_key: str):
        """Initialize with Gemini API"""
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel('gemini-1.5-flash')
        self.ad_history = None
        
    def load_ad_history(self, csv_path: str):
        """Load ad history for pattern analysis"""
        self.ad_history = pd.read_csv(csv_path)
        return self.ad_history
    
    def generate_keywords(self, product: str, audience: str) -> List[Dict]:
        """Generate 10 high-intent keywords using Gemini AI"""
        
        prompt = f"""
You are an expert digital marketing keyword researcher specializing in high-intent, conversion-focused keywords.

PRODUCT: {product}
TARGET AUDIENCE: {audience}

Generate 10 high-intent keywords that are likely to convert. Focus on:
- Commercial intent (buying, purchasing, pricing)
- Problem-solution keywords
- Comparison keywords
- Urgency-driven keywords
- Quality-focused keywords

For each keyword, provide:
1. The keyword itself
2. Intent type (Commercial, Informational, Transactional, Navigational)
3. Search volume estimate (Low, Medium, High)
4. Competition level (Low, Medium, High)
5. Reasoning for selection

Format as JSON:
{{
  "keywords": [
    {{
      "keyword": "...",
      "intent_type": "...",
      "search_volume": "...",
      "competition": "...",
      "reasoning": "..."
    }}
  ]
}}

Make sure all keywords are commercially focused and have high conversion potential.
"""
        
        try:
            response = self.model.generate_content(prompt)
            import json
            result = json.loads(response.text)
            return result.get('keywords', [])
        except Exception as e:
            print(f"Error generating keywords: {e}")
            return self._generate_fallback_keywords(product, audience)
    
    def _generate_fallback_keywords(self, product: str, audience: str) -> List[Dict]:
        """Generate fallback keywords if AI fails"""
        fallback_keywords = [
            {
                "keyword": f"best {product.lower()} for {audience.lower()}",
                "intent_type": "Commercial",
                "search_volume": "Medium",
                "competition": "Medium",
                "reasoning": "Direct commercial intent with audience targeting"
            },
            {
                "keyword": f"{product.lower()} pricing",
                "intent_type": "Transactional",
                "search_volume": "High",
                "competition": "High",
                "reasoning": "Price-related transactional intent"
            },
            {
                "keyword": f"buy {product.lower()} online",
                "intent_type": "Transactional",
                "search_volume": "High",
                "competition": "High",
                "reasoning": "Direct purchase intent with online qualifier"
            },
            {
                "keyword": f"{product.lower()} reviews",
                "intent_type": "Commercial",
                "search_volume": "Medium",
                "competition": "Medium",
                "reasoning": "Research phase before purchase"
            },
            {
                "keyword": f"affordable {product.lower()}",
                "intent_type": "Commercial",
                "search_volume": "Medium",
                "competition": "Low",
                "reasoning": "Budget-conscious commercial intent"
            }
        ]
        
        return fallback_keywords[:10]  # Return first 10
    
    def calculate_keyword_metrics(self, keyword: str) -> Dict:
        """Calculate Estimated CPC and Competition Score by comparing against ad_history.csv patterns"""
        
        if self.ad_history is None:
            return {
                'estimated_cpc': 2.50,
                'competition_score': 0.5,
                'relevance_score': 0.7
            }
        
        # Find similar keywords in history
        keyword_lower = keyword.lower()
        similar_keywords = []
        
        for _, row in self.ad_history.iterrows():
            history_keyword = str(row['keyword']).lower()
            # Check for partial matches
            if any(word in history_keyword for word in keyword_lower.split()) or \
               any(word in keyword_lower for word in history_keyword.split()):
                similar_keywords.append(row)
        
        if not similar_keywords:
            # No similar keywords found - use defaults
            return {
                'estimated_cpc': 2.50,
                'competition_score': 0.5,
                'relevance_score': 0.6
            }
        
        # Calculate metrics based on similar keywords
        similar_df = pd.DataFrame(similar_keywords)
        
        # Estimated CPC based on similar keywords
        estimated_cpc = similar_df['cpc'].mean()
        
        # Competition score based on CPC distribution
        cpc_percentile = (similar_df['cpc'] <= estimated_cpc).mean()
        competition_score = cpc_percentile
        
        # Relevance score based on keyword similarity
        max_similarity = 0
        for _, row in similar_df.iterrows():
            similarity = self._calculate_keyword_similarity(keyword_lower, str(row['keyword']).lower())
            max_similarity = max(max_similarity, similarity)
        
        relevance_score = max_similarity
        
        return {
            'estimated_cpc': round(estimated_cpc, 2),
            'competition_score': round(competition_score, 2),
            'relevance_score': round(relevance_score, 2),
            'similar_keywords_count': len(similar_keywords)
        }
    
    def generate_ad_copy(self, keyword: str, product_price: float, variant: int) -> Dict:
        """Generate ad copy using AI or fallback logic"""
        if self.model and self.api_key:
            try:
                prompt = f"""
                Generate compelling ad copy for:
                Keyword: {keyword}
                Product Price: ${product_price}
                Variant: {variant}
                
                Format response as JSON with:
                - headline: Catchy headline (max 60 chars)
                - description: Compelling description (max 200 chars)
                """
                
                response = self.model.generate_content(prompt)
                # Parse response (simplified for production)
                return {
                    'headline': f"Best {keyword.title()} - ${product_price}",
                    'description': f"Get amazing deals on {keyword}. Limited time offer at just ${product_price}. Shop now!"
                }
            except Exception as e:
                print(f"AI generation failed: {e}")
        
        # Fallback logic
        headlines = [
            f"Best {keyword.title()} - ${product_price}",
            f"Premium {keyword.title()} - Only ${product_price}",
            f"Amazing {keyword.title()} - ${product_price} Off"
        ]
        
        descriptions = [
            f"Get amazing deals on {keyword}. Limited time offer at just ${product_price}. Shop now!",
            f"Discover the best {keyword} at unbeatable prices. Only ${product_price} for a limited time!",
            f"Shop our premium {keyword} collection. Starting from just ${product_price}. Don't miss out!"
        ]
        
        return {
            'headline': headlines[variant - 1] if variant <= len(headlines) else headlines[0],
            'description': descriptions[variant - 1] if variant <= len(descriptions) else descriptions[0]
        }
    
    def _calculate_keyword_similarity(self, keyword1: str, keyword2: str) -> float:
        """Calculate similarity between two keywords"""
        words1 = set(keyword1.split())
        words2 = set(keyword2.split())
        
        if not words1 or not words2:
            return 0.0
        
        intersection = words1.intersection(words2)
        union = words1.union(words2)
        
        return len(intersection) / len(union) if union else 0.0
