from typing import Optional
from pydantic import BaseModel


# Схема запроса для редактирования объявления
class UpdateListingRequest(BaseModel):
    name: str
    category: str
    condition: str
    city: str
    description: str
    price: int


# Схема ответа для редактирования объявления
class UpdateListingResponse(BaseModel):
    id: int
    name: str
    category: str
    condition: str
    city: str
    description: str
    price: int
    owner: int
    updatedAt: str
    createdAt: str
    img1: Optional[str]
    img2: Optional[str]
    img3: Optional[str]
    isFavorite: Optional[bool]

