from .base_agent import BaseAgent
from .schemas.script import Script, Segment

class ScriptWriterAgent(BaseAgent):
    def __init__(self):
        super().__init__("ScriptWriter")
        
    async def execute(self, input_data: dict) -> dict:
        script = Script(
            segments=[
                Segment(
                    id="seg_01",
                    order=1,
                    duration_sec=15,
                    narration="Welcome to the mystery of Atlantis.",
                    narration_tone="Mysterious",
                    visual_description="Dark ocean waves crashing",
                    visual_style="Cinematic, 4k",
                    transition="Fade in"
                )
            ]
        )
        self.cost += 0.1
        return script.model_dump()
