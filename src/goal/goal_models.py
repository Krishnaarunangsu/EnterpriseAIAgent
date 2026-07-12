from dataclasses import dataclass, field
from pydantic import BaseModel, Field
from typing import List

@dataclass
class Goal:
    user_request: str
    business_goal:str
    intent:str
    department:str
    priority:str
    entities: List[str] = field(default_factory=list)
    required_tools: List[str] = field(default_factory=list)
    confidence: float =0.0
