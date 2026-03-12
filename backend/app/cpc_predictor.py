"""
AdROI | CPC Prediction Engine
Scikit-learn Linear Regression for CPC Prediction
Author: Sathish B
"""

import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
import joblib
import os
import logging

logger = logging.getLogger(__name__)

class CPCPredictor:
    """CPC Prediction Engine using Scikit-learn Linear Regression"""
    
    def __init__(self):
        self.model = LinearRegression()
        self.scaler = StandardScaler()
        self.is_trained = False
        self.model_path = 'cpc_model.joblib'
        self.scaler_path = 'cpc_scaler.joblib'
        
        # Load existing model if available
        if os.path.exists(self.model_path) and os.path.exists(self.scaler_path):
            self.load_model()
        else:
            self.initialize_with_sample_data()
    
    def initialize_with_sample_data(self):
        """Initialize with sample historical data for training"""
        # Sample historical data based on common CPC patterns
        np.random.seed(42)
        n_samples = 1000
        
        # Features: keyword_length, competition_score, relevance_score, historical_ctr
        keyword_lengths = np.random.randint(1, 5, n_samples)
        competition_scores = np.random.uniform(0.1, 1.0, n_samples)
        relevance_scores = np.random.uniform(0.5, 1.0, n_samples)
        historical_ctrs = np.random.uniform(0.01, 0.05, n_samples)
        
        # Target: CPC (based on realistic patterns)
        # Higher competition and relevance generally means higher CPC
        base_cpc = 1.0
        cpc_values = (
            base_cpc + 
            (competition_scores * 3.0) +  # Competition adds $0-$3
            (relevance_scores * 1.5) +   # Relevance adds $0-$1.5
            (historical_ctrs * 10.0) +    # Higher CTR increases CPC
            np.random.normal(0, 0.5, n_samples)  # Random noise
        )
        cpc_values = np.clip(cpc_values, 0.5, 10.0)  # Realistic CPC range
        
        # Create feature matrix
        X = np.column_stack([
            keyword_lengths,
            competition_scores,
            relevance_scores,
            historical_ctrs
        ])
        
        # Train the model
        self.train_model(X, cpc_values)
        
        logger.info("✅ CPC Predictor initialized with sample data")
    
    def train_model(self, X, y):
        """Train the Linear Regression model"""
        try:
            # Split data
            X_train, X_test, y_train, y_test = train_test_split(
                X, y, test_size=0.2, random_state=42
            )
            
            # Scale features
            X_train_scaled = self.scaler.fit_transform(X_train)
            X_test_scaled = self.scaler.transform(X_test)
            
            # Train model
            self.model.fit(X_train_scaled, y_train)
            
            # Evaluate
            train_score = self.model.score(X_train_scaled, y_train)
            test_score = self.model.score(X_test_scaled, y_test)
            
            logger.info(f"📊 Model trained - Train R²: {train_score:.3f}, Test R²: {test_score:.3f}")
            
            # Save model
            self.save_model()
            self.is_trained = True
            
        except Exception as e:
            logger.error(f"❌ Error training model: {e}")
            self.is_trained = False
    
    def predict_cpc(self, keyword_text, competition_score, relevance_score, historical_ctr):
        """Predict CPC for a given keyword"""
        if not self.is_trained:
            logger.warning("⚠️ Model not trained, returning fallback prediction")
            return self.fallback_prediction(competition_score, relevance_score)
        
        try:
            # Prepare features
            keyword_length = len(keyword_text.split())
            features = np.array([[keyword_length, competition_score, relevance_score, historical_ctr]])
            
            # Scale features
            features_scaled = self.scaler.transform(features)
            
            # Predict
            predicted_cpc = self.model.predict(features_scaled)[0]
            
            # Ensure realistic range
            predicted_cpc = max(0.5, min(10.0, predicted_cpc))
            
            logger.info(f"🎯 CPC Prediction for '{keyword_text}': ${predicted_cpc:.2f}")
            return round(predicted_cpc, 2)
            
        except Exception as e:
            logger.error(f"❌ Error predicting CPC: {e}")
            return self.fallback_prediction(competition_score, relevance_score)
    
    def fallback_prediction(self, competition_score, relevance_score):
        """Fallback prediction if model fails"""
        # Simple rule-based fallback
        base_cpc = 1.5
        competition_factor = competition_score * 2.5
        relevance_factor = relevance_score * 1.0
        
        predicted_cpc = base_cpc + competition_factor + relevance_factor
        return round(max(0.5, min(8.0, predicted_cpc)), 2)
    
    def get_performance_warning(self, predicted_cpc, average_cpc, ctr):
        """Check if ad needs cost-optimization warning"""
        if predicted_cpc > (average_cpc * 1.2):
            return {
                "warning": True,
                "message": f"Cost-Optimization Warning: Predicted CPC (${predicted_cpc:.2f}) exceeds average by 20%+",
                "severity": "high" if predicted_cpc > (average_cpc * 1.5) else "medium",
                "recommendation": "Consider optimizing ad copy or targeting to reduce CPC"
            }
        elif ctr > 0.05 and predicted_cpc > average_cpc:
            return {
                "warning": True,
                "message": f"High Visibility Warning: High CTR ({(ctr*100):.1f}%) but elevated CPC (${predicted_cpc:.2f})",
                "severity": "medium",
                "recommendation": "Monitor performance closely"
            }
        else:
            return {
                "warning": False,
                "message": "Performance within optimal range",
                "severity": "low"
            }
    
    def save_model(self):
        """Save trained model and scaler"""
        try:
            joblib.dump(self.model, self.model_path)
            joblib.dump(self.scaler, self.scaler_path)
            logger.info("💾 Model saved successfully")
        except Exception as e:
            logger.error(f"❌ Error saving model: {e}")
    
    def load_model(self):
        """Load trained model and scaler"""
        try:
            self.model = joblib.load(self.model_path)
            self.scaler = joblib.load(self.scaler_path)
            self.is_trained = True
            logger.info("📂 Model loaded successfully")
        except Exception as e:
            logger.error(f"❌ Error loading model: {e}")
            self.is_trained = False
    
    def get_model_info(self):
        """Get model information"""
        if not self.is_trained:
            return {"status": "not_trained", "message": "Model not trained"}
        
        return {
            "status": "trained",
            "model_type": "Linear Regression",
            "features": ["keyword_length", "competition_score", "relevance_score", "historical_ctr"],
            "target": "CPC",
            "coefficients": self.model.coef_.tolist(),
            "intercept": float(self.model.intercept_)
        }

# Global predictor instance
cpc_predictor = CPCPredictor()
