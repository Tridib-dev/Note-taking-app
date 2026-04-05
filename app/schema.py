from pydantic import BaseModel, Field
from datetime import datetime
import uuid


class Note(BaseModel):
    id: uuid.UUID = Field(default_factory=uuid.uuid4)
    title: str | None
    description: str | None
    priority: int | None
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime | None = None


class Note_create(BaseModel):
    title: str
    description: str
    priority: int
