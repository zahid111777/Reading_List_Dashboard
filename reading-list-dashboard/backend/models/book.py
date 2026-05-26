from sqlalchemy import Column, Integer, String, DateTime, Text, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime, timezone
from database import Base


class Book(Base):
    __tablename__ = "books"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    open_library_id = Column(String(50), nullable=True)
    title = Column(String(500), nullable=False)
    author = Column(String(255), nullable=False)
    author_gender = Column(String(20), nullable=True)  # male|female|non_binary|unknown
    author_nationality = Column(String(100), nullable=True)
    genre = Column(String(100), nullable=True)
    subgenre = Column(String(100), nullable=True)
    cover_url = Column(String(500), nullable=True)
    total_pages = Column(Integer, nullable=True)
    published_year = Column(Integer, nullable=True)
    isbn = Column(String(20), nullable=True)
    description = Column(Text, nullable=True)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))

    user = relationship("User", back_populates="books")
    reading_log = relationship("ReadingLog", back_populates="book", uselist=False, cascade="all, delete-orphan")
