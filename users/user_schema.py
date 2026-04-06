from pydantic import BaseModel


class Userschema(BaseModel):
    name: str
    email: str
    username: str
    password: str


class UserResponseSchema(BaseModel):
    name: str
    email: str
    username: str


class UserLoginSchema(BaseModel):
    password: str
    username: str
