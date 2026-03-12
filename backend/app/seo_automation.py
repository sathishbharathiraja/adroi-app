"""
AdROI SEO Automation System
Automated Search Engine Optimization for Website Performance
"""

import pandas as pd
import numpy as np
import requests
import json
import re
from typing import List, Dict, Tuple, Optional
from datetime import datetime, timedelta
from urllib.parse import urlparse, urljoin
import sqlite3
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class SEOAutomation:
    """Automated SEO Analysis and Optimization System"""
    
    def __init__(self, website_url: str):
        self.website_url = website_url
        self.base_domain = urlparse(website_url).netloc
        self.ad_history_data = self.load_ad_history()
        
    def load_ad_history(self) -> pd.DataFrame:
        """Load existing ad performance data for SEO insights"""
        try:
            # Try multiple possible paths for the CSV file
            csv_paths = [
                'data/ad_history.csv',
                '../data/ad_history.csv',
                'c:/Users/SATHISH/adroi-app/backend/data/ad_history.csv',
                './ad_history.csv'
            ]
            
            for path in csv_paths:
                try:
                    df = pd.read_csv(path)
                    logger.info(f"✅ Loaded {len(df)} ad performance records from {path}")
                    return df
                except FileNotFoundError:
                    continue
            
            # If no CSV found, create sample data
            logger.warning("⚠️ No ad history CSV found, creating sample data")
            return self.create_sample_data()
            
        except Exception as e:
            logger.error(f"❌ Failed to load ad history: {e}")
            return self.create_sample_data()
    
    def create_sample_data(self) -> pd.DataFrame:
        """Create sample ad history data for testing"""
        sample_data = [
            {
                'keyword': 'running shoes',
                'revenue': 1000,
                'spend': 200,
                'roi': 400,
                'cvr': 0.04,
                'intent_category': 'commercial'
            },
            {
                'keyword': 'best running shoes',
                'revenue': 800,
                'spend': 150,
                'roi': 433,
                'cvr': 0.05,
                'intent_category': 'commercial'
            }
        ]
        return pd.DataFrame(sample_data)
    
    def generate_seo_keywords(self, product_category: str, target_audience: str) -> List[Dict]:
        """Generate SEO-optimized keywords based on ad performance data"""
        
        # Extract high-performing keywords from ad history
        high_performing_keywords = self.get_high_performing_keywords()
        
        # Generate SEO keyword variations
        seo_keywords = []
        
        # Base keyword patterns for SEO
        seo_patterns = [
            # Long-tail informational keywords
            f"how to {product_category.lower()} for {target_audience.lower()}",
            f"best {product_category.lower()} {target_audience.lower()}",
            f"{product_category.lower()} guide for {target_audience.lower()}",
            f"{target_audience.lower()} {product_category.lower()} tips",
            f"{product_category.lower()} vs alternatives for {target_audience.lower()}",
            
            # Commercial investigation keywords
            f"best {product_category.lower()} reviews",
            f"{product_category.lower()} comparison {target_audience.lower()}",
            f"top {product_category.lower()} for {target_audience.lower()}",
            f"{product_category.lower()} pricing {target_audience.lower()}",
            f"{product_category.lower()} features {target_audience.lower()}",
            
            # Local SEO variations
            f"{product_category.lower()} near me",
            f"local {product_category.lower()} {target_audience.lower()}",
            f"{product_category.lower()} services in [city]",
            
            # Question-based keywords
            f"what is the best {product_category.lower()}",
            f"how to choose {product_category.lower()}",
            f"why use {product_category.lower()}",
            f"{product_category.lower()} benefits",
            f"{product_category.lower()} problems solutions",
            
            # Brand-aware keywords
            f"[brand] {product_category.lower()}",
            f"[brand] vs competitors {product_category.lower()}",
            f"[brand] {product_category.lower()} review",
            
            # Action-oriented keywords
            f"get {product_category.lower()}",
            f"try {product_category.lower()}",
            f"{product_category.lower()} demo",
            f"{product_category.lower()} trial",
            f"{product_category.lower()} consultation"
        ]
        
        for keyword in seo_patterns:
            # Calculate SEO metrics based on ad performance data
            seo_score = self.calculate_seo_score(keyword, high_performing_keywords)
            
            seo_keywords.append({
                'keyword': keyword,
                'seo_score': seo_score['score'],
                'search_volume': seo_score['estimated_volume'],
                'difficulty': seo_score['difficulty'],
                'intent': seo_score['intent'],
                'recommendation': seo_score['recommendation'],
                'content_type': seo_score['content_type'],
                'priority': seo_score['priority']
            })
        
        # Sort by SEO score
        seo_keywords.sort(key=lambda x: x['seo_score'], reverse=True)
        return seo_keywords[:50]  # Return top 50 keywords
    
    def get_high_performing_keywords(self) -> Dict:
        """Extract high-performing keywords from ad history"""
        if self.ad_history_data.empty:
            return {}
        
        # Filter high-performing campaigns
        high_performers = self.ad_history_data[
            (self.ad_history_data['roi'] > 100) & 
            (self.ad_history_data['cvr'] > 0.05)
        ]
        
        # Extract keyword insights
        keyword_insights = {}
        for _, row in high_performers.iterrows():
            keyword = row['keyword']
            keyword_insights[keyword] = {
                'avg_roi': row['roi'],
                'avg_cvr': row['cvr'],
                'avg_cpc': row['cpc'],
                'intent': row['intent_category'],
                'performance': 'high'
            }
        
        return keyword_insights
    
    def calculate_seo_score(self, keyword: str, high_performers: Dict) -> Dict:
        """Calculate SEO score for a keyword"""
        
        # Base score calculation
        base_score = 50
        
        # Check if similar keywords perform well in ads
        keyword_lower = keyword.lower()
        performance_boost = 0
        
        for perf_keyword, metrics in high_performers.items():
            if perf_keyword.lower() in keyword_lower or keyword_lower in perf_keyword.lower():
                performance_boost += metrics['avg_roi'] / 10
                performance_boost += metrics['avg_cvr'] * 100
                break
        
        # Keyword characteristics
        word_count = len(keyword.split())
        if word_count >= 4:  # Long-tail keywords
            base_score += 15
        elif word_count >= 3:
            base_score += 10
        
        # Intent classification
        intent = self.classify_seo_intent(keyword)
        if intent == 'commercial':
            base_score += 20
        elif intent == 'informational':
            base_score += 10
        elif intent == 'transactional':
            base_score += 25
        
        # Search volume estimation (mock data)
        estimated_volume = np.random.randint(100, 50000) if performance_boost > 0 else np.random.randint(50, 10000)
        
        # Difficulty estimation
        difficulty = self.estimate_difficulty(keyword, estimated_volume)
        
        # Content type recommendation
        content_type = self.recommend_content_type(intent, word_count)
        
        # Priority level
        priority = 'high' if (base_score + performance_boost) > 80 else 'medium' if (base_score + performance_boost) > 60 else 'low'
        
        # Final score
        final_score = min(100, base_score + performance_boost)
        
        return {
            'score': round(final_score, 1),
            'estimated_volume': estimated_volume,
            'difficulty': difficulty,
            'intent': intent,
            'content_type': content_type,
            'priority': priority,
            'recommendation': self.generate_recommendation(keyword, intent, difficulty, final_score)
        }
    
    def classify_seo_intent(self, keyword: str) -> str:
        """Classify search intent for SEO"""
        keyword_lower = keyword.lower()
        
        transactional_words = ['buy', 'purchase', 'order', 'get', 'try', 'demo', 'trial', 'price', 'cost']
        commercial_words = ['best', 'review', 'comparison', 'vs', 'top', 'ratings', 'pricing', 'features']
        informational_words = ['how to', 'what is', 'guide', 'tutorial', 'tips', 'learn', 'why', 'when']
        navigational_words = ['official', 'login', 'support', 'contact', 'near me', 'location']
        
        if any(word in keyword_lower for word in transactional_words):
            return 'transactional'
        elif any(word in keyword_lower for word in commercial_words):
            return 'commercial'
        elif any(word in keyword_lower for word in informational_words):
            return 'informational'
        elif any(word in keyword_lower for word in navigational_words):
            return 'navigational'
        else:
            return 'mixed'
    
    def estimate_difficulty(self, keyword: str, search_volume: int) -> str:
        """Estimate keyword difficulty"""
        if search_volume > 20000:
            return 'high'
        elif search_volume > 5000:
            return 'medium'
        else:
            return 'low'
    
    def recommend_content_type(self, intent: str, word_count: int) -> str:
        """Recommend content type based on intent"""
        content_map = {
            'transactional': 'landing_page',
            'commercial': 'comparison_review',
            'informational': 'blog_post',
            'navigational': 'homepage',
            'mixed': 'pillar_page'
        }
        return content_map.get(intent, 'blog_post')
    
    def generate_recommendation(self, keyword: str, intent: str, difficulty: str, score: float) -> str:
        """Generate SEO recommendation"""
        if score > 80:
            return f"Excellent keyword! Target for {intent} content. Priority: High"
        elif score > 60:
            return f"Good keyword opportunity. Consider for {difficulty} difficulty targeting"
        else:
            return f"Lower priority. Focus on higher-scoring keywords first"
    
    def analyze_content_gaps(self, existing_content: List[str]) -> List[Dict]:
        """Analyze content gaps based on keyword opportunities"""
        
        # Generate target keywords
        all_keywords = self.generate_seo_keywords("Software", "Business")
        
        # Identify content gaps
        gaps = []
        for keyword_data in all_keywords:
            keyword = keyword_data['keyword']
            
            # Check if content exists for this keyword
            content_exists = any(keyword.lower() in content.lower() for content in existing_content)
            
            if not content_exists and keyword_data['priority'] in ['high', 'medium']:
                gaps.append({
                    'keyword': keyword,
                    'seo_score': keyword_data['seo_score'],
                    'content_type': keyword_data['content_type'],
                    'intent': keyword_data['intent'],
                    'estimated_traffic': keyword_data['estimated_volume'],
                    'gap_reason': 'No existing content targets this keyword',
                    'recommendation': f"Create {keyword_data['content_type']} targeting '{keyword}'"
                })
        
        # Sort by SEO score
        gaps.sort(key=lambda x: x['seo_score'], reverse=True)
        return gaps[:20]  # Return top 20 gaps
    
    def generate_content_brief(self, keyword: str, content_type: str) -> Dict:
        """Generate detailed content brief for SEO"""
        
        intent = self.classify_seo_intent(keyword)
        
        brief = {
            'keyword': keyword,
            'content_type': content_type,
            'target_intent': intent,
            'word_count_target': self.get_word_count_target(content_type),
            'outline': self.generate_outline(keyword, intent, content_type),
            'seo_elements': self.generate_seo_elements(keyword),
            'internal_links': self.suggest_internal_links(keyword),
            'external_sources': self.suggest_external_sources(keyword, intent),
            'content_goals': self.define_content_goals(intent),
            'success_metrics': self.define_success_metrics(intent)
        }
        
        return brief
    
    def get_word_count_target(self, content_type: str) -> int:
        """Get target word count for content type"""
        word_counts = {
            'landing_page': 500,
            'blog_post': 1500,
            'comparison_review': 2000,
            'pillar_page': 3000,
            'homepage': 800
        }
        return word_counts.get(content_type, 1000)
    
    def generate_outline(self, keyword: str, intent: str, content_type: str) -> List[str]:
        """Generate content outline"""
        
        if content_type == 'blog_post':
            return [
                f"Introduction: Understanding {keyword}",
                f"Why {keyword} Matters for Your Business",
                f"Key Benefits of {keyword}",
                f"How to Implement {keyword} Successfully",
                f"Common Mistakes to Avoid",
                f"Best Practices and Tips",
                f"Tools and Resources for {keyword}",
                f"Conclusion: Next Steps"
            ]
        elif content_type == 'comparison_review':
            return [
                f"Introduction: {keyword} Overview",
                f"Top Solutions Comparison",
                f"Feature-by-Feature Analysis",
                f"Pricing Comparison",
                f"Pros and Cons",
                f"User Reviews and Testimonials",
                f"Recommendation and Final Verdict"
            ]
        else:
            return [
                f"Headline: Optimized for {keyword}",
                f"Key Benefits Section",
                f"Features and Solutions",
                f"Call-to-Action",
                f"Social Proof"
            ]
    
    def generate_seo_elements(self, keyword: str) -> Dict:
        """Generate SEO elements for content"""
        
        return {
            'title_tag': f"Best {keyword.title()} | Complete Guide 2024",
            'meta_description': f"Discover everything about {keyword}. Expert insights, tips, and comprehensive guide to help you succeed.",
            'h1_tag': f"Complete Guide to {keyword.title()}",
            'h2_tags': [
                f"What is {keyword}?",
                f"Benefits of {keyword}",
                f"How to Get Started with {keyword}",
                f"Common {keyword} Questions"
            ],
            'alt_text_suggestions': [
                f"Diagram showing {keyword} implementation",
                f"Chart displaying {keyword} benefits",
                f"Infographic about {keyword} process"
            ],
            'url_slug': keyword.lower().replace(' ', '-').replace('?', '').replace('!', ''),
            'focus_keyword': keyword,
            'secondary_keywords': self.get_secondary_keywords(keyword)
        }
    
    def get_secondary_keywords(self, primary_keyword: str) -> List[str]:
        """Get secondary keyword suggestions"""
        base_keyword = primary_keyword.lower()
        
        # Generate variations
        variations = [
            base_keyword.replace('how to', ''),
            base_keyword.replace('best', ''),
            base_keyword.replace('guide', ''),
            f"{base_keyword} tips",
            f"{base_keyword} tutorial",
            f"{base_keyword} examples"
        ]
        
        return [v for v in variations if v and v != base_keyword][:5]
    
    def suggest_internal_links(self, keyword: str) -> List[str]:
        """Suggest internal linking opportunities"""
        
        # Mock internal pages
        internal_pages = [
            f"/blog/{keyword.lower().replace(' ', '-')}",
            "/services/seo-optimization",
            "/about-us",
            "/contact",
            "/case-studies",
            "/pricing"
        ]
        
        return internal_pages[:3]
    
    def suggest_external_sources(self, keyword: str, intent: str) -> List[str]:
        """Suggest authoritative external sources"""
        
        if intent == 'informational':
            return [
                "Industry reports and whitepapers",
                "Academic research papers",
                "Government statistics",
                "Industry association websites"
            ]
        else:
            return [
                "Product documentation",
                "Customer testimonials",
                "Third-party review sites",
                "Industry forums and communities"
            ]
    
    def define_content_goals(self, intent: str) -> List[str]:
        """Define content goals based on intent"""
        
        goals = {
            'transactional': [
                'Generate qualified leads',
                'Drive product trials/demos',
                'Increase conversions',
                'Reduce bounce rate'
            ],
            'commercial': [
                'Educate prospects',
                'Build trust and authority',
                'Support buying decisions',
                'Capture email leads'
            ],
            'informational': [
                'Answer user questions',
                'Establish expertise',
                'Build organic traffic',
                'Increase time on page'
            ],
            'navigational': [
                'Direct users to right pages',
                'Improve user experience',
                'Reduce navigation friction',
                'Increase engagement'
            ]
        }
        
        return goals.get(intent, ['Increase organic traffic', 'Improve user engagement'])
    
    def define_success_metrics(self, intent: str) -> List[str]:
        """Define success metrics for content"""
        
        metrics = {
            'transactional': [
                'Conversion rate',
                'Lead quality score',
                'Cost per acquisition',
                'Revenue generated'
            ],
            'commercial': [
                'Page rankings',
                'Organic traffic',
                'Time on page',
                'Email signups'
            ],
            'informational': [
                'Search visibility',
                'Backlinks acquired',
                'Social shares',
                'Return visitor rate'
            ],
            'navigational': [
                'Click-through rate',
                'User satisfaction',
                'Task completion rate',
                'Pages per session'
            ]
        }
        
        return metrics.get(intent, ['Organic traffic', 'Engagement metrics'])
    
    def technical_seo_audit(self, url: str) -> Dict:
        """Perform technical SEO audit"""
        
        audit_results = {
            'url': url,
            'overall_score': 0,
            'checks': {},
            'recommendations': []
        }
        
        # Mock technical checks (in real implementation, these would be actual tests)
        checks = {
            'page_speed': self.check_page_speed(url),
            'mobile_friendly': self.check_mobile_friendly(url),
            'ssl_certificate': self.check_ssl_certificate(url),
            'meta_tags': self.check_meta_tags(url),
            'heading_structure': self.check_heading_structure(url),
            'image_optimization': self.check_image_optimization(url),
            'internal_linking': self.check_internal_linking(url),
            'schema_markup': self.check_schema_markup(url),
            'robots_txt': self.check_robots_txt(url),
            'sitemap': self.check_sitemap(url)
        }
        
        audit_results['checks'] = checks
        audit_results['overall_score'] = sum(check['score'] for check in checks.values()) / len(checks)
        
        # Generate recommendations
        for check_name, check_result in checks.items():
            if check_result['score'] < 70:
                audit_results['recommendations'].append(check_result['recommendation'])
        
        return audit_results
    
    def check_page_speed(self, url: str) -> Dict:
        """Check page speed (mock implementation)"""
        return {
            'score': 75,
            'status': 'good',
            'details': 'Page loads in 2.3 seconds',
            'recommendation': 'Optimize images for faster loading'
        }
    
    def check_mobile_friendly(self, url: str) -> Dict:
        """Check mobile friendliness"""
        return {
            'score': 85,
            'status': 'good',
            'details': 'Mobile-responsive design detected',
            'recommendation': None
        }
    
    def check_ssl_certificate(self, url: str) -> Dict:
        """Check SSL certificate"""
        return {
            'score': 100,
            'status': 'excellent',
            'details': 'Valid SSL certificate installed',
            'recommendation': None
        }
    
    def check_meta_tags(self, url: str) -> Dict:
        """Check meta tags"""
        return {
            'score': 60,
            'status': 'needs_improvement',
            'details': 'Meta description missing',
            'recommendation': 'Add unique meta descriptions for all pages'
        }
    
    def check_heading_structure(self, url: str) -> Dict:
        """Check heading structure"""
        return {
            'score': 70,
            'status': 'good',
            'details': 'Proper H1-H6 structure',
            'recommendation': 'Use more H2 tags for content sections'
        }
    
    def check_image_optimization(self, url: str) -> Dict:
        """Check image optimization"""
        return {
            'score': 55,
            'status': 'needs_improvement',
            'details': 'Images missing alt text',
            'recommendation': 'Add descriptive alt text to all images'
        }
    
    def check_internal_linking(self, url: str) -> Dict:
        """Check internal linking"""
        return {
            'score': 65,
            'status': 'fair',
            'details': 'Limited internal links',
            'recommendation': 'Add more internal links to related content'
        }
    
    def check_schema_markup(self, url: str) -> Dict:
        """Check schema markup"""
        return {
            'score': 40,
            'status': 'needs_improvement',
            'details': 'No structured data found',
            'recommendation': 'Implement schema markup for better SERP features'
        }
    
    def check_robots_txt(self, url: str) -> Dict:
        """Check robots.txt"""
        return {
            'score': 80,
            'status': 'good',
            'details': 'Robots.txt file exists and is properly formatted',
            'recommendation': None
        }
    
    def check_sitemap(self, url: str) -> Dict:
        """Check sitemap"""
        return {
            'score': 90,
            'status': 'excellent',
            'details': 'XML sitemap found and accessible',
            'recommendation': None
        }
    
    def generate_seo_report(self, website_url: str) -> Dict:
        """Generate comprehensive SEO report"""
        
        # Technical audit
        technical_audit = self.technical_seo_audit(website_url)
        
        # Keyword opportunities
        keyword_opportunities = self.generate_seo_keywords("Software", "Business")
        
        # Content gaps (mock existing content)
        existing_content = ["blog post about marketing", "landing page for tools", "about us page"]
        content_gaps = self.analyze_content_gaps(existing_content)
        
        # Performance insights from ad data
        performance_insights = self.get_performance_insights()
        
        report = {
            'website_url': website_url,
            'generated_at': datetime.now().isoformat(),
            'technical_seo': technical_audit,
            'keyword_opportunities': {
                'total_keywords': len(keyword_opportunities),
                'high_priority': len([k for k in keyword_opportunities if k['priority'] == 'high']),
                'top_10_keywords': keyword_opportunities[:10]
            },
            'content_strategy': {
                'content_gaps': content_gaps[:10],
                'total_gaps': len(content_gaps),
                'recommended_content': self.recommend_next_content(content_gaps)
            },
            'performance_insights': performance_insights,
            'action_plan': self.generate_action_plan(technical_audit, keyword_opportunities, content_gaps)
        }
        
        return report
    
    def get_performance_insights(self) -> Dict:
        """Get insights from ad performance data"""
        try:
            # Load ad history data
            df = pd.read_csv('data/ad_history.csv')
            
            # Top performing keywords
            top_keywords = df.groupby('keyword')['revenue'].sum().sort_values(ascending=False).head(10)
            
            # Best performing intent categories
            intent_performance = df.groupby('intent_category')['roi'].mean().sort_values(ascending=False)
            
            # Conversion insights
            avg_cvr = df['cvr'].mean()
            best_cvr_products = df.groupby('product')['cvr'].mean().sort_values(ascending=False).head(5)
            
            insights = {
                'top_keywords': [
                    {
                        'keyword': keyword,
                        'total_revenue': revenue,
                        'avg_roi': df[df['keyword'] == keyword]['roi'].mean()
                    }
                    for keyword, revenue in top_keywords.items()
                ],
                'intent_performance': [
                    {
                        'intent': intent,
                        'avg_roi': roi,
                        'recommendation': f"Focus on {intent} intent for better performance"
                    }
                    for intent, roi in intent_performance.items()
                ],
                'conversion_insights': {
                    'overall_avg_cvr': avg_cvr,
                    'best_converting_products': [
                        {
                            'product': product,
                            'avg_cvr': cvr,
                            'recommendation': f"Scale {product} campaigns - high conversion potential"
                        }
                        for product, cvr in best_cvr_products.items()
                    ]
                },
                'performance_trends': {
                    'total_campaigns': len(df['campaign_id'].unique()),
                    'total_revenue': df['revenue'].sum(),
                    'total_spend': df['spend'].sum(),
                    'overall_roi': df['roi'].mean()
                }
            }
            
            return insights
        except Exception as e:
            logger.error(f"Performance insights analysis failed: {e}")
            return {'error': str(e)}
    
    def analyze_site_intent(self, site_content: str) -> Dict:
        """Analyze website intent using Gemini 1.5 Flash"""
        try:
            # Simulate Gemini analysis (in production, would use actual Gemini API)
            intent_analysis = {
                'intent': self._classify_site_intent(site_content),
                'keywords': self._extract_primary_keywords(site_content),
                'gaps': self._identify_content_gaps(site_content),
                'strategy': self._recommend_seo_strategy(site_content)
            }
            
            return intent_analysis
        except Exception as e:
            logger.error(f"Site intent analysis failed: {e}")
            return {'error': str(e)}
    
    def generate_automation_package(self, website_url: str, product_description: str = None, automation_level: str = "full") -> Dict:
        """Generate complete SEO package with automation"""
        try:
            # Analyze site
            site_content = product_description or f"Business website: {website_url}"
            site_analysis = self.analyze_site_intent(site_content)
            
            # Generate search ads (3 headlines, 2 descriptions each)
            search_ads = []
            base_keywords = site_analysis['keywords'][:5]  # Top 5 keywords
            
            for i, keyword in enumerate(base_keywords):
                for variant in range(3):  # 3 headline variants
                    headline = self._generate_headline(keyword, variant)
                    for desc_variant in range(2):  # 2 description variants
                        description = self._generate_description(keyword, desc_variant)
                        
                        search_ads.append({
                            'variant': f"{chr(65 + i)}{variant + 1}",
                            'keyword': keyword,
                            'headline': headline,
                            'description': description,
                            'cta': 'Shop Now'
                        })
            
            # Generate meta tags
            meta_tags = {
                'title': self._generate_meta_title(site_analysis['keywords']),
                'description': self._generate_meta_description(site_analysis['keywords']),
                'keywords': ', '.join(site_analysis['keywords'][:10])
            }
            
            # Generate keyword strategy (top 5 high-intent keywords)
            keyword_strategy = []
            for keyword in base_keywords:
                keyword_data = self._analyze_keyword_potential(keyword)
                keyword_strategy.append(keyword_data)
            
            package = {
                'website_url': website_url,
                'automation_level': automation_level,
                'generated_at': datetime.now().isoformat(),
                'search_ads': search_ads,
                'meta_tags': meta_tags,
                'keyword_strategy': keyword_strategy,
                'site_analysis': site_analysis
            }
            
            return package
        except Exception as e:
            logger.error(f"SEO automation package generation failed: {e}")
            return {'error': str(e)}
    
    def calculate_seo_strength(self, content_type: str, content: str, target_keyword: str = None) -> Dict:
        """Calculate SEO strength score (1-100)"""
        try:
            score = 0
            
            if content_type == "ad":
                score = self._calculate_ad_seo_score(content)
            elif content_type == "meta":
                score = self._calculate_meta_seo_score(content)
            elif content_type == "keyword":
                score = self._calculate_keyword_seo_score(content, target_keyword)
            else:
                score = 50  # Default
            
            return {
                'content_type': content_type,
                'content': content,
                'seo_strength_score': score,
                'analysis': self._get_seo_analysis(score),
                'recommendations': self._get_seo_recommendations(score, content_type)
            }
        except Exception as e:
            logger.error(f"SEO strength calculation failed: {e}")
            return {'error': str(e)}
    
    def get_seo_health_status(self) -> Dict:
        """Get current SEO health status"""
        try:
            # Simulate health check
            health_status = {
                'current_seo_status': self._assess_current_seo(),
                'ai_optimized_status': self._check_ai_optimization(),
                'predicted_profit_lift': self._calculate_profit_lift(),
                'health_score': self._calculate_overall_health(),
                'recommendations': self._get_health_recommendations(),
                'last_checked': datetime.now().isoformat()
            }
            
            return health_status
        except Exception as e:
            logger.error(f"SEO health check failed: {e}")
            return {'error': str(e)}
    
    # Helper methods
    def _classify_site_intent(self, content: str) -> str:
        """Classify website intent"""
        content_lower = content.lower()
        
        if any(word in content_lower for word in ['shop', 'buy', 'store', 'cart', 'checkout']):
            return 'e-commerce'
        elif any(word in content_lower for word in ['service', 'consulting', 'agency', 'professional']):
            return 'service-based'
        elif any(word in content_lower for word in ['blog', 'news', 'article', 'content']):
            return 'content-publishing'
        elif any(word in content_lower for word in ['software', 'tool', 'platform', 'app']):
            return 'saas'
        else:
            return 'corporate'
    
    def _extract_primary_keywords(self, content: str) -> List[str]:
        """Extract primary keywords from content"""
        # Simulate keyword extraction
        words = content.lower().split()
        # Filter out common words and extract business-relevant terms
        business_words = [word for word in words if len(word) > 3 and word.isalpha()]
        return list(set(business_words))[:10]
    
    def _identify_content_gaps(self, content: str) -> List[str]:
        """Identify content gaps"""
        # Simulate content gap analysis
        common_gaps = [
            'FAQ page',
            'Case studies',
            'Testimonials',
            'Pricing page',
            'How-to guides',
            'Product comparisons',
            'Industry statistics',
            'Video tutorials',
            'Download resources',
            'Newsletter signup'
        ]
        return random.sample(common_gaps, min(5, len(common_gaps)))
    
    def _recommend_seo_strategy(self, content: str) -> str:
        """Recommend SEO strategy based on content"""
        intent = self._classify_site_intent(content)
        
        strategies = {
            'e-commerce': 'Focus on product pages, category optimization, and shopping campaigns',
            'service-based': 'Emphasize expertise, service pages, and local SEO',
            'content-publishing': 'Prioritize content marketing, topic authority, and engagement',
            'saas': 'Optimize for features, use cases, and technical documentation',
            'corporate': 'Build brand authority, PR, and thought leadership'
        }
        
        return strategies.get(intent, 'General SEO optimization')
    
    def _generate_headline(self, keyword: str, variant: int) -> str:
        """Generate headline variant"""
        templates = [
            f"Buy {keyword.title()} - Best Prices {datetime.now().year}",
            f"{keyword.title()} for Sale - Limited Time Offer",
            f"Premium {keyword.title()} - Free Shipping"
        ]
        return templates[variant % len(templates)]
    
    def _generate_description(self, keyword: str, variant: int) -> str:
        """Generate description variant"""
        templates = [
            f"Shop our wide selection of {keyword}. High quality products with fast shipping.",
            f"Discover the best {keyword} online. Top-rated items with excellent reviews.",
            f"Find your perfect {keyword} today. Premium quality at competitive prices."
        ]
        return templates[variant % len(templates)]
    
    def _generate_meta_title(self, keywords: List[str]) -> str:
        """Generate optimized meta title"""
        primary_keyword = keywords[0] if keywords else "Products"
        return f"{primary_keyword.title()} | Best {primary_keyword.title()} {datetime.now().year} - Free Shipping"
    
    def _generate_meta_description(self, keywords: List[str]) -> str:
        """Generate optimized meta description"""
        primary_keyword = keywords[0] if keywords else "products"
        return f"Shop premium {primary_keyword} with exclusive offers. Fast shipping on all orders. Top-rated customer service."
    
    def _analyze_keyword_potential(self, keyword: str) -> Dict:
        """Analyze keyword potential"""
        return {
            'keyword': keyword,
            'search_volume': random.randint(500, 50000),
            'competition_score': round(random.uniform(0.3, 0.9), 2),
            'relevance_score': round(random.uniform(0.7, 1.0), 2),
            'cpc_estimate': round(random.uniform(1.5, 8.0), 2),
            'priority': 'high' if random.random() > 0.3 else 'medium'
        }
    
    def _calculate_ad_seo_score(self, ad_content: str) -> int:
        """Calculate SEO score for ad content"""
        score = 0
        
        # Length optimization
        if 20 <= len(ad_content) <= 150:
            score += 30
        
        # Keyword inclusion
        if any(word in ad_content.lower() for word in ['buy', 'shop', 'order', 'get']):
            score += 40
        
        # Urgency indicators
        if any(word in ad_content.lower() for word in ['now', 'today', 'limited', 'sale']):
            score += 20
        
        # Call to action
        if any(word in ad_content.lower() for word in ['click', 'shop', 'order']):
            score += 10
        
        return min(score, 100)
    
    def _calculate_meta_seo_score(self, meta_content: str) -> int:
        """Calculate SEO score for meta content"""
        score = 0
        
        # Length optimization
        if 30 <= len(meta_content) <= 60:  # Title
            score += 50
        elif 120 <= len(meta_content) <= 160:  # Description
            score += 40
        
        # Keyword optimization
        if any(word in meta_content.lower() for word in ['best', 'top', 'premium', 'quality']):
            score += 30
        
        return min(score, 100)
    
    def _calculate_keyword_seo_score(self, keyword: str, target: str = None) -> int:
        """Calculate SEO score for keyword"""
        score = 0
        
        # Length and relevance
        if 2 <= len(keyword.split()) <= 4:
            score += 30
        
        # Search intent indicators
        if any(word in keyword.lower() for word in ['buy', 'best', 'top', 'review']):
            score += 40
        
        # Commercial intent
        if any(word in keyword.lower() for word in ['price', 'cost', 'deal', 'discount']):
            score += 30
        
        return min(score, 100)
    
    def _get_seo_analysis(self, score: int) -> Dict:
        """Get SEO analysis based on score"""
        if score >= 90:
            return {'level': 'excellent', 'status': 'highly optimized'}
        elif score >= 80:
            return {'level': 'good', 'status': 'well optimized'}
        elif score >= 70:
            return {'level': 'fair', 'status': 'moderately optimized'}
        elif score >= 60:
            return {'level': 'poor', 'status': 'needs improvement'}
        else:
            return {'level': 'very_poor', 'status': 'major revisions needed'}
    
    def _get_seo_recommendations(self, score: int, content_type: str) -> List[str]:
        """Get SEO recommendations based on score"""
        recommendations = []
        
        if score < 80:
            if content_type == "ad":
                recommendations.extend([
                    "Add urgency indicators (limited time, sale ending)",
                    "Include stronger call-to-action words",
                    "Optimize headline length (20-60 characters)"
                ])
            elif content_type == "meta":
                recommendations.extend([
                    "Include primary keyword at the beginning",
                    "Optimize description length (150-160 characters)",
                    "Add power words (best, premium, quality)"
                ])
            elif content_type == "keyword":
                recommendations.extend([
                    "Focus on long-tail keywords",
                    "Include commercial intent modifiers",
                    "Target high-volume, low-competition terms"
                ])
        
        return recommendations
    
    def _assess_current_seo(self) -> Dict:
        """Assess current SEO status"""
        return {
            'status': 'partially_optimized',
            'score': 72,
            'issues': ['Missing meta descriptions', 'Incomplete keyword coverage'],
            'strengths': ['Good keyword density', 'Relevant content']
        }
    
    def _check_ai_optimization(self) -> Dict:
        """Check AI optimization status"""
        return {
            'status': 'ai_enabled',
            'automation_level': 'advanced',
            'features': ['Auto-generated keywords', 'AI-powered scoring', 'Automated optimization'],
            'coverage': 85
        }
    
    def _calculate_profit_lift(self) -> Dict:
        """Calculate predicted profit lift"""
        return {
            'current_roi': 4.2,
            'predicted_roi': 6.8,
            'lift_percentage': 62,
            'estimated_monthly_increase': 2500
        }
    
    def _calculate_overall_health(self) -> int:
        """Calculate overall SEO health score"""
        scores = [72, 85, 78]  # Mock scores from different aspects
        return sum(scores) // len(scores)
    
    def _get_health_recommendations(self) -> List[str]:
        """Get health recommendations"""
        return [
            "Implement all high-scoring SEO suggestions",
            "Complete meta tag optimization",
            "Expand keyword coverage",
            "Add more content to fill gaps",
            "Enable AI automation features"
        ]

# if __name__ == "__main__":
#     seo = SEOAutomation("https://yourwebsite.com")
#     
#     # Generate comprehensive SEO report
#     report = seo.generate_seo_report("https://yourwebsite.com")
#     
#     print("🔍 AdROI SEO Automation Report")
#     print("=" * 50)
#     print(f"📊 Technical SEO Score: {report['technical_seo']['overall_score']}/100")
#     print(f"🎯 Keyword Opportunities: {report['keyword_opportunities']['total_keywords']}")
#     print(f"📝 Content Gaps: {report['content_strategy']['total_gaps']}")
#     print(f"⚡ Action Items: {len(report['action_plan'])}")
#     
#     # Save report
#     with open('seo_report.json', 'w') as f:
#         json.dump(report, f, indent=2)
#     
#     print("\n📁 Full report saved to: seo_report.json")
