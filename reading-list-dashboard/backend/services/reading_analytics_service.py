import pandas as pd
import numpy as np
from sqlalchemy.orm import Session
from datetime import datetime, date, timezone
from models.user import User  # noqa: F401
from models.book import Book
from models.reading_log import ReadingLog
from models.reading_goal import ReadingGoal  # noqa: F401


def get_reading_overview(db: Session, user_id: int) -> dict:
    logs = db.query(ReadingLog).filter(ReadingLog.user_id == user_id).all()
    books = db.query(Book).filter(Book.user_id == user_id).all()

    if not logs:
        return {
            "total_books": 0,
            "finished": 0,
            "currently_reading": 0,
            "want_to_read": 0,
            "abandoned": 0,
            "total_pages_read": 0,
            "avg_rating": 0,
            "current_streak_weeks": 0,
            "books_this_year": 0,
            "pages_this_year": 0,
        }

    df = pd.DataFrame([{
        "log_id": l.id,
        "book_id": l.book_id,
        "status": l.status,
        "start_date": l.start_date,
        "finish_date": l.finish_date,
        "rating": l.rating,
        "days_to_read": l.days_to_read,
        "pages_per_day": l.pages_per_day,
    } for l in logs])

    books_df = pd.DataFrame([{
        "book_id": b.id,
        "title": b.title,
        "author": b.author,
        "genre": b.genre,
        "total_pages": b.total_pages,
    } for b in books])

    merged = df.merge(books_df, on="book_id", how="left")

    current_year = datetime.now(timezone.utc).year
    finished = merged[merged["status"] == "finished"]
    finished_this_year = finished[
        finished["finish_date"].apply(lambda d: d.year == current_year if d else False)
    ]

    total_pages = int(finished["total_pages"].dropna().sum())
    pages_this_year = int(finished_this_year["total_pages"].dropna().sum())
    avg_rating = float(finished["rating"].dropna().mean()) if not finished["rating"].dropna().empty else 0

    return {
        "total_books": len(books),
        "finished": int((df["status"] == "finished").sum()),
        "currently_reading": int((df["status"] == "currently_reading").sum()),
        "want_to_read": int((df["status"] == "want_to_read").sum()),
        "abandoned": int((df["status"] == "abandoned").sum()),
        "total_pages_read": total_pages,
        "avg_rating": round(avg_rating, 2),
        "current_streak_weeks": _calculate_streak(finished),
        "books_this_year": len(finished_this_year),
        "pages_this_year": pages_this_year,
    }


def _calculate_streak(finished_df: pd.DataFrame) -> int:
    if finished_df.empty:
        return 0
    dates = finished_df["finish_date"].dropna().tolist()
    if not dates:
        return 0

    week_strings = set()
    for d in dates:
        if isinstance(d, date):
            iso = d.isocalendar()
            week_strings.add(f"{iso[0]}-W{iso[1]:02d}")

    today = date.today()
    iso_today = today.isocalendar()
    current_year, current_week = iso_today[0], iso_today[1]

    streak = 0
    y, w = current_year, current_week
    while f"{y}-W{w:02d}" in week_strings:
        streak += 1
        w -= 1
        if w <= 0:
            y -= 1
            w = date(y, 12, 28).isocalendar()[1]

    return streak


def get_monthly_stats(db: Session, user_id: int) -> dict:
    logs = db.query(ReadingLog).filter(
        ReadingLog.user_id == user_id,
        ReadingLog.status == "finished",
    ).all()
    books = db.query(Book).filter(Book.user_id == user_id).all()

    if not logs:
        return {"months": [], "books_per_month": [], "pages_per_month": []}

    books_map = {b.id: b for b in books}

    records = []
    for l in logs:
        if l.finish_date:
            book = books_map.get(l.book_id)
            records.append({
                "finish_date": pd.Timestamp(l.finish_date),
                "total_pages": book.total_pages if book else 0,
            })

    if not records:
        return {"months": [], "books_per_month": [], "pages_per_month": []}

    df = pd.DataFrame(records)
    df.set_index("finish_date", inplace=True)

    monthly_books = df.resample("ME").size()
    monthly_pages = df.resample("ME")["total_pages"].sum().fillna(0)

    last_12 = monthly_books.tail(12)
    last_12_pages = monthly_pages.tail(12)

    months = [d.strftime("%Y-%m") for d in last_12.index]
    return {
        "months": months,
        "books_per_month": [int(v) for v in last_12.values],
        "pages_per_month": [int(v) for v in last_12_pages.values],
    }


def get_rating_stats(db: Session, user_id: int) -> dict:
    logs = db.query(ReadingLog).filter(
        ReadingLog.user_id == user_id,
        ReadingLog.status == "finished",
        ReadingLog.rating.isnot(None),
    ).all()
    books = db.query(Book).filter(Book.user_id == user_id).all()

    if not logs:
        return {"distribution": {1: 0, 2: 0, 3: 0, 4: 0, 5: 0}, "avg_by_genre": {}}

    books_map = {b.id: b for b in books}

    records = [{"rating": l.rating, "genre": books_map.get(l.book_id, None)} for l in logs]
    for r in records:
        r["genre"] = r["genre"].genre if r["genre"] else "Unknown"

    df = pd.DataFrame(records)
    distribution = df["rating"].value_counts().reindex([1, 2, 3, 4, 5], fill_value=0).to_dict()
    avg_by_genre = df.groupby("genre")["rating"].mean().round(2).to_dict()

    return {
        "distribution": {int(k): int(v) for k, v in distribution.items()},
        "avg_by_genre": avg_by_genre,
    }


def get_currently_reading(db: Session, user_id: int) -> list:
    logs = db.query(ReadingLog).filter(
        ReadingLog.user_id == user_id,
        ReadingLog.status == "currently_reading",
    ).all()
    books = db.query(Book).filter(Book.user_id == user_id).all()
    books_map = {b.id: b for b in books}

    # Get avg speed for ETA
    finished_logs = db.query(ReadingLog).filter(
        ReadingLog.user_id == user_id,
        ReadingLog.status == "finished",
        ReadingLog.pages_per_day.isnot(None),
    ).order_by(ReadingLog.finish_date.desc()).limit(5).all()

    avg_speed = 0
    if finished_logs:
        speeds = [l.pages_per_day for l in finished_logs if l.pages_per_day]
        avg_speed = sum(speeds) / len(speeds) if speeds else 0

    result = []
    for log in logs:
        book = books_map.get(log.book_id)
        if not book:
            continue

        days_reading = (date.today() - log.start_date).days if log.start_date else 0
        pages_read_est = int(avg_speed * days_reading) if avg_speed > 0 else 0
        remaining = max(0, (book.total_pages or 0) - pages_read_est)
        eta_days = int(remaining / avg_speed) if avg_speed > 0 and remaining > 0 else None

        result.append({
            "book_id": book.id,
            "title": book.title,
            "author": book.author,
            "cover_url": book.cover_url,
            "total_pages": book.total_pages,
            "days_reading": days_reading,
            "estimated_pages_read": min(pages_read_est, book.total_pages or pages_read_est),
            "eta_days": eta_days,
        })

    return result
