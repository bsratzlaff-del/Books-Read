
from .schemas import CacheBook

async def get_book(book_id: int) -> CacheBook:
    # ...httpx call...
    return CacheBook.model_validate(response.json())