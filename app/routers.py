from fastapi import (
    Depends,
    UploadFile,
    File,
    status,
    APIRouter,
)
import uuid
from app.schema import Note_create, Note_responseSchema
from sqlalchemy.orm import Session
from app.database import get_db
from users.controller import is_authenticated
from users.models import Usermodel
from app.controller import (
    get_notes,
    get_note_id,
    create_notes,
    del_note,
    update_notes,
    upload,
)

note_routers = APIRouter(prefix="/notes")


@note_routers.get(
    "/", response_model=Note_responseSchema, status_code=status.HTTP_200_OK
)
async def get_notesdb(
    db: Session = Depends(get_db), user: Usermodel = Depends(is_authenticated)
):
    return get_notes(db, user)


@note_routers.get(
    "/notes/{id}", response_model=Note_responseSchema, status_code=status.HTTP_200_OK
)
async def note_by_heads(
    id: uuid.UUID,
    db: Session = Depends(get_db),
    user: Usermodel = Depends(is_authenticated),
):
    return get_note_id(id, db, user)


@note_routers.post(
    "/notes", response_model=Note_responseSchema, status_code=status.HTTP_200_OK
)
async def create_note(
    new_note: Note_create,
    db: Session = Depends(get_db),
    user: Usermodel = Depends(is_authenticated),
):
    return create_notes(id, db, user)


@note_routers.delete(
    "/notes/{id}", response_model=Note_responseSchema, status_code=status.HTTP_200_OK
)
async def delete_note_by_id(
    id: uuid.UUID,
    db: Session = Depends(get_db),
    user: Usermodel = Depends(is_authenticated),
):
    return del_note(id, db, user)


@note_routers.put(
    "/note/{id}", response_model=Note_responseSchema, status_code=status.HTTP_200_OK
)
async def update_note(
    id: uuid.UUID,
    new_note: Note_create,
    db: Session = Depends(get_db),
    user: Usermodel = Depends(is_authenticated),
):
    return update_notes(id, new_note, db, user)


@note_routers.post(
    "/notes/{id}/upload",
    response_model=Note_responseSchema,
    status_code=status.HTTP_200_OK,
)
async def upload_image(
    id: uuid.UUID,
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    user: Usermodel = Depends(is_authenticated),
):
    return upload(id, file, db, user)
