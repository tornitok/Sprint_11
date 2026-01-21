from typing import Optional
from pydantic import BaseModel


# Схема запроса для авторизации
class SigninRequest(BaseModel):
    email: str
    password: str


# Схема пользователя в ответе
class SigninUser(BaseModel):
    id: int
    name: str
    email: str
    avatar: Optional[str]
    admin: bool


# Схема токена
class Token(BaseModel):
    access_token: str


# Схема ответа для успешной авторизации
class SigninResponse(BaseModel):
    user: SigninUser
    token: Token

