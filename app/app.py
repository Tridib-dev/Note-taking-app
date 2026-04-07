from fastapi import FastAPI, HTTPException, Depends, UploadFile, File, status, Request
import uuid
from app.schema import Note_create, Note_responseSchema
from datetime import datetime
from app.models import Notemodel
from sqlalchemy.orm import Session
from app.database import get_db
from app.imagekit import imagekit
from users.controller import register, login, is_authenticated
from users.user_schema import Userschema, UserResponseSchema, UserLoginSchema
from users.models import Usermodel
from users.helpers import is_authenticated


app = FastAPI()


@app.get("/", response_model=Note_responseSchema)
async def get_notesdb(
    db: Session = Depends(get_db), user: Usermodel = Depends(is_authenticated)
):
    notes = db.query(Notemodel).all()
    return {"notes": notes}


@app.get("/notes/{id}", response_model=Note_responseSchema)
async def note_by_heads(
    id: uuid.UUID,
    db: Session = Depends(get_db),
    user: Usermodel = Depends(is_authenticated),
):
    result = await db.query(Notemodel).filter(Notemodel.id == id).all()
    if not result:
        raise HTTPException(status_code=404, detail="No note found")
    return {"note": result}


@app.post("/notes")
async def create_note(
    new_note: Note_create,
    db: Session = Depends(get_db),
    user: Usermodel = Depends(is_authenticated),
):
    try:
        note = Notemodel(**new_note.model_dump())
        db.add(note)
        db.commit()
        db.refresh(note)
        return {
            "note": note,
            "message": "Note added successfully",
        }
    except Exception:
        raise HTTPException(status_code=422, detail="note cant be added")


@app.delete("/notes/{id}")
async def delete_note_by_id(id: uuid.UUID, db: Session = Depends(get_db)):
    try:
        note = db.query(Notemodel).filter(Notemodel.id == id).first()
        if not note:
            raise HTTPException(status_code=404, detail="Note not found")
        db.delete(note)
        db.commit()
        return {"note": note, "message": "Note deleted succcessfully"}
    except Exception:
        raise HTTPException(status_code=422, detail="Note cant be deleted")


@app.put("/note/{id}", response_model=Note_responseSchema)
async def update_note(
    id: uuid.UUID, new_note: Note_create, db: Session = Depends(get_db)
):
    try:
        result = db.query(Notemodel).filter(Notemodel.id == id).first()
        if not result:
            raise HTTPException(status_code=404, detail="Note not found")
        result.title = new_note.title
        result.description = new_note.description
        result.priority = new_note.priority
        result.updated_at = datetime.now()
        db.commit()
        db.refresh(result)
        return {
            "new_note": result,
            "detail": "Note updated successfully",
        }
    except HTTPException:
        raise
    except Exception:
        raise HTTPException(status_code=422, detail="Note can't be updated")


@app.post("/notes/{id}/upload")
async def upload_image(
    id: uuid.UUID,
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    user: Usermodel = Depends(is_authenticated),
):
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
        note = db.query(Notemodel).filter(Notemodel.id == id).first()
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
            return_file_name = "Image"
        elif file.content_type.startswith(("application/", "text/")):
            note.doc_url = url
            return_file_name = "Document"
        elif file.content_type.startswith("video/"):
            note.video_url = url
            return_file_name = "Video"

        try:
            db.commit()
        except Exception:
            db.rollback()
            raise
        db.refresh(note)

        return {"note": note, "message": f"{return_file_name} uploaded successfully"}

    except HTTPException:
        raise
    except Exception as e:
        print(e)
        raise HTTPException(status_code=422, detail=str(e))


#  Users:
@app.post(
    "/register", response_model=UserResponseSchema, status_code=status.HTTP_201_CREATED
)
def user_register(body: Userschema, db: Session = Depends(get_db)):
    return register(body, db)


@app.post("/login", status_code=status.HTTP_200_OK)
def user_login(body: UserLoginSchema, db: Session = Depends(get_db)):
    return login(db, body)


@app.get("/is-auth", response_model=UserResponseSchema)
def is_auth(request: Request, db: Session = Depends(get_db)):
    return is_authenticated(request, db)
