from typing import Optional
from pydantic import BaseModel


# Схема запроса для создания объявления
class CreateListingRequest(BaseModel):
    name: str
    category: str
    condition: str
    city: str
    description: str
    price: int


# Схема ответа для создания объявления
class CreateListingResponse(BaseModel):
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

