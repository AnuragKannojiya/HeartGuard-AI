from typing import Any

from pydantic import BaseModel, Field


class ChatSessionCreate(BaseModel):
    title: str = Field(default="Heart health chat", max_length=255)


class ChatSessionRead(BaseModel):
    id: int
    title: str
    created_at: Any

    model_config = {"from_attributes": True}


class ChatMessageCreate(BaseModel):
    content: str = Field(..., min_length=1, max_length=4000)


class ChatMessageRead(BaseModel):
    id: int
    role: str
    content: str
    safety_label: str
    created_at: Any

    model_config = {"from_attributes": True}


class ChatResponse(BaseModel):
    message: ChatMessageRead
    escalated: bool = False

