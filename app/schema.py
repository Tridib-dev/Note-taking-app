from pydantic import BaseModel
import uuid


class Note_create(BaseModel):
    title: str
    description: str
    priority: int


class Note_responseSchema(BaseModel):
    id: uuid.UUID
    title: str
    description: str
    priority: int
    img_url: str | None = None
    video_url: str | None = None
    doc_url: str | None = None
    bookmark: bool | None = False
    mark_as_read: bool | None = False
