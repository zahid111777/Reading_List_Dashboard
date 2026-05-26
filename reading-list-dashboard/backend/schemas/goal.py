from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class GoalCreate(BaseModel):
    year: int
    target_books: int


class GoalUpdate(BaseModel):
    target_books: Optional[int] = None


class GoalResponse(BaseModel):
    id: int
    user_id: int
    year: int
    target_books: int
    books_completed: int
    is_achieved: bool
    created_at: datetime

    class Config:
        from_attributes = True
