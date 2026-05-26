from collections import deque
from sqlalchemy.orm import Session
from models.book import Book
from models.reading_log import ReadingLog
import numpy as np


def get_speed_metrics(db: Session, user_id: int) -> dict:
    logs = db.query(ReadingLog).filter(
        ReadingLog.user_id == user_id,
        ReadingLog.status == "finished",
        ReadingLog.pages_per_day.isnot(None),
    ).order_by(ReadingLog.finish_date.asc()).all()

    books = db.query(Book).filter(Book.user_id == user_id).all()
    books_map = {b.id: b for b in books}

    if not logs:
        return {
            "books_with_speed": [],
            "rolling_average": 0,
            "speed_trend": "stable",
            "speed_trend_slope": 0,
            "fastest_book": None,
            "slowest_book": None,
            "fastest_genre": None,
        }

    speed_data = []
    for l in logs:
        book = books_map.get(l.book_id)
        if book and l.pages_per_day:
            speed_data.append({
                "book_id": book.id,
                "title": book.title,
                "author": book.author,
                "genre": book.genre,
                "pages_per_day": round(l.pages_per_day, 1),
                "days_to_read": l.days_to_read,
                "total_pages": book.total_pages,
                "finish_date": l.finish_date.isoformat() if l.finish_date else None,
            })

    # Rolling average - sliding window deque of size 5
    speed_deque = deque(maxlen=5)
    for s in speed_data:
        speed_deque.append(s["pages_per_day"])
    rolling_avg = round(sum(speed_deque) / len(speed_deque), 1) if speed_deque else 0

    # Speed trend - linear regression over last 10
    last_10 = speed_data[-10:]
    slope = 0.0
    trend = "stable"
    if len(last_10) >= 3:
        x = np.arange(len(last_10))
        y = np.array([s["pages_per_day"] for s in last_10])
        coeffs = np.polyfit(x, y, 1)
        slope = round(float(coeffs[0]), 2)
        if slope > 1:
            trend = "increasing"
        elif slope < -1:
            trend = "decreasing"

    # Fastest and slowest
    sorted_by_speed = sorted(speed_data, key=lambda x: x["pages_per_day"], reverse=True)
    fastest = sorted_by_speed[0] if sorted_by_speed else None
    slowest = sorted_by_speed[-1] if sorted_by_speed else None

    # Fastest genre
    genre_speeds = {}
    for s in speed_data:
        genre = s["genre"] or "Unknown"
        genre_speeds.setdefault(genre, []).append(s["pages_per_day"])
    fastest_genre = None
    if genre_speeds:
        genre_avg = {g: round(sum(v) / len(v), 1) for g, v in genre_speeds.items()}
        fastest_genre = max(genre_avg, key=genre_avg.get)

    return {
        "books_with_speed": speed_data,
        "rolling_average": rolling_avg,
        "speed_trend": trend,
        "speed_trend_slope": slope,
        "fastest_book": fastest,
        "slowest_book": slowest,
        "fastest_genre": fastest_genre,
    }
