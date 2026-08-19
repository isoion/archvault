from .base_agent import BaseAgent

class VideoEditorAgent(BaseAgent):
    def __init__(self):
        super().__init__("VideoEditor")
        
    async def execute(self, input_data: dict) -> dict:
        self.cost += 0.0
        return {"output_video_path": "/outputs/final_video.mp4"}
