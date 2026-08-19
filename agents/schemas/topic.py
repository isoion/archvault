from pydantic import BaseModel, Field
from typing import List

class TopicBrief(BaseModel):
    title: str
    keywords: List[str]
    target_audience: str
    estimated_interest: int = Field(ge=0, le=100)
    category: str
