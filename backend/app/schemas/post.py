from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class PostCreate(BaseModel):
    content: str = Field(..., min_length=1, max_length=500)

class PostRead(BaseModel):
    id: int
    content: str
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)

class PostUpdate(BaseModel):
    content: str = Field(..., min_length=1, max_length=500)