from .base_agent import BaseAgent

class YouTubeUploaderAgent(BaseAgent):
    def __init__(self):
        super().__init__("YouTubeUploader")
        
    async def execute(self, input_data: dict) -> dict:
        self.cost += 0.0
        return {"youtube_url": "https://youtube.com/watch?v=12345", "youtube_id": "12345"}
