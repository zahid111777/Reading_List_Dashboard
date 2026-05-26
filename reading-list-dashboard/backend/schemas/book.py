from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class BookCreate(BaseModel):
    open_library_id: Optional[str] = None
    title: str
    author: str
    author_gender: Optional[str] = None
    author_nationality: Optional[str] = None
    genre: Optional[str] = None
    subgenre: Optional[str] = None
    cover_url: Optional[str] = None
    total_pages: Optional[int] = None
    published_year: Optional[int] = None
    isbn: Optional[str] = None
    description: Optional[str] = None


class BookUpdate(BaseModel):
    title: Optional[str] = None
    author: Optional[str] = None
    author_gender: Optional[str] = None
    author_nationality: Optional[str] = None
    genre: Optional[str] = None
    subgenre: Optional[str] = None
    cover_url: Optional[str] = None
    total_pages: Optional[int] = None
    published_year: Optional[int] = None
    isbn: Optional[str] = None
    description: Optional[str] = None


class BookResponse(BaseModel):
    id: int
    user_id: int
    open_library_id: Optional[str] = None
    title: str
    author: str
    author_gender: Optional[str] = None
    author_nationality: Optional[str] = None
    genre: Optional[str] = None
    subgenre: Optional[str] = None
    cover_url: Optional[str] = None
    total_pages: Optional[int] = None
    published_year: Optional[int] = None
    isbn: Optional[str] = None
    description: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True


class BookSearchResult(BaseModel):
    open_library_id: str
    title: str
    author: Optional[str] = None
    first_publish_year: Optional[int] = None
    number_of_pages: Optional[int] = None
    isbn: Optional[str] = None
    cover_url: Optional[str] = None
