from fastapi import HTTPException, status, Depends
from users.user_schema import Userschema, UserLoginSchema
from app.database import get_db
from sqlalchemy.orm import Session
from users.models import Usermodel
from pwdlib import PasswordHash
import jwt
from dotenv import load_dotenv
import os
from datetime import datetime, timedelta


load_dotenv()

password_hash = PasswordHash.recommended()


def get_hashed_password(password):
    return password_hash.hash(password)


def verify_password(plain_password, hashed_password):
    return password_hash.verify(plain_password, hashed_password)


def register(body: Userschema, db: Session = Depends(get_db)):
    is_username = (
        db.query(Usermodel).filter(body.username == Usermodel.username).first()
    )
    if is_username:
        raise HTTPException(status_code=400, detail="Username already exists ..")
    is_email = db.query(Usermodel).filter(body.email == Usermodel.email).first()
    if is_email:
        raise HTTPException(status_code=400, detail="Email already used to register ..")
    hash_password = get_hashed_password(body.password)

    new_user = Usermodel(
        name=body.name,
        email=body.email,
        hashed_password=hash_password,
        username=body.username,
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {"detail": "Registered successfully"}


def login(body: UserLoginSchema, db: Session = Depends(get_db)):
    user = db.query(Usermodel).filter(body.username == Usermodel.username).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials"
        )

    if not verify_password(
        plain_password=body.password, hashed_password=user.hashed_password
    ):
        raise HTTPException(status_code=status, detail="Wrong Password")

    token_exp_time = datetime.now() + timedelta(
        minutes=int(os.environ.get("ACCESS_TOKEN_EXPIRE_MINUTES"))
    )

    token = jwt.encode(
        {"_id": str(user.id), "_exp": token_exp_time},
        key=os.environ.get("SECRET_KEY"),
        algorithm=os.environ.get("ALGORITHM"),
    )

    return {"token": token}
