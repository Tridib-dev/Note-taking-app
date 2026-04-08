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
from users.helpers import is_authenticated
from users.models import Usermodel
from app.controller import (
    get_notes,
    get_note_id,
    create_notes,
    del_note,
    update_notes,
    upload,
    bookmark,
    mark_as_read,
)

note_routers = APIRouter(prefix="/notes")


@note_routers.get(
    "/", response_model=list[Note_responseSchema], status_code=status.HTTP_200_OK
)
async def get_notesdb(
    db: Session = Depends(get_db), user: Usermodel = Depends(is_authenticated)
):
    return get_notes(db, user)


@note_routers.get(
    "/{id}", response_model=Note_responseSchema, status_code=status.HTTP_200_OK
)
async def note_by_heads(
    id: uuid.UUID,
    db: Session = Depends(get_db),
    user: Usermodel = Depends(is_authenticated),
):
    return await get_note_id(id, db, user)


@note_routers.post(
    "/new", response_model=Note_responseSchema, status_code=status.HTTP_200_OK
)
async def create_note(
    new_note: Note_create,
    db: Session = Depends(get_db),
    user: Usermodel = Depends(is_authenticated),
):
    return await create_notes(new_note, db, user)


@note_routers.delete(
    "/delete/{id}", response_model=Note_responseSchema, status_code=status.HTTP_200_OK
)
async def delete_note_by_id(
    id: uuid.UUID,
    db: Session = Depends(get_db),
    user: Usermodel = Depends(is_authenticated),
):
    return await del_note(id, db, user)


@note_routers.put(
    "/update/{id}", response_model=Note_responseSchema, status_code=status.HTTP_200_OK
)
async def update_note(
    id: uuid.UUID,
    new_note: Note_create,
    db: Session = Depends(get_db),
    user: Usermodel = Depends(is_authenticated),
):
    return await update_notes(id, new_note, db, user)


@note_routers.post(
    "/upload/{id}",
    response_model=Note_responseSchema,
    status_code=status.HTTP_200_OK,
)
async def upload_image(
    id: uuid.UUID,
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    user: Usermodel = Depends(is_authenticated),
):
    return await upload(id, file, db, user)


@note_routers.put(
    "/bookmark/{id}", response_model=Note_responseSchema, status_code=status.HTTP_200_OK
)
async def update_bookmark(
    id: uuid.UUID,
    db: Session = Depends(get_db),
    user: Usermodel = Depends(is_authenticated),
):
    return bookmark(id, db, user)


@note_routers.put(
    "/mark_as_read/{id}",
    response_model=Note_responseSchema,
    status_code=status.HTTP_200_OK,
)
async def update_MarkAsRead(
    id: uuid.UUID,
    db: Session = Depends(get_db),
    user: Usermodel = Depends(is_authenticated),
):
    return mark_as_read(id, db, user)
