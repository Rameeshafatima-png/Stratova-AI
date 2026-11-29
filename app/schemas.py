from pydantic import BaseModel, Field
from typing import Optional
class AnalyzeRequest(BaseModel):
    idea: str = Field(min_length=10,max_length=3000)
    industry: Optional[str] = Field(default="",max_length=120)
    target_market: Optional[str] = Field(default="",max_length=500)
    location: Optional[str] = Field(default="",max_length=120)
    budget: Optional[str] = Field(default="",max_length=100)
    founder_context: Optional[str] = Field(default="",max_length=500)
class ApprovalRequest(BaseModel):
    approved: bool=True
