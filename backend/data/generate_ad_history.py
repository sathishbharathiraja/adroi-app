#!/usr/bin/env python3
"""
AdROI | Cost-Aware AI
Data Generation Module - Module 1
Generate synthetic ad history dataset for training
"""

import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

def generate_ad_history(num_rows=100):
    """Generate synthetic ad history data for cost-aware AI training"""
    
    # Keywords with intent classification
    keywords = [
        # High-Intent Keywords
        'buy now', 'purchase online', 'best price', 'discount offer', 'free shipping',
        'order today', 'limited time', 'sale items', 'clearance sale', 'special offer',
        'instant delivery', 'money back', 'guaranteed', 'premium quality', 'professional service',
        
        # Low-Intent Keywords
        'learn more', 'information', 'research', 'compare prices', 'read reviews',
        'browse catalog', 'product details', 'specifications', 'features list', 'user guide',
        'how to use', 'tips and tricks', 'best practices', 'tutorial', 'examples'
    ]
    
    # Product categories
    products = [
        'AI Software', 'Marketing Tools', 'E-commerce Platform', 'CRM System',
        'Analytics Dashboard', 'Email Marketing', 'Social Media Tool', 'SEO Software',
        'Content Management', 'Project Management', 'Customer Support', 'Sales Automation'
    ]
    
    # Campaign types
    campaign_types = ['Search Ads', 'Display Ads', 'Social Ads', 'Video Ads', 'Native Ads']
    
    # Target audiences
    audiences = [
        'Small Business', 'Enterprise', 'Startups', 'Marketing Agencies',
        'E-commerce', 'SaaS Companies', 'B2B', 'B2C', 'Tech Companies', 'Retail'
    ]
    
    data = []
    
    for i in range(num_rows):
        # Generate random data
        keyword = random.choice(keywords)
        product = random.choice(products)
        campaign_type = random.choice(campaign_types)
        audience = random.choice(audiences)
        
        # Calculate metrics based on intent
        is_high_intent = keyword in ['buy now', 'purchase online', 'best price', 'discount offer', 'free shipping',
                                   'order today', 'limited time', 'sale items', 'clearance sale', 'special offer',
                                   'instant delivery', 'money back', 'guaranteed', 'premium quality', 'professional service']
        
        # Base metrics
        base_cpc = np.random.uniform(0.5, 8.0)
        base_ctr = np.random.uniform(0.01, 0.08)
        base_cvr = np.random.uniform(0.01, 0.12)
        
        # Adjust based on intent
        if is_high_intent:
            base_cpc *= 1.5  # Higher CPC for high-intent
            base_cvr *= 2.0  # Higher conversion for high-intent
        else:
            base_cpc *= 0.7  # Lower CPC for low-intent
            base_cvr *= 0.6  # Lower conversion for low-intent
        
        # Generate metrics
        clicks = int(np.random.uniform(50, 2000))
        impressions = int(clicks / base_ctr)
        conversions = int(clicks * base_cvr)
        cpc = round(base_cpc, 2)
        spend = round(clicks * cpc, 2)
        revenue = round(conversions * np.random.uniform(50, 500), 2)
        profit = round(revenue - spend, 2)
        roi = round((revenue / spend) * 100, 2) if spend > 0 else 0
        
        # Create record
        record = {
            'campaign_id': f'CAM_{i+1:03d}',
            'date': (datetime.now() - timedelta(days=random.randint(1, 90))).strftime('%Y-%m-%d'),
            'product': product,
            'campaign_type': campaign_type,
            'target_audience': audience,
            'keyword': keyword,
            'intent_category': 'High-Intent' if is_high_intent else 'Low-Intent',
            'impressions': impressions,
            'clicks': clicks,
            'conversions': conversions,
            'cpc': cpc,
            'spend': spend,
            'revenue': revenue,
            'profit': profit,
            'roi': roi,
            'ctr': round(base_ctr, 4),
            'cvr': round(base_cvr, 4)
        }
        
        data.append(record)
    
    return pd.DataFrame(data)

if __name__ == "__main__":
    # Generate 100 rows of ad history data
    df = generate_ad_history(100)
    
    # Save to CSV
    df.to_csv('ad_history.csv', index=False)
    
    print("✅ AdROI | Cost-Aware AI - Data Generated Successfully")
    print(f"📊 Generated {len(df)} records")
    print(f"🎯 High-Intent Keywords: {len(df[df['intent_category'] == 'High-Intent'])}")
    print(f"🔍 Low-Intent Keywords: {len(df[df['intent_category'] == 'Low-Intent'])}")
    print(f"💰 Average CPC: ${df['cpc'].mean():.2f}")
    print(f"📈 Average ROI: {df['roi'].mean():.1f}%")
    print("📁 Saved to: ad_history.csv")
