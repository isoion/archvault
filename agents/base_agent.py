from abc import ABC, abstractmethod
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
