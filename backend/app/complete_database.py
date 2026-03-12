"""
AdROI | Cost-Aware AI
Complete Database Schema with SQLAlchemy
"""

from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime, Boolean, ForeignKey, Text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship
from datetime import datetime
import os

# Database configuration
DATABASE_URL = "sqlite:///./adroi_complete.db"

# Create engine
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

class User(Base):
    """User table for authentication"""
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    company_name = Column(String, nullable=False)
    hashed_password = Column(String, nullable=False)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    campaigns = relationship("Campaign", back_populates="owner")

class Campaign(Base):
    """Campaign table with budget, keyword, and product price"""
    __tablename__ = "campaigns"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    keyword = Column(String, nullable=False)
    product_price = Column(Float, nullable=False)
    budget = Column(Float, nullable=False)
    target_cvr = Column(Float, nullable=False)
    status = Column(String, default="draft")  # draft, active, paused
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Foreign key
    owner_id = Column(Integer, ForeignKey("users.id"))
    
    # Relationships
    owner = relationship("User", back_populates="campaigns")
    ads = relationship("Ad", back_populates="campaign")
    performances = relationship("Performance", back_populates="campaign")

class Ad(Base):
    """Ads table with text and CPC"""
    __tablename__ = "ads"
    
    id = Column(Integer, primary_key=True, index=True)
    ad_id = Column(String, unique=True, index=True, nullable=False)
    headline = Column(Text, nullable=False)
    description = Column(Text, nullable=False)
    variant = Column(Integer, nullable=False)  # 1, 2, or 3
    cpc = Column(Float, nullable=False)
    profit_score = Column(Float, default=0.0)
    status = Column(String, default="pending")  # pending, approved, rejected
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Foreign keys
    campaign_id = Column(Integer, ForeignKey("campaigns.id"))
    
    # Relationships
    campaign = relationship("Campaign", back_populates="ads")
    performances = relationship("Performance", back_populates="ad")

class Performance(Base):
    """Performance table with clicks, conversions, and revenue"""
    __tablename__ = "performance"
    
    id = Column(Integer, primary_key=True, index=True)
    impressions = Column(Integer, default=0)
    clicks = Column(Integer, default=0)
    conversions = Column(Integer, default=0)
    revenue = Column(Float, default=0.0)
    total_cost = Column(Float, default=0.0)
    net_profit = Column(Float, default=0.0)
    simulation_date = Column(DateTime, default=datetime.utcnow)
    
    # Calculated fields
    ctr = Column(Float, default=0.0)  # Click-through rate
    cvr = Column(Float, default=0.0)  # Conversion rate
    roi = Column(Float, default=0.0)  # Return on investment
    
    # Foreign keys
    campaign_id = Column(Integer, ForeignKey("campaigns.id"))
    ad_id = Column(Integer, ForeignKey("ads.id"))
    
    # Relationships
    campaign = relationship("Campaign", back_populates="performances")
    ad = relationship("Ad", back_populates="performances")

# Create all tables
def create_tables():
    """Create all database tables"""
    Base.metadata.create_all(bind=engine)

# Database dependency
def get_db():
    """Get database session"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

if __name__ == "__main__":
    create_tables()
    print("✅ Complete database tables created successfully!")
