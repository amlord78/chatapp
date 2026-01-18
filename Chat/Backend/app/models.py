from pydantic import BaseModel
from typing import Dict, Any, Optional

class ChatRequest(BaseModel):
    message: str
    profile: Optional[Dict[str, Any]] = None

class ChatResponse(BaseModel):
    reply: str
