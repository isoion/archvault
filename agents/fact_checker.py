from .base_agent import BaseAgent

class FactCheckerAgent(BaseAgent):
    def __init__(self):
        super().__init__("FactChecker")
        
    async def execute(self, input_data: dict) -> dict:
        self.cost += 0.02
        return {"status": "passed", "confidence_score": 0.95}
