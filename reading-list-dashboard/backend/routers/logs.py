from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from database import get_db
from models.user import User
from models.book import Book
from models.reading_log import ReadingLog
from schemas.reading_log import ReadingLogCreate, ReadingLogUpdate, ReadingLogResponse
from services.auth_service import get_current_user

router = APIRouter(prefix="/logs", tags=["Reading Logs"])


@router.post("", response_model=ReadingLogResponse, status_code=201)
def create_log(log_data: ReadingLogCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    book = db.query(Book).filter(Book.id == log_data.book_id, Book.user_id == current_user.id).first()
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")

    existing = db.query(ReadingLog).filter(
        ReadingLog.book_id == log_data.book_id,
        ReadingLog.user_id == current_user.id,
        ReadingLog.is_reread == False,
    ).first()

    if existing and not log_data.is_reread:
        raise HTTPException(status_code=400, detail="Reading log already exists. Set is_reread=True for rereads.")

    log = ReadingLog(user_id=current_user.id, **log_data.model_dump())
    _compute_speed(log, book)
    db.add(log)
    db.commit()
    db.refresh(log)
    return log


@router.put("/{log_id}", response_model=ReadingLogResponse)
def update_log(log_id: int, log_data: ReadingLogUpdate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    log = db.query(ReadingLog).filter(ReadingLog.id == log_id, ReadingLog.user_id == current_user.id).first()
    if not log:
        raise HTTPException(status_code=404, detail="Reading log not found")

    update_dict = log_data.model_dump(exclude_unset=True)
    for key, value in update_dict.items():
        setattr(log, key, value)

    book = db.query(Book).filter(Book.id == log.book_id).first()
    _compute_speed(log, book)

    db.commit()
    db.refresh(log)
    return log


@router.get("", response_model=List[ReadingLogResponse])
def list_logs(
    status: Optional[str] = Query(None),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    query = db.query(ReadingLog).filter(ReadingLog.user_id == current_user.id)
    if status:
        query = query.filter(ReadingLog.status == status)
    return query.order_by(ReadingLog.updated_at.desc()).all()


def _compute_speed(log: ReadingLog, book: Book):
    if log.status == "finished" and log.start_date and log.finish_date:
        days = (log.finish_date - log.start_date).days
        log.days_to_read = max(days, 1)
        if book and book.total_pages and log.days_to_read > 0:
            log.pages_per_day = round(book.total_pages / log.days_to_read, 1)
        else:
            log.pages_per_day = None
    else:
        log.days_to_read = None
        log.pages_per_day = None
