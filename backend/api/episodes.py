from fastapi import APIRouter, Depends, HTTPException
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
