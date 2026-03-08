from pydantic import BaseModel, Field
from typing import Optional, Dict, List
from datetime import datetime

class AdRequest(BaseModel):
    product: str = Field(..., description="Product or service name")
    audience: str = Field(..., description="Target audience")
    budget: float = Field(..., gt=0, description="Ad budget")
    keywords: str = Field(..., description="Comma-separated keywords")
    estimated_clicks: Optional[int] = None

class AdResponse(BaseModel):
    ad_id: str
    generated: bool
    profit_score: float
    predicted_cpc: float
    conversion_probability: float
    estimated_roi: float
    ad_copy: Optional[Dict]
    requires_approval: bool = True
    timestamp: datetime

class ApprovalRequest(BaseModel):
    ad_id: str
    approved: bool
    feedback: Optional[str] = None

class PerformanceMetrics(BaseModel):
    revenue: float
    spend: float
    roi: float
    clicks: int
    conversions: int
    cpc: float

class DashboardData(BaseModel):
    historical_stats: Dict
    recent_campaigns: List[Dict]
    performance_chart: List[Dict]
    accuracy_score: float
    ai_metrics: Optional[Dict] = None
