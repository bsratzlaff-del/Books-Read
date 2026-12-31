from pydantic import BaseModel, ConfigDict
from datetime import date
from typing import Optional

#importing from book_cache/schemas.py
class CacheBook(BaseModel):
    id: int
    title: str | None = None
    isbn: str
    author: str | None = None
    year_publish: Optional[int] = None


class UserCreate(BaseModel):
    email: str
    password: str
    birth_date: date | None = None

class UserResponse(BaseModel):
    id: int
    email: str
    birth_date: date | None = None

    model_config = ConfigDict(from_attributes=True)
