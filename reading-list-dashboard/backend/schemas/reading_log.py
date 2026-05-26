from pydantic import BaseModel
from typing import Optional
from datetime import date, datetime


class ReadingLogCreate(BaseModel):
    book_id: int
    status: str = "want_to_read"
    start_date: Optional[date] = None
    finish_date: Optional[date] = None
    rating: Optional[int] = None
    review: Optional[str] = None
    is_reread: bool = False


class ReadingLogUpdate(BaseModel):
    status: Optional[str] = None
    start_date: Optional[date] = None
    finish_date: Optional[date] = None
    rating: Optional[int] = None
    review: Optional[str] = None


class ReadingLogResponse(BaseModel):
    id: int
    user_id: int
    book_id: int
    status: str
    start_date: Optional[date] = None
    finish_date: Optional[date] = None
    days_to_read: Optional[int] = None
    pages_per_day: Optional[float] = None
    rating: Optional[int] = None
    review: Optional[str] = None
    is_reread: bool
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
