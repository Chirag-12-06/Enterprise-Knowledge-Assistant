from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field, ConfigDict


class ConversationModel(BaseModel):

    model_config = ConfigDict(
        populate_by_name=True
    )

    id: Optional[str] = Field(
        default=None,
        alias="_id"
    )

    title: str = "New Chat"

    created_at: Optional[datetime] = None

    updated_at: Optional[datetime] = None
