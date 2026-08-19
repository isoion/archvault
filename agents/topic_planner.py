from .base_agent import BaseAgent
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
