from typing import Optional

from pydantic import BaseModel, Field, ConfigDict, field_validator


class ChunkMetadata(BaseModel):
    page: Optional[int] = None


class ChunkModel(BaseModel):

    model_config = ConfigDict(
        populate_by_name=True
    )

    id: Optional[str] = Field(
        default=None,
        alias="_id"
    )

    document_id: str

    chunk_index: int

    text: str

    embedding: list[float]

    metadata: ChunkMetadata = Field(
        default_factory=ChunkMetadata
    )

    @field_validator("embedding")
    @classmethod
    def validate_embedding(cls, value):

        if len(value) != 384:
            raise ValueError(
                f"Embedding must contain exactly 384 dimensions, got {len(value)}"
            )

        return value
