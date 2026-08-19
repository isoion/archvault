from .base_agent import BaseAgent
from .schemas.research import ResearchDocument, Fact, TimelineEvent, Source

class ResearcherAgent(BaseAgent):
    def __init__(self):
        super().__init__("Researcher")
        
    async def execute(self, input_data: dict) -> dict:
        doc = ResearchDocument(
            topic=input_data.get("title", "Unknown"),
            facts=[Fact(claim="Plato mentioned Atlantis", confidence=0.99)],
            timeline=[TimelineEvent(year="360 BC", event="Plato writes Timaeus")],
            sources=[Source(url="http://example.com", title="Atlantis Myth", reliability=0.8)],
            key_figures=["Plato"],
            statistics=["Mentioned in 2 dialogues"]
        )
        self.cost += 0.05
        return doc.model_dump()
