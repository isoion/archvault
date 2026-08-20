import asyncio
import logging
import json
from .agent1_chief_researcher import Agent1ChiefResearcher
from .agent2_fact_checker import Agent2FactChecker
from .agent3_narrative_architect import Agent3NarrativeArchitect
from .agent4_visual_director import Agent4VisualDirector
from .agent5_production_coordinator import Agent5ProductionCoordinator
from backend.models.episode import Episode, EpisodeStatus
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select

logger = logging.getLogger(__name__)

class PipelineOrchestrator:
    def __init__(self, websocket_manager=None):
        self.ws = websocket_manager
        
    async def _broadcast(self, episode_id, stage, status, message="", data=None):
        if self.ws:
            payload = {
                "type": "pipeline_update",
                "episode_id": episode_id,
                "stage": stage,
                "status": status,
                "message": message,
                "data": data
            }
            await self.ws.broadcast(payload)
        logger.info(f"[Episode {episode_id}] {stage} -> {status}: {message}")

    async def run_pipeline(self, topic: str, format_type: str, db: AsyncSession, episode_id: int):
        try:
            await self._broadcast(episode_id, "pipeline", "started", f"Starting {format_type} for: {topic}")
            
            # 1. Research
            await self._broadcast(episode_id, "research", "started", "Chief Researcher gathering facts...")
            a1 = Agent1ChiefResearcher()
            research_data = await a1.run({"topic": topic, "format": format_type}, db, episode_id)
            await self._broadcast(episode_id, "research", "completed", "Research complete!", research_data)
            
            # 2. Fact Check
            await self._broadcast(episode_id, "fact_checking", "started", "Fact-Checker cross-verifying...")
            a2 = Agent2FactChecker()
            checked_data = await a2.run(research_data, db, episode_id)
            await self._broadcast(episode_id, "fact_checking", "completed", "Fact-check complete!", checked_data)
            
            # 3. Narrative Architecture
            await self._broadcast(episode_id, "script_writing", "started", "Narrative Architect drafting script...")
            a3 = Agent3NarrativeArchitect()
            script_data = await a3.run(checked_data, db, episode_id)
            await self._broadcast(episode_id, "script_writing", "completed", "Script writing complete!", script_data)
            
            # 4. Visual Direction
            await self._broadcast(episode_id, "visual_direction", "started", "Visual Director designing 3D cuts...")
            a4 = Agent4VisualDirector()
            visual_data = await a4.run(script_data, db, episode_id)
            await self._broadcast(episode_id, "visual_direction", "completed", "Visual direction complete!", visual_data)
            
            # 5. Production Coordination
            await self._broadcast(episode_id, "production", "started", "Production Coordinator calculating timing...")
            a5 = Agent5ProductionCoordinator()
            final_data = await a5.run(visual_data, db, episode_id)
            await self._broadcast(episode_id, "production", "completed", "Production complete!", final_data)
            
            # Update Episode in DB
            result = await db.execute(select(Episode).filter(Episode.id == episode_id))
            ep = result.scalars().first()
            if ep:
                ep.status = "completed"
                ep.research_data = json.dumps(research_data, ensure_ascii=False)
                ep.fact_check_data = json.dumps(checked_data, ensure_ascii=False)
                ep.script_data = json.dumps(script_data, ensure_ascii=False)
                ep.visual_data = json.dumps(visual_data, ensure_ascii=False)
                ep.production_data = json.dumps(final_data, ensure_ascii=False)
                ep.total_cost = sum([a1.cost, a2.cost, a3.cost, a4.cost, a5.cost])
                await db.commit()

            await self._broadcast(episode_id, "pipeline", "completed", "ArchVault 2.0 Pipeline Success", {
                "episode_id": episode_id,
                "research": research_data,
                "fact_check": checked_data,
                "script": script_data,
                "visuals": visual_data,
                "production": final_data
            })
            
            return {
                "episode_id": episode_id,
                "status": "success",
                "format": format_type
            }
            
        except Exception as e:
            logger.error(f"Pipeline failed: {str(e)}")
            await self._broadcast(episode_id, "pipeline", "failed", str(e))
            raise e
