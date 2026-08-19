from fastapi import APIRouter, Depends, HTTPException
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
