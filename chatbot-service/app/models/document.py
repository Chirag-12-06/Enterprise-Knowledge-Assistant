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

    original_file_name: str

    file_hash: str

    knowledge_base_id: Optional[str] = None

    uploaded_by: str = "system"

    chunk_count: int = 0

    created_at: Optional[datetime] = None

    updated_at: Optional[datetime] = None
