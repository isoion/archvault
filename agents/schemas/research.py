from pydantic import BaseModel
from typing import List

class Fact(BaseModel):
    claim: str
    confidence: float

class TimelineEvent(BaseModel):
    year: str
    event: str

class Source(BaseModel):
    url: str
    title: str
    reliability: float

class ResearchDocument(BaseModel):
    topic: str
    facts: List[Fact]
    timeline: List[TimelineEvent]
    sources: List[Source]
    key_figures: List[str]
    statistics: List[str]
