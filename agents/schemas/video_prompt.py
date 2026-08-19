from pydantic import BaseModel

class VideoPrompt(BaseModel):
    segment_id: str
    model: str
    prompt: str
    negative_prompt: str
    duration: int
    aspect_ratio: str
    resolution: str
    camera_motion: str
