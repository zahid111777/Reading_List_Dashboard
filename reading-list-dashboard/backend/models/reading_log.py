from sqlalchemy import Column, Integer, String, Float, Boolean, Date, DateTime, Text, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime, timezone
from database import Base


class ReadingLog(Base):
    __tablename__ = "reading_logs"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    book_id = Column(Integer, ForeignKey("books.id"), nullable=False)
    status = Column(String(20), default="want_to_read")  # want_to_read|currently_reading|finished|abandoned
    start_date = Column(Date, nullable=True)
    finish_date = Column(Date, nullable=True)
    days_to_read = Column(Integer, nullable=True)
    pages_per_day = Column(Float, nullable=True)
    rating = Column(Integer, nullable=True)  # 1-5
    review = Column(Text, nullable=True)
    is_reread = Column(Boolean, default=False)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))
    updated_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), onupdate=lambda: datetime.now(timezone.utc))

    book = relationship("Book", back_populates="reading_log")
