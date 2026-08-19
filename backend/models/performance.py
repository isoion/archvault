from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Date
from backend.database import Base

class Performance(Base):
    __tablename__ = "performance_metrics"

    id = Column(Integer, primary_key=True, index=True)
    episode_id = Column(Integer, ForeignKey("episodes.id"), index=True)
    date = Column(Date, index=True)
    
    views = Column(Integer, default=0)
    likes = Column(Integer, default=0)
    comments = Column(Integer, default=0)
    ctr = Column(Float, default=0.0)
    avg_watch_sec = Column(Float, default=0.0)
    subscribers_gained = Column(Integer, default=0)
