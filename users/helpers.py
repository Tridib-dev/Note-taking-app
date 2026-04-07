import jwt
from jwt.exceptions import InvalidTokenError
from dotenv import load_dotenv
from app.database import get_db
import os
from datetime import datetime, timedelta
from users.models import Usermodel
from fastapi import Request, status, HTTPException, Depends
from sqlalchemy.orm import Session


load_dotenv()


def is_authenticated(request: Request, db: Session = Depends(get_db)):
    try:
        token = request.headers.get("authorization")
        if not token:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED, detail="You are unauthorized"
            )
        token = token.split(" ")[-1]
        data = jwt.decode(
            token,
            key=os.environ.get("SECRET_KEY"),
            algorithms=[os.environ.get("ALGORITHM")],
        )
        user_id = data.get("_id")

        user = db.query(Usermodel).filter(user_id == Usermodel.id).first()
        if not user:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED, detail="You are unauthorized"
            )

        return user

    except InvalidTokenError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="You are unauthorized"
        )
