"""
models.py
---------
Defines the database table structure using SQLAlchemy's ORM.

Each class here = one table. Each class attribute = one column.
This matches the schema from the original spec, with two changes:
  1. `interesting_facts` is stored as a JSON-encoded string (SQLite has no
     native array/list type like Postgres does).
  2. We don't need an `audio_url` column to persist permanently - narration
     is generated on-demand and served as a temp file (Phase 6 explains why).
"""

from sqlalchemy import Column, Integer, String, Float, Text
from app.database import Base


class HistoricalPlace(Base):
    __tablename__ = "historical_places"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    slug = Column(String, unique=True, index=True, nullable=False)  # used in URL: /place/mohenjo-daro
    city = Column(String, nullable=False)
    province = Column(String, nullable=False)
    description = Column(Text, nullable=False)        # short card description
    history = Column(Text, nullable=False)             # long-form history section
    year_built = Column(String, nullable=True)          # text because some are "~2500 BCE" not a clean int
    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)
    image_urls = Column(Text, nullable=False)           # JSON-encoded list of 3 image paths
    video_id = Column(String, nullable=True)            # YouTube video ID only (not full URL)
    interesting_facts = Column(Text, nullable=False)    # JSON-encoded list of fact strings