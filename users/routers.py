from fastapi import Depends, Request, status, APIRouter
from users.controller import register, login
from users.helpers import is_authenticated
from users.user_schema import UserResponseSchema, UserLoginSchema, Userschema
from app.database import get_db
from sqlalchemy.orm import Session


user_routes = APIRouter(prefix="/user")


#  Users:
@user_routes.post(
    "/register", response_model=UserResponseSchema, status_code=status.HTTP_201_CREATED
)
def user_register(body: Userschema, db: Session = Depends(get_db)):
    return register(body, db)


@user_routes.post("/login", status_code=status.HTTP_200_OK)
def user_login(body: UserLoginSchema, db: Session = Depends(get_db)):
    return login(body, db)


@user_routes.get("/is-auth", response_model=UserResponseSchema)
def is_auth(request: Request, db: Session = Depends(get_db)):
    return is_authenticated(request, db)
