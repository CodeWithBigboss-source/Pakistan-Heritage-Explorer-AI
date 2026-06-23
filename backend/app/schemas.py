"""
schemas.py
----------
Pydantic models define what JSON shape goes IN and OUT of our API.
SQLAlchemy models (models.py) define the DB table.
Pydantic models (this file) define the API contract.
They look similar but serve different jobs - this separation is intentional
and is standard FastAPI practice.
"""

from pydantic import BaseModel
from typing import List, Optional


class PlaceCard(BaseModel):
    """Shape returned for the home page grid - lightweight, no big text fields."""
    id: int
    name: str
    slug: str
    city: str
    description: str
    image_urls: List[str]

    class Config:
        from_attributes = True  # allows Pydantic to read directly from SQLAlchemy objects


class PlaceDetail(BaseModel):
    """Full shape returned for a single place page - everything."""
    id: int
    name: str
    slug: str
    city: str
    province: str
    description: str
    history: str
    year_built: Optional[str]
    latitude: float
    longitude: float
    image_urls: List[str]
    video_id: Optional[str]
    interesting_facts: List[str]

    class Config:
        from_attributes = True


class ExplainRequest(BaseModel):
    """Body shape for POST /api/explain"""
    place: str  # we'll accept the slug here, e.g. "mohenjo-daro"


class ExplainResponse(BaseModel):
    explanation: str


class AskRequest(BaseModel):
    """Body shape for POST /api/ask"""
    place: str   # slug, so we know which place's context to search
    question: str


class AskResponse(BaseModel):
    answer: str