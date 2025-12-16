from pydantic import BaseModel
from typing import List

class ModelInput(BaseModel):
    reply_text: str
    reply_time_sec: int
    message_count: int

class ModelOutput(BaseModel):
    category: str
    confidence: float
    reasons: List[str]
