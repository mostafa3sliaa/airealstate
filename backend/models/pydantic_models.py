from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

class LeadBase(BaseModel):
    lead_name: str
    intent: str
    property_type: Optional[str] = None
    location: Optional[str] = None
    budget_min: Optional[float] = None
    budget_max: Optional[float] = None
    urgency: Optional[str] = None
    score: int
    contact_link: Optional[str] = None
    notes: Optional[str] = None

class LeadResponse(LeadBase):
    id: int
    source_type: str
    source_id: int
    created_at: datetime

    class Config:
        from_attributes = True

class KeywordCreate(BaseModel):
    keyword: str
    enabled: bool = True

class KeywordResponse(KeywordCreate):
    id: int

    class Config:
        from_attributes = True

class ScrapeRequest(BaseModel):
    platform: str
    target_urls: Optional[List[str]] = None
    keywords: Optional[List[str]] = None

class StatsResponse(BaseModel):
    total_leads: int
    hot_leads: int
    buyers: int
    sellers: int
