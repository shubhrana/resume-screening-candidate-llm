from typing import List
from pydantic import BaseModel, Field

class MatchRequest(BaseModel):
    job_description: str = Field(..., min_length=20)
    top_k: int = Field(default=5, ge=1, le=20)

class CandidateMatch(BaseModel):
    candidate_id: str
    filename: str
    score: float
    matched_skills: List[str]
    summary: str
    resume_text: str

class MatchResponse(BaseModel):
    matches: List[CandidateMatch]

class QueryRequest(BaseModel):
    question: str = Field(..., min_length=5)
    top_k: int = Field(default=3, ge=1, le=10)
