from fastapi import APIRouter, Depends, HTTPException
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
