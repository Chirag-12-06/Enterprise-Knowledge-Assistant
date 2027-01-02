from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field, ConfigDict


class DocumentModel(BaseModel):

    model_config = ConfigDict(
        populate_by_name=True
    )

    id: Optional[str] = Field(
        default=None,
        alias="_id"
    )

    title: str

    original_file_name: str = Field(
        alias="originalFileName"
    )

    file_hash: str = Field(
        alias="fileHash"
    )

    knowledge_base_id: Optional[str] = Field(
        default=None,
        alias="knowledgeBaseId"
    )

    uploaded_by: str = Field(
        default="system",
        alias="uploadedBy"
    )

    chunk_count: int = Field(
        default=0,
        alias="chunkCount"
    )

    created_at: Optional[datetime] = Field(
        default=None,
        alias="createdAt"
    )

    updated_at: Optional[datetime] = Field(
        default=None,
        alias="updatedAt"
    )