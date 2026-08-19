import os

base_dir = r"c:\Users\KOICA\OneDrive\문서\antigravity\project 0"
files = {
    "backend/requirements.txt": """fastapi==0.109.2
uvicorn==0.27.1
sqlalchemy==2.0.25
asyncpg==0.29.0
alembic==1.13.1
pydantic==2.6.1
pydantic-settings==2.1.0
python-dotenv==1.0.1
websockets==12.0
moviepy==1.0.3
google-generativeai==0.3.2
google-api-python-client==2.116.0
elevenlabs==0.3.0
celery==5.3.6
redis==5.0.1
""",
    "backend/config.py": """from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Optional

class Settings(BaseSettings):
    DATABASE_URL: str = "sqlite+aiosqlite:///./archvault.db"
    REDIS_URL: str = "redis://localhost:6379/0"
    
    GEMINI_API_KEY: str = ""
    ELEVENLABS_API_KEY: str = ""
    VEO_API_KEY: str = ""
    KLING_API_KEY: str = ""
    
    YOUTUBE_CLIENT_ID: str = ""
    YOUTUBE_CLIENT_SECRET: str = ""
    
    OUTPUT_DIR: str = "./outputs"
    LOG_LEVEL: str = "INFO"

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

settings = Settings()
""",
    "backend/database.py": """from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from sqlalchemy.orm import declarative_base
from backend.config import settings

engine = create_async_engine(settings.DATABASE_URL, echo=False)
AsyncSessionLocal = async_sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)
Base = declarative_base()

async def get_db():
    async with AsyncSessionLocal() as session:
        yield session
""",
    "backend/models/__init__.py": """from .episode import Episode
from .agent_log import AgentLog
from .performance import Performance
""",
    "backend/models/episode.py": """from sqlalchemy import Column, Integer, String, Enum, DateTime, Float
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
""",
    "backend/models/agent_log.py": """from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Enum, Text
from sqlalchemy.sql import func
from backend.database import Base
import enum

class AgentStatus(enum.Enum):
    IDLE = "IDLE"
    WORKING = "WORKING"
    COMPLETED = "COMPLETED"
    ERROR = "ERROR"

class AgentLog(Base):
    __tablename__ = "agent_logs"

    id = Column(Integer, primary_key=True, index=True)
    episode_id = Column(Integer, ForeignKey("episodes.id"))
    agent_name = Column(String, index=True)
    status = Column(Enum(AgentStatus), default=AgentStatus.IDLE)
    
    started_at = Column(DateTime(timezone=True), server_default=func.now())
    completed_at = Column(DateTime(timezone=True), nullable=True)
    duration_sec = Column(Float, default=0.0)
    
    input_summary = Column(Text, nullable=True)
    output_summary = Column(Text, nullable=True)
    error_message = Column(Text, nullable=True)
    cost = Column(Float, default=0.0)
""",
    "backend/models/performance.py": """from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Date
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
""",
    "backend/api/websocket.py": """from fastapi import WebSocket
from typing import List
import json

class ConnectionManager:
    def __init__(self):
        self.active_connections: List[WebSocket] = []

    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.append(websocket)

    def disconnect(self, websocket: WebSocket):
        self.active_connections.remove(websocket)

    async def broadcast(self, message: dict):
        text_data = json.dumps(message)
        for connection in self.active_connections:
            await connection.send_text(text_data)

manager = ConnectionManager()
""",
    "backend/api/episodes.py": """from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from backend.database import get_db
from backend.models.episode import Episode, EpisodeStatus
from pydantic import BaseModel
from typing import List, Optional

router = APIRouter(prefix="/episodes", tags=["episodes"])

class EpisodeCreate(BaseModel):
    title: str
    topic: str
    language: Optional[str] = "en"

class EpisodeResponse(BaseModel):
    id: int
    title: str
    topic: str
    status: EpisodeStatus

    class Config:
        from_attributes = True

@router.get("/", response_model=List[EpisodeResponse])
async def get_episodes(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Episode))
    return result.scalars().all()

@router.get("/{id}", response_model=EpisodeResponse)
async def get_episode(id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Episode).filter(Episode.id == id))
    episode = result.scalar_one_or_none()
    if not episode:
        raise HTTPException(status_code=404, detail="Episode not found")
    return episode

@router.post("/", response_model=EpisodeResponse)
async def create_episode(episode: EpisodeCreate, db: AsyncSession = Depends(get_db)):
    db_episode = Episode(title=episode.title, topic=episode.topic, language=episode.language)
    db.add(db_episode)
    await db.commit()
    await db.refresh(db_episode)
    return db_episode

@router.put("/{id}", response_model=EpisodeResponse)
async def update_episode(id: int, episode_data: dict, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Episode).filter(Episode.id == id))
    episode = result.scalar_one_or_none()
    if not episode:
        raise HTTPException(status_code=404, detail="Episode not found")
    
    for key, value in episode_data.items():
        setattr(episode, key, value)
        
    await db.commit()
    await db.refresh(episode)
    return episode

@router.delete("/{id}")
async def delete_episode(id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Episode).filter(Episode.id == id))
    episode = result.scalar_one_or_none()
    if not episode:
        raise HTTPException(status_code=404, detail="Episode not found")
    await db.delete(episode)
    await db.commit()
    return {"message": "Deleted successfully"}
""",
    "backend/api/pipeline.py": """from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from backend.database import get_db
from backend.models.episode import Episode, EpisodeStatus
from backend.api.websocket import manager

router = APIRouter(prefix="/pipeline", tags=["pipeline"])

@router.post("/start")
async def start_pipeline(episode_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Episode).filter(Episode.id == episode_id))
    episode = result.scalar_one_or_none()
    if not episode:
        raise HTTPException(status_code=404, detail="Episode not found")
    
    episode.status = EpisodeStatus.RESEARCHING
    await db.commit()
    await manager.broadcast({"event": "pipeline_started", "episode_id": episode_id})
    return {"message": "Pipeline started"}

@router.get("/status")
async def pipeline_status(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Episode).filter(Episode.status != EpisodeStatus.PUBLISHED))
    active = result.scalars().all()
    return {"active_pipelines": len(active), "episodes": [{"id": e.id, "status": e.status} for e in active]}

@router.post("/cancel/{episode_id}")
async def cancel_pipeline(episode_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Episode).filter(Episode.id == episode_id))
    episode = result.scalar_one_or_none()
    if not episode:
        raise HTTPException(status_code=404, detail="Episode not found")
    
    episode.status = EpisodeStatus.FAILED
    await db.commit()
    await manager.broadcast({"event": "pipeline_cancelled", "episode_id": episode_id})
    return {"message": "Pipeline cancelled"}
""",
    "backend/api/analytics.py": """from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from backend.database import get_db
from backend.models.performance import Performance
from backend.models.episode import Episode
from sqlalchemy.sql import func

router = APIRouter(prefix="/analytics", tags=["analytics"])

@router.get("/overview")
async def get_overview(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(func.sum(Episode.views).label("total_views"), func.sum(Episode.cost_total).label("total_cost")))
    row = result.first()
    return {
        "total_views": row.total_views or 0,
        "total_cost": row.total_cost or 0.0
    }

@router.get("/performance/{episode_id}")
async def get_performance(episode_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Performance).filter(Performance.episode_id == episode_id))
    return result.scalars().all()

@router.get("/costs")
async def get_costs(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Episode.id, Episode.title, Episode.cost_total))
    return [{"episode_id": row.id, "title": row.title, "cost": row.cost_total} for row in result.all()]
""",
    "backend/main.py": """from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from backend.database import engine, Base
from backend.api import episodes, pipeline, analytics
from backend.api.websocket import manager

@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    await engine.dispose()

app = FastAPI(title="ArchVault API", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(episodes.router)
app.include_router(pipeline.router)
app.include_router(analytics.router)

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await manager.connect(websocket)
    try:
        while True:
            data = await websocket.receive_text()
            await manager.broadcast({"message": f"Echo: {data}"})
    except WebSocketDisconnect:
        manager.disconnect(websocket)
""",
    "agents/__init__.py": """# Agents package
""",
    "agents/schemas/__init__.py": """# Schemas package
""",
    "agents/schemas/topic.py": """from pydantic import BaseModel, Field
from typing import List

class TopicBrief(BaseModel):
    title: str
    keywords: List[str]
    target_audience: str
    estimated_interest: int = Field(ge=0, le=100)
    category: str
""",
    "agents/schemas/research.py": """from pydantic import BaseModel
from typing import List

class Fact(BaseModel):
    claim: str
    confidence: float

class TimelineEvent(BaseModel):
    year: str
    event: str

class Source(BaseModel):
    url: str
    title: str
    reliability: float

class ResearchDocument(BaseModel):
    topic: str
    facts: List[Fact]
    timeline: List[TimelineEvent]
    sources: List[Source]
    key_figures: List[str]
    statistics: List[str]
""",
    "agents/schemas/script.py": """from pydantic import BaseModel
from typing import List

class Segment(BaseModel):
    id: str
    order: int
    duration_sec: int
    narration: str
    narration_tone: str
    visual_description: str
    visual_style: str
    transition: str

class Script(BaseModel):
    segments: List[Segment]
""",
    "agents/schemas/video_prompt.py": """from pydantic import BaseModel

class VideoPrompt(BaseModel):
    segment_id: str
    model: str
    prompt: str
    negative_prompt: str
    duration: int
    aspect_ratio: str
    resolution: str
    camera_motion: str
""",
    "agents/schemas/audio.py": """from pydantic import BaseModel

class AudioOutput(BaseModel):
    segment_id: str
    audio_file_path: str
    duration_sec: float
    voice_profile: str
    background_music_path: str
""",
    "agents/base_agent.py": """from abc import ABC, abstractmethod
import time
import logging
from sqlalchemy.ext.asyncio import AsyncSession
from backend.models.agent_log import AgentLog, AgentStatus

logger = logging.getLogger(__name__)

class BaseAgent(ABC):
    def __init__(self, name: str):
        self.name = name
        self.cost = 0.0

    async def run(self, input_data: dict, db: AsyncSession, episode_id: int) -> dict:
        log_entry = AgentLog(
            episode_id=episode_id,
            agent_name=self.name,
            status=AgentStatus.WORKING,
            input_summary=str(input_data)[:500]
        )
        db.add(log_entry)
        await db.commit()
        await db.refresh(log_entry)
        
        start_time = time.time()
        try:
            output_data = await self.execute(input_data)
            log_entry.status = AgentStatus.COMPLETED
            log_entry.output_summary = str(output_data)[:500]
        except Exception as e:
            logger.error(f"Error in {self.name}: {e}")
            log_entry.status = AgentStatus.ERROR
            log_entry.error_message = str(e)
            output_data = {"error": str(e)}
        finally:
            log_entry.duration_sec = time.time() - start_time
            log_entry.cost = self.cost
            await db.commit()
            
        return output_data

    @abstractmethod
    async def execute(self, input_data: dict) -> dict:
        pass
""",
    "agents/orchestrator.py": """from backend.database import get_db
from backend.api.websocket import manager
from .topic_planner import TopicPlannerAgent
from .researcher import ResearcherAgent
from .script_writer import ScriptWriterAgent
from sqlalchemy.ext.asyncio import AsyncSession
import asyncio

class Orchestrator:
    def __init__(self, db: AsyncSession):
        self.db = db
        
    async def run_pipeline(self, episode_id: int):
        await manager.broadcast({"event": "pipeline_update", "episode_id": episode_id, "status": "Started"})
        
        planner = TopicPlannerAgent()
        topic_brief = await planner.run({"niche": "History"}, self.db, episode_id)
        
        researcher = ResearcherAgent()
        research_doc = await researcher.run(topic_brief, self.db, episode_id)
        
        writer = ScriptWriterAgent()
        script = await writer.run(research_doc, self.db, episode_id)
        
        await manager.broadcast({"event": "pipeline_update", "episode_id": episode_id, "status": "Completed"})
        return script
""",
    "agents/topic_planner.py": """from .base_agent import BaseAgent
from .schemas.topic import TopicBrief

class TopicPlannerAgent(BaseAgent):
    def __init__(self):
        super().__init__("TopicPlanner")
        
    async def execute(self, input_data: dict) -> dict:
        brief = TopicBrief(
            title="The Lost City of Atlantis",
            keywords=["Atlantis", "History", "Mystery"],
            target_audience="History buffs",
            estimated_interest=85,
            category="History"
        )
        self.cost += 0.01
        return brief.model_dump()
""",
    "agents/researcher.py": """from .base_agent import BaseAgent
from .schemas.research import ResearchDocument, Fact, TimelineEvent, Source

class ResearcherAgent(BaseAgent):
    def __init__(self):
        super().__init__("Researcher")
        
    async def execute(self, input_data: dict) -> dict:
        doc = ResearchDocument(
            topic=input_data.get("title", "Unknown"),
            facts=[Fact(claim="Plato mentioned Atlantis", confidence=0.99)],
            timeline=[TimelineEvent(year="360 BC", event="Plato writes Timaeus")],
            sources=[Source(url="http://example.com", title="Atlantis Myth", reliability=0.8)],
            key_figures=["Plato"],
            statistics=["Mentioned in 2 dialogues"]
        )
        self.cost += 0.05
        return doc.model_dump()
""",
    "agents/script_writer.py": """from .base_agent import BaseAgent
from .schemas.script import Script, Segment

class ScriptWriterAgent(BaseAgent):
    def __init__(self):
        super().__init__("ScriptWriter")
        
    async def execute(self, input_data: dict) -> dict:
        script = Script(
            segments=[
                Segment(
                    id="seg_01",
                    order=1,
                    duration_sec=15,
                    narration="Welcome to the mystery of Atlantis.",
                    narration_tone="Mysterious",
                    visual_description="Dark ocean waves crashing",
                    visual_style="Cinematic, 4k",
                    transition="Fade in"
                )
            ]
        )
        self.cost += 0.1
        return script.model_dump()
""",
    "agents/fact_checker.py": """from .base_agent import BaseAgent

class FactCheckerAgent(BaseAgent):
    def __init__(self):
        super().__init__("FactChecker")
        
    async def execute(self, input_data: dict) -> dict:
        self.cost += 0.02
        return {"status": "passed", "confidence_score": 0.95}
""",
    "agents/video_prompt_designer.py": """from .base_agent import BaseAgent
from .schemas.video_prompt import VideoPrompt

class VideoPromptDesignerAgent(BaseAgent):
    def __init__(self):
        super().__init__("VideoPromptDesigner")
        
    async def execute(self, input_data: dict) -> dict:
        prompt = VideoPrompt(
            segment_id="seg_01",
            model="Veo 3.1",
            prompt="Dark ocean waves crashing under a stormy sky",
            negative_prompt="cartoon, low quality",
            duration=5,
            aspect_ratio="16:9",
            resolution="1080p",
            camera_motion="Slow pan right"
        )
        self.cost += 0.01
        return prompt.model_dump()
""",
    "agents/voice_audio_agent.py": """from .base_agent import BaseAgent
from .schemas.audio import AudioOutput

class VoiceAudioAgent(BaseAgent):
    def __init__(self):
        super().__init__("VoiceAudio")
        
    async def execute(self, input_data: dict) -> dict:
        audio = AudioOutput(
            segment_id="seg_01",
            audio_file_path="/outputs/audio_01.mp3",
            duration_sec=15.0,
            voice_profile="Marcus",
            background_music_path="/outputs/bgm_01.mp3"
        )
        self.cost += 0.5
        return audio.model_dump()
""",
    "agents/video_editor.py": """from .base_agent import BaseAgent

class VideoEditorAgent(BaseAgent):
    def __init__(self):
        super().__init__("VideoEditor")
        
    async def execute(self, input_data: dict) -> dict:
        self.cost += 0.0
        return {"output_video_path": "/outputs/final_video.mp4"}
""",
    "agents/youtube_uploader.py": """from .base_agent import BaseAgent

class YouTubeUploaderAgent(BaseAgent):
    def __init__(self):
        super().__init__("YouTubeUploader")
        
    async def execute(self, input_data: dict) -> dict:
        self.cost += 0.0
        return {"youtube_url": "https://youtube.com/watch?v=12345", "youtube_id": "12345"}
"""
}

for path, content in files.items():
    full_path = os.path.join(base_dir, path)
    os.makedirs(os.path.dirname(full_path), exist_ok=True)
    with open(full_path, "w", encoding="utf-8") as f:
        f.write(content)

print("Backend and agents setup complete.")
