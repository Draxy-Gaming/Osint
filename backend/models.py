from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel, Field

# Pydantic schemas for FastAPI
class Location(BaseModel):
    lat: float
    lon: float

class EventBase(BaseModel):
    source: str
    title: str
    body: Optional[str] = None
    url: str
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    categories: List[str] = []
    entities: List[str] = []
    location: Optional[Location] = None
    confidence: float = 1.0

class EventCreate(EventBase):
    pass

class Event(EventBase):
    id: str

    class Config:
        from_attributes = True