from sqlalchemy import Column, Integer, String, Enum, DateTime, Float
from sqlalchemy.sql import func
from backend.database import Base
import enum

class EpisodeStatus(enum.Enum):
    TOPIC_SELECTED = "TOPIC_SELECTED"
    RESEARCHING = "RESEARCHING"
    SCRIPT_DRAFTING = "SCRIPT_DRAFTING"
    FACT_CHECKING = "FACT_CHECKING"
    SCRIPT_REVISION = "SCRIPT_REVISION"
    SCRIPT_APPROVED = "SCRIPT_APPROVED"
    PRODUCING_VIDEO = "PRODUCING_VIDEO"
    PRODUCING_AUDIO = "PRODUCING_AUDIO"
    ASSEMBLING = "ASSEMBLING"
    REVIEW = "REVIEW"
    UPLOADING = "UPLOADING"
    PUBLISHED = "PUBLISHED"
    FAILED = "FAILED"

class Episode(Base):
    __tablename__ = "episodes"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    topic = Column(String)
    language = Column(String, default="en")
    status = Column(Enum(EpisodeStatus), default=EpisodeStatus.TOPIC_SELECTED)
    
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    youtube_url = Column(String, nullable=True)
    youtube_id = Column(String, nullable=True, index=True)
    
    cost_total = Column(Float, default=0.0)
    duration_sec = Column(Float, default=0.0)
    views = Column(Integer, default=0)
    ctr = Column(Float, default=0.0)
    avg_watch_time = Column(Float, default=0.0)
