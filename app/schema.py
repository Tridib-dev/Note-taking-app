from pydantic import BaseModel


class Note_create(BaseModel):
    title: str
    description: str
    priority: int


class Note_responseSchema(BaseModel):
    title: str
    description: str
    priority: int
    img_url: str | None = None
    video_url: str | None = None
    doc_url: str | None = None
