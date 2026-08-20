import asyncio
import logging
from .agent1_chief_researcher import Agent1ChiefResearcher
from .agent2_fact_checker import Agent2FactChecker
from .agent3_narrative_architect import Agent3NarrativeArchitect
from .agent4_visual_director import Agent4VisualDirector
from .agent5_production_coordinator import Agent5ProductionCoordinator
from backend.models.episode import Episode, EpisodeStatus
from sqlalchemy.ext.asyncio import AsyncSession

logger = logging.getLogger(__name__)

class PipelineOrchestrator:
    def __init__(self, websocket_manager=None):
        self.ws = websocket_manager
        self.db = None
        
    async def _broadcast(self, episode_id, stage, status, message=""):
        if self.ws:
            await self.ws.broadcast({
                "type": "pipeline_update",
                "episode_id": episode_id,
                "stage": stage,
                "status": status,
                "message": message
            })
        logger.info(f"[Episode {episode_id}] {stage} -> {status}: {message}")

    async def run_pipeline(self, topic: str, format_type: str, db: AsyncSession, episode_id: int):
        self.db = db
        try:
            await self._broadcast(episode_id, "pipeline", "started", f"Format: {format_type}")
            
            # 1. Research
            await self._broadcast(episode_id, "research", "started")
            a1 = Agent1ChiefResearcher()
            research_data = await a1.run({"topic": topic, "format": format_type}, db, episode_id)
            await self._broadcast(episode_id, "research", "completed")
            
            # 2. Fact Check
            await self._broadcast(episode_id, "fact_checking", "started")
            a2 = Agent2FactChecker()
            checked_data = await a2.run(research_data, db, episode_id)
            await self._broadcast(episode_id, "fact_checking", "completed")
            
            # 3. Narrative Architecture
            await self._broadcast(episode_id, "script_writing", "started")
            a3 = Agent3NarrativeArchitect()
            script_data = await a3.run(checked_data, db, episode_id)
            await self._broadcast(episode_id, "script_writing", "completed")
            
            # 4. Visual Direction
            await self._broadcast(episode_id, "visual_direction", "started")
            a4 = Agent4VisualDirector()
            visual_data = await a4.run(script_data, db, episode_id)
            await self._broadcast(episode_id, "visual_direction", "completed")
            
            # 5. Production Coordination
            await self._broadcast(episode_id, "production", "started")
            a5 = Agent5ProductionCoordinator()
            final_data = await a5.run(visual_data, db, episode_id)
            await self._broadcast(episode_id, "production", "completed")
            
            await self._broadcast(episode_id, "pipeline", "completed", "ArchVault 2.0 Pipeline Success")
            
            return {
                "episode_id": episode_id,
                "status": "success",
                "format": format_type,
                "total_cost": sum([a1.cost, a2.cost, a3.cost, a4.cost, a5.cost])
            }
            
        except Exception as e:
            logger.error(f"Pipeline failed: {str(e)}")
            await self._broadcast(episode_id, "pipeline", "failed", str(e))
            raise e
