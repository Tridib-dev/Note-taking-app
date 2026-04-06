from pydantic import BaseModel


class Note_create(BaseModel):
    title: str
    description: str
    priority: int
