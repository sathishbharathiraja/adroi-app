"""
AdROI | Cost-Aware AI
Module 2 & 3: Data Acquisition & Cost-Aware Generation
Mathematical Optimization Engine
"""

import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import LabelEncoder
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics import mean_absolute_percentage_error
import re
from typing import Dict, List, Tuple, Optional

class CostAwareAnalytics:
    """Cost-Aware Analytics Engine for AdROI System"""
    
    def __init__(self):
        self.data = None
        self.cpc_model = LinearRegression()
        self.cvr_model = LinearRegression()
        self.keyword_encoder = LabelEncoder()
        self.product_encoder = LabelEncoder()
        self.audience_encoder = LabelEncoder()
        self.tfidf_vectorizer = TfidfVectorizer(max_features=100)
        self.trained = False
        
    def load_data(self, csv_path: str):
        """Load and preprocess ad history data"""
        self.data = pd.read_csv(csv_path)
        self._preprocess_data()
        self._train_models()
        return self.data
    
    def _preprocess_data(self):
        """Preprocess data for model training"""
        # Create features
        self.data['keyword_length'] = self.data['keyword'].str.len()
        self.data['has_numbers'] = self.data['keyword'].str.contains(r'\d').astype(int)
        self.data['is_high_intent'] = (self.data['intent_category'] == 'High-Intent').astype(int)
        
        # Encode categorical variables
        self.data['keyword_encoded'] = self.keyword_encoder.fit_transform(self.data['keyword'])
        self.data['product_encoded'] = self.product_encoder.fit_transform(self.data['product'])
        self.data['audience_encoded'] = self.audience_encoder.fit_transform(self.data['target_audience'])
        
    def _train_models(self):
        """Train predictive models for CPC and CVR"""
        # Feature matrix
        features = ['keyword_encoded', 'product_encoded', 'audience_encoded', 
                   'keyword_length', 'has_numbers', 'is_high_intent']
        X = self.data[features]
        
        # Train CPC model
        self.cpc_model.fit(X, self.data['cpc'])
        
        # Train CVR model
        self.cvr_model.fit(X, self.data['cvr'])
        
        self.trained = True
        
    def predict_metrics(self, keyword: str, product: str, audience: str) -> Dict:
        """Predict CPC and CVR for new ad combination"""
        if not self.trained:
            raise ValueError("Models not trained yet. Call load_data() first.")
        
        # Preprocess input
        keyword_length = len(keyword)
        has_numbers = bool(re.search(r'\d', keyword))
        is_high_intent = self._classify_intent(keyword)
        
        # Encode categorical variables
        try:
            keyword_encoded = self.keyword_encoder.transform([keyword])[0]
        except ValueError:
            keyword_encoded = 0  # Default for unknown keywords
            
        try:
            product_encoded = self.product_encoder.transform([product])[0]
        except ValueError:
            product_encoded = 0  # Default for unknown products
            
        try:
            audience_encoded = self.audience_encoder.transform([audience])[0]
        except ValueError:
            audience_encoded = 0  # Default for unknown audiences
        
        # Create feature vector
        X_new = np.array([[keyword_encoded, product_encoded, audience_encoded,
                          keyword_length, has_numbers, is_high_intent]])
        
        # Make predictions
        predicted_cpc = max(0.5, self.cpc_model.predict(X_new)[0])  # Minimum CPC of $0.5
        predicted_cvr = max(0.01, min(0.5, self.cvr_model.predict(X_new)[0]))  # Clamp between 1% and 50%
        
        return {
            'predicted_cpc': round(predicted_cpc, 2),
            'predicted_cvr': round(predicted_cvr, 4),
            'is_high_intent': is_high_intent,
            'confidence_score': self._calculate_confidence(X_new)
        }
    
    def _classify_intent(self, keyword: str) -> int:
        """Classify keyword intent using NLP patterns"""
        high_intent_patterns = [
            r'\bbuy\b', r'\bpurchase\b', r'\border\b', r'\bnow\b', r'\btoday\b',
            r'\bprice\b', r'\bcost\b', r'\bdiscount\b', r'\bsale\b', r'\boffer\b',
            r'\bshipping\b', r'\bdelivery\b', r'\bguarantee\b', r'\bpremium\b'
        ]
        
        keyword_lower = keyword.lower()
        for pattern in high_intent_patterns:
            if re.search(pattern, keyword_lower):
                return 1  # High-Intent
        return 0  # Low-Intent
    
    def _calculate_confidence(self, X_new: np.ndarray) -> float:
        """Calculate confidence score for predictions"""
        # Simple confidence based on feature similarity to training data
        distances = []
        for _, row in self.data.iterrows():
            train_features = np.array([row['keyword_encoded'], row['product_encoded'], 
                                     row['audience_encoded'], row['keyword_length'], 
                                     row['has_numbers'], row['is_high_intent']])
            distance = np.linalg.norm(X_new[0] - train_features)
            distances.append(distance)
        
        # Confidence inversely proportional to average distance
        avg_distance = np.mean(distances)
        confidence = max(0.1, min(0.95, 1.0 / (1.0 + avg_distance * 0.1)))
        
        return round(confidence, 2)
    
    def calculate_profit(self, predicted_cpc: float, predicted_cvr: float, 
                        estimated_revenue: float, estimated_clicks: int) -> Dict:
        """
        Calculate profit using the ranking function:
        Profit = (CVR × Revenue) - CPC
        """
        # Calculate financial metrics
        estimated_conversions = estimated_clicks * predicted_cvr
        total_revenue = estimated_conversions * estimated_revenue
        total_cost = estimated_clicks * predicted_cpc
        profit = total_revenue - total_cost
        roi = (total_revenue / total_cost) if total_cost > 0 else 0
        
        return {
            'estimated_conversions': int(estimated_conversions),
            'total_revenue': round(total_revenue, 2),
            'total_cost': round(total_cost, 2),
            'profit': round(profit, 2),
            'roi': round(roi, 2),
            'profit_per_click': round(profit / estimated_clicks, 2) if estimated_clicks > 0 else 0
        }
    
    def pareto_optimal_selection(self, ads: List[Dict]) -> List[Dict]:
        """
        Select Pareto-optimal ads that balance reach and cost
        Only allow ads that reach Pareto-optimal balance to proceed
        """
        if not ads:
            return []
        
        # Extract metrics
        profits = [ad['profit'] for ad in ads]
        costs = [ad['total_cost'] for ad in ads]
        
        # Find Pareto-optimal points
        pareto_optimal = []
        
        for i, ad in enumerate(ads):
            is_pareto = True
            
            # Check if any other ad dominates this ad
            for j, other_ad in enumerate(ads):
                if i != j:
                    # Other ad dominates if it has higher profit and lower cost
                    if (other_ad['profit'] > ad['profit'] and 
                        other_ad['total_cost'] < ad['total_cost']):
                        is_pareto = False
                        break
            
            if is_pareto:
                pareto_optimal.append(ad)
        
        # Sort by profit (highest first)
        pareto_optimal.sort(key=lambda x: x['profit'], reverse=True)
        
        return pareto_optimal
    
    def calculate_mape(self, actual: List[float], predicted: List[float]) -> float:
        """Calculate Mean Absolute Percentage Error"""
        return mean_absolute_percentage_error(actual, predicted)
    
    def get_model_performance(self) -> Dict:
        """Get model performance metrics"""
        if not self.trained:
            return {"error": "Models not trained yet"}
        
        # Test on training data (in production, use separate test set)
        features = ['keyword_encoded', 'product_encoded', 'audience_encoded', 
                   'keyword_length', 'has_numbers', 'is_high_intent']
        X = self.data[features]
        
        cpc_pred = self.cpc_model.predict(X)
        cvr_pred = self.cvr_model.predict(X)
        
        cpc_mape = self.calculate_mape(self.data['cpc'], cpc_pred)
        cvr_mape = self.calculate_mape(self.data['cvr'], cvr_pred)
        
        return {
            'cpc_mape': round(cpc_mape, 4),
            'cvr_mape': round(cvr_mape, 4),
            'model_accuracy': round((1 - (cpc_mape + cvr_mape) / 2) * 100, 2),
            'training_samples': len(self.data)
        }
    
    def get_intent_distribution(self) -> Dict:
        """Get distribution of keyword intents"""
        if self.data is None:
            return {"error": "No data loaded"}
        
        high_intent = self.data[self.data['intent_category'] == 'High-Intent']
        low_intent = self.data[self.data['intent_category'] == 'Low-Intent']
        
        return {
            'high_intent_count': len(high_intent),
            'low_intent_count': len(low_intent),
            'high_intent_avg_cpc': round(high_intent['cpc'].mean(), 2),
            'low_intent_avg_cpc': round(low_intent['cpc'].mean(), 2),
            'high_intent_avg_cvr': round(high_intent['cvr'].mean(), 4),
            'low_intent_avg_cvr': round(low_intent['cvr'].mean(), 4),
            'high_intent_avg_roi': round(high_intent['roi'].mean(), 1),
            'low_intent_avg_roi': round(low_intent['roi'].mean(), 1)
        }
