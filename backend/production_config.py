"""
AdROI Production Configuration
Production-ready settings for the AdROI advertising optimization system
"""

import os
from typing import List

# Database Configuration
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///adroi_production.db")
DATABASE_POOL_SIZE = int(os.getenv("DATABASE_POOL_SIZE", "10"))
DATABASE_MAX_OVERFLOW = int(os.getenv("DATABASE_MAX_OVERFLOW", "20"))

# API Configuration
API_HOST = os.getenv("API_HOST", "0.0.0.0")
API_PORT = int(os.getenv("API_PORT", "7777"))
API_WORKERS = int(os.getenv("API_WORKERS", "4"))
API_RELOAD = os.getenv("API_RELOAD", "false").lower() == "true"

# Security Configuration
SECRET_KEY = os.getenv("SECRET_KEY", "your-production-secret-key-change-this")
JWT_ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "60"))

# CORS Configuration
ALLOWED_ORIGINS: List[str] = os.getenv("ALLOWED_ORIGINS", "http://localhost:3000,http://localhost:5173,https://yourdomain.com").split(",")

# AI Model Configuration
MODEL_PATH = os.getenv("MODEL_PATH", "./models/cpc_predictor.pkl")
MODEL_RETRAIN_INTERVAL = int(os.getenv("MODEL_RETRAIN_INTERVAL", "7"))  # days
MODEL_CONFIDENCE_THRESHOLD = float(os.getenv("MODEL_CONFIDENCE_THRESHOLD", "0.7"))

# Keyword Generation Configuration
MAX_KEYWORDS_PER_REQUEST = int(os.getenv("MAX_KEYWORDS_PER_REQUEST", "100"))
KEYWORD_GENERATION_TIMEOUT = int(os.getenv("KEYWORD_GENERATION_TIMEOUT", "30"))

# Ad Generation Configuration
MAX_ADS_PER_CAMPAIGN = int(os.getenv("MAX_ADS_PER_CAMPAIGN", "5"))
AD_GENERATION_TIMEOUT = int(os.getenv("AD_GENERATION_TIMEOUT", "30"))

# Publishing Configuration
PUBLISHING_ENABLED = os.getenv("PUBLISHING_ENABLED", "true").lower() == "true"
PUBLISHING_PLATFORMS = os.getenv("PUBLISHING_PLATFORMS", "google,facebook,microsoft").split(",")

# Rate Limiting
RATE_LIMIT_REQUESTS = int(os.getenv("RATE_LIMIT_REQUESTS", "100"))
RATE_LIMIT_WINDOW = int(os.getenv("RATE_LIMIT_WINDOW", "60"))  # seconds

# Logging Configuration
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
LOG_FILE = os.getenv("LOG_FILE", "./logs/adroi.log")
LOG_MAX_SIZE = int(os.getenv("LOG_MAX_SIZE", "10485760"))  # 10MB
LOG_BACKUP_COUNT = int(os.getenv("LOG_BACKUP_COUNT", "5"))

# Monitoring Configuration
METRICS_ENABLED = os.getenv("METRICS_ENABLED", "true").lower() == "true"
HEALTH_CHECK_INTERVAL = int(os.getenv("HEALTH_CHECK_INTERVAL", "30"))

# Performance Configuration
CACHE_TTL = int(os.getenv("CACHE_TTL", "300"))  # 5 minutes
MAX_CONCURRENT_KEYWORD_GENERATIONS = int(os.getenv("MAX_CONCURRENT_KEYWORD_GENERATIONS", "5"))
MAX_CONCURRENT_AD_GENERATIONS = int(os.getenv("MAX_CONCURRENT_AD_GENERATIONS", "3"))

# Business Rules Configuration
MIN_CAMPAIGN_BUDGET = float(os.getenv("MIN_CAMPAIGN_BUDGET", "100.0"))
MAX_CAMPAIGN_BUDGET = float(os.getenv("MAX_CAMPAIGN_BUDGET", "100000.0"))
MIN_CPC_BID = float(os.getenv("MIN_CPC_BID", "0.01"))
MAX_CPC_BID = float(os.getenv("MAX_CPC_BID", "100.0"))

# Feature Flags
ENABLE_ADVANCED_ANALYTICS = os.getenv("ENABLE_ADVANCED_ANALYTICS", "true").lower() == "true"
ENABLE_REAL_TIME_BIDDING = os.getenv("ENABLE_REAL_TIME_BIDDING", "false").lower() == "true"
ENABLE_MULTI_PLATFORM_SYNC = os.getenv("ENABLE_MULTI_PLATFORM_SYNC", "true").lower() == "true"

# External API Configuration
GOOGLE_ADS_API_KEY = os.getenv("GOOGLE_ADS_API_KEY", "")
FACEBOOK_ADS_API_KEY = os.getenv("FACEBOOK_ADS_API_KEY", "")
MICROSOFT_ADS_API_KEY = os.getenv("MICROSOFT_ADS_API_KEY", "")

# Email Configuration (for notifications)
SMTP_HOST = os.getenv("SMTP_HOST", "")
SMTP_PORT = int(os.getenv("SMTP_PORT", "587"))
SMTP_USERNAME = os.getenv("SMTP_USERNAME", "")
SMTP_PASSWORD = os.getenv("SMTP_PASSWORD", "")
EMAIL_FROM = os.getenv("EMAIL_FROM", "noreply@adroi.com")

# Backup Configuration
BACKUP_ENABLED = os.getenv("BACKUP_ENABLED", "true").lower() == "true"
BACKUP_INTERVAL = int(os.getenv("BACKUP_INTERVAL", "24"))  # hours
BACKUP_RETENTION_DAYS = int(os.getenv("BACKUP_RETENTION_DAYS", "30"))

# Production Environment Check
def is_production():
    """Check if running in production environment"""
    return os.getenv("ENVIRONMENT", "development").lower() == "production"

# Validation Functions
def validate_config():
    """Validate critical configuration values"""
    errors = []
    
    if is_production():
        if SECRET_KEY == "your-production-secret-key-change-this":
            errors.append("SECRET_KEY must be changed in production")
        
        if not ALLOWED_ORIGINS:
            errors.append("ALLOWED_ORIGINS must be set in production")
        
        if not DATABASE_URL or DATABASE_URL.startswith("sqlite://"):
            errors.append("Production database should be PostgreSQL or MySQL")
    
    return errors

# Environment-specific settings
if is_production():
    # Production overrides
    API_RELOAD = False
    LOG_LEVEL = "WARNING"
    METRICS_ENABLED = True
    PUBLISHING_ENABLED = True
