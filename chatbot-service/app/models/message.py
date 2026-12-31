from datetime import datetime
from typing import Literal, Optional

from pydantic import BaseModel, Field, ConfigDict


class MessageSource(BaseModel):

    document: str

    chunk: int

    score: float


class RetrievedChunk(BaseModel):

    document: str

    chunk: int

    score: float

    text: str


class MessageModel(BaseModel):

    model_config = ConfigDict(
        populate_by_name=True
    )

    id: Optional[str] = Field(
        default=None,
        alias="_id"
    )

    conversation_id: str

    role: Literal["user", "assistant"]

    content: str

    sources: list[MessageSource] = Field(
        default_factory=list
    )

    retrieved_chunks: list[RetrievedChunk] = Field(
        default_factory=list
    )

    created_at: Optional[datetime] = None

    updated_at: Optional[datetime] = None
