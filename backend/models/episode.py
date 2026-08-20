from sqlalchemy import Column, Integer, String, Text, DateTime, Float
from sqlalchemy.sql import func
from backend.database import Base
import enum

class EpisodeStatus(str, enum.Enum):
    PENDING = "pending"
    PROCESSING = "processing"
    COMPLETED = "completed"
    FAILED = "failed"

class Episode(Base):
    __tablename__ = "episodes"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    topic = Column(String, nullable=False)
    format_type = Column(String, default="short_form") # short_form or long_form
    status = Column(String, default="pending") 
    
    # Storage for 5-Agent outputs
    research_data = Column(Text, nullable=True)
    fact_check_data = Column(Text, nullable=True)
    script_data = Column(Text, nullable=True)
    visual_data = Column(Text, nullable=True)
    production_data = Column(Text, nullable=True)
    
    youtube_url = Column(String, nullable=True)
    total_cost = Column(Float, default=0.0)
    cost_total = Column(Float, default=0.0)
    views = Column(Integer, default=0)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
