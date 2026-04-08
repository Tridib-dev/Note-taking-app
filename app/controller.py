from fastapi import (
    HTTPException,
    UploadFile,
)
import uuid
from app.schema import Note_create
from datetime import datetime
from app.models import Notemodel
from sqlalchemy.orm import Session

from app.imagekit import imagekit
from users.models import Usermodel


def get_notes(db: Session, user: Usermodel):
    notes = db.query(Notemodel).filter(user.id == Notemodel.user_id).all()
    return notes


async def get_note_id(id: uuid.UUID, db: Session, user: Usermodel):
    result = (
        db.query(Notemodel)
        .filter(Notemodel.id == id, user.id == Notemodel.user_id)
        .first()
    )
    if not result:
        raise HTTPException(status_code=404, detail="No note found")
    return result


async def create_notes(new_note: Note_create, db: Session, user: Usermodel):
    try:
        note = Notemodel(
            **new_note.model_dump(), user_id=user.id, bookmark=False, mark_as_read=False
        )
        db.add(note)
        db.commit()
        db.refresh(note)
        return note
    except Exception:
        raise HTTPException(status_code=422, detail="note cant be added")


async def del_note(id: uuid.UUID, db: Session, user: Usermodel):
    try:
        note = (
            db.query(Notemodel)
            .filter(Notemodel.id == id, user.id == Notemodel.user_id)
            .first()
        )

        if not note:
            raise HTTPException(status_code=404, detail="Note not found")
        db.delete(note)
        db.commit()
        return note
    except Exception:
        raise HTTPException(status_code=422, detail="Note cant be deleted")


async def update_notes(id, new_note: Note_create, db: Session, user: Usermodel):
    try:
        result = (
            db.query(Notemodel)
            .filter(Notemodel.id == id, user.id == Notemodel.user_id)
            .first()
        )
        if not result:
            raise HTTPException(status_code=404, detail="Note not found")
        result.title = new_note.title
        result.description = new_note.description
        result.priority = new_note.priority
        result.updated_at = datetime.now().timestamp()
        db.commit()
        db.refresh(result)
        return result
    except HTTPException:
        raise
    except Exception:
        raise HTTPException(status_code=422, detail="Note can't be updated")


async def upload(id: uuid.UUID, file: UploadFile, db: Session, user: Usermodel):
    try:
        if not file.content_type.startswith(
            ("image/", "application/", "text/", "video/")
        ):
            raise HTTPException(
                status_code=400,
                detail="Only Image ,Video and Document files are allowed",
            )

        MAX_SIZE = 10 * 1024 * 1024

        file.file.seek(0, 2)
        size = file.file.tell()
        file.file.seek(0)

        if size > MAX_SIZE:
            raise HTTPException(status_code=400, detail="File too large")
        note = (
            db.query(Notemodel)
            .filter(Notemodel.id == id, user.id == Notemodel.user_id)
            .first()
        )
        if not note:
            raise HTTPException(status_code=404, detail="Note not found")
        try:
            result = imagekit.files.upload(file=(file.file), file_name=file.filename)

        except Exception as e:
            raise HTTPException(status_code=422, detail=f"{str(e)}Image upload failed")

        url = result.url if result.url and result else None
        if not url:
            raise HTTPException(
                status_code=500, detail="Image upload failed: no URL returned"
            )

        if file.content_type.startswith("image/"):
            note.img_url = url
        elif file.content_type.startswith(("application/", "text/")):
            note.doc_url = url
        elif file.content_type.startswith("video/"):
            note.video_url = url

        try:
            db.commit()
        except Exception:
            db.rollback()
            raise
        db.refresh(note)

        return note

    except HTTPException:
        raise
    except Exception as e:
        print(e)
        raise HTTPException(status_code=422, detail=str(e))


async def bookmark(id: uuid.UUID, db: Session, user: Usermodel):
    try:
        result = (
            db.query(Notemodel)
            .filter(Notemodel.id == id, Notemodel.user_id == user.id)
            .first()
        )
        if not result:
            raise HTTPException(404, detail="Note not found")
        result.bookmark = not result.bookmark
        db.commit()
        db.refresh(result)
        return result

    except Exception as e:
        raise HTTPException(status_code=422, detail=str(e))


async def mark_as_read(id: uuid.UUID, db: Session, user: Usermodel):
    try:
        result = (
            db.query(Notemodel)
            .filter(Notemodel.id == id, Notemodel.user_id == user.id)
            .first()
        )
        if not result:
            raise HTTPException(404, detail="Note not found")
        result.mark_as_read = not result.mark_as_read
        db.commit()
        db.refresh(result)
        return result
    except Exception as e:
        raise HTTPException(status_code=422, detail=str(e))
