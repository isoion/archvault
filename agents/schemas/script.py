from pydantic import BaseModel
from typing import List

class Segment(BaseModel):
    id: str
    order: int
    duration_sec: int
    narration: str
    narration_tone: str
    visual_description: str
    visual_style: str
    transition: str

class Script(BaseModel):
    segments: List[Segment]
