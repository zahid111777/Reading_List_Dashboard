from pydantic import BaseModel
from typing import Optional, List, Dict


class MoodRecommendRequest(BaseModel):
    mood: str


class RecommendationItem(BaseModel):
    title: str
    author: str
    description: str
    reason: str


class RecommendationResponse(BaseModel):
    mood: str
    recommendations: List[RecommendationItem]


class WrappedRequest(BaseModel):
    year: int


class WrappedResponse(BaseModel):
    year: int
    stats: Dict
    narrative: str


class QARequest(BaseModel):
    question: str


class QAResponse(BaseModel):
    question: str
    answer: str


class ProviderStatusResponse(BaseModel):
    groq: bool
    openrouter: bool
    openai: bool
    gemini: bool
    active_provider: Optional[str] = None


class ProviderUpdateRequest(BaseModel):
    provider: str
    api_key: str


class ProviderTestRequest(BaseModel):
    provider: Optional[str] = None
