from .base_agent import BaseAgent
from sqlalchemy.ext.asyncio import AsyncSession
import os
import json

class Agent5ProductionCoordinator(BaseAgent):
    def __init__(self):
        super().__init__(name="ProductionCoordinator")
        self.cost = 0.05
        with open(os.path.join(os.path.dirname(__file__), "prompts", "agent5_production.md"), "r", encoding="utf-8") as f:
            self.system_prompt = f.read()

    async def run(self, input_data: dict, db: AsyncSession, episode_id: int) -> dict:
        user_msg = json.dumps(input_data, ensure_ascii=False)
        result_text = await self.call_llm(self.system_prompt, user_msg)
        
        try:
            parsed_data = json.loads(result_text)
            return parsed_data
        except json.JSONDecodeError:
            # Fallback if not strict JSON
            return {"raw_text": result_text}
