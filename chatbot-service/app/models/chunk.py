from datetime import datetime
from typing import Optional

from pydantic import (
    BaseModel,
    Field,
    ConfigDict,
    field_validator
)


class ChunkMetadata(BaseModel):

    model_config = ConfigDict(
        populate_by_name=True
    )

    page: Optional[int] = None


class ChunkModel(BaseModel):

    model_config = ConfigDict(
        populate_by_name=True
    )

    id: Optional[str] = Field(
        default=None,
        alias="_id"
    )

    document_id: str = Field(
        alias="documentId"
    )

    chunk_index: int = Field(
        alias="chunkIndex"
    )

    text: str

    embedding: list[float]

    metadata: ChunkMetadata = Field(
        default_factory=ChunkMetadata
    )

    created_at: Optional[datetime] = Field(
        default=None,
        alias="createdAt"
    )

    updated_at: Optional[datetime] = Field(
        default=None,
        alias="updatedAt"
    )

    @field_validator("embedding")
    @classmethod
    def validate_embedding(cls, value):

        if len(value) != 384:
            raise ValueError(
                f"Embedding must contain exactly 384 dimensions, got {len(value)}"
            )

        return value