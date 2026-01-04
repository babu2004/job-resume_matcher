from pydantic import BaseModel,Field
from typing import List

class MatchRequest(BaseModel):
    resume_text:str = Field(...,description="Raw resume text")
    job_text:str = Field(...,description="Raw job description")

class MatchResponse(BaseModel):
    match_score:float = Field(...,example=87.4)
    matching_skills: List[str] = Field(...,example=["nlp","python"])
    missing_skills:  List[str] = Field(...,examples=["Kubernetes"])