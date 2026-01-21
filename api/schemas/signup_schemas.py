from pydantic import BaseModel


# Схема запроса для регистрации
class SignupRequest(BaseModel):
    email: str
    password: str
    submitPassword: str


# Схема пользователя в ответе
class User(BaseModel):
    id: int
    name: str
    email: str


# Схема токена доступа
class AccessToken(BaseModel):
    access_token: str


# Схема ответа для успешной регистрации
class SignupResponse(BaseModel):
    user: User
    access_token: AccessToken
