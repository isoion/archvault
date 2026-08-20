from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks
from sqlalchemy.ext.asyncio import AsyncSession
from backend.database import get_db
from backend.models.episode import Episode
from agents.orchestrator import PipelineOrchestrator
from backend.api.websocket import manager
from pydantic import BaseModel
import json

router = APIRouter()
orchestrator = PipelineOrchestrator(websocket_manager=manager)

class PipelineRequest(BaseModel):
    topic: str
    format_type: str = "short_form"

async def run_pipeline_task(episode_id: int, topic: str, format_type: str, db: AsyncSession):
    try:
        # DB Update wrapper would go here
        result = await orchestrator.run_pipeline(topic, format_type, db, episode_id)
        # Update episode status to completed in a real app
    except Exception as e:
        print(f"Pipeline error for episode {episode_id}: {e}")

@router.post("/start")
async def start_pipeline(req: PipelineRequest, background_tasks: BackgroundTasks, db: AsyncSession = Depends(get_db)):
    new_ep = Episode(title=req.topic, topic=req.topic, format_type=req.format_type, status="processing")
    db.add(new_ep)
    await db.commit()
    await db.refresh(new_ep)
    
    background_tasks.add_task(run_pipeline_task, new_ep.id, req.topic, req.format_type, db)
    
    return {"message": "ArchVault 2.0 Pipeline started", "episode_id": new_ep.id, "format": req.format_type}
