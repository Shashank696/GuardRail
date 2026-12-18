
from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class ThreadCreate(BaseModel):
    title: str = Field(..., min_length=3, max_length=150)
    author: str = Field(..., min_length=2, max_length=50)


class CommentCreate(BaseModel):
    author: str = Field(..., min_length=2, max_length=50)
    text: str = Field(..., min_length=1, max_length=2000)


class ThreadResponse(BaseModel):
    id: str
    title: str
    author: str
    created_at: datetime


class CommentResponse(BaseModel):
    id: str
    thread_id: str
    author: str
    sanitized_text: str
    status: str
    created_at: datetime


class ModerationDecision(BaseModel):
    decision: str = Field(..., pattern="^(PUBLISHED|BLOCKED)$")
    reason: Optional[str] = None
