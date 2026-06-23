from pydantic import BaseModel
from typing import List, Optional, Dict, Any

class UploadResponse(BaseModel):
    id: str
    filename: str

class RankResult(BaseModel):
    id: str
    score: float
    metadata: Dict[str, Any]

class RankResponse(BaseModel):
    results: List[RankResult]
