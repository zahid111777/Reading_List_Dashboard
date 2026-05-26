from sqlalchemy.orm import Session
from datetime import datetime, timezone
from models.reading_log import ReadingLog
from models.reading_goal import ReadingGoal


def get_or_create_goal(db: Session, user_id: int, year: int, target: int = 12) -> ReadingGoal:
    goal = db.query(ReadingGoal).filter(
        ReadingGoal.user_id == user_id,
        ReadingGoal.year == year,
    ).first()

    if not goal:
        goal = ReadingGoal(user_id=user_id, year=year, target_books=target)
        db.add(goal)
        db.commit()
        db.refresh(goal)

    return goal


def update_goal_progress(db: Session, user_id: int, year: int = None) -> ReadingGoal:
    if year is None:
        year = datetime.now(timezone.utc).year

    goal = db.query(ReadingGoal).filter(
        ReadingGoal.user_id == user_id,
        ReadingGoal.year == year,
    ).first()

    if not goal:
        return None

    finished_count = db.query(ReadingLog).filter(
        ReadingLog.user_id == user_id,
        ReadingLog.status == "finished",
        ReadingLog.finish_date.isnot(None),
    ).all()

    count = sum(1 for l in finished_count if l.finish_date and l.finish_date.year == year)

    goal.books_completed = count
    goal.is_achieved = count >= goal.target_books
    db.commit()
    db.refresh(goal)

    return goal


def get_goal_with_projection(db: Session, user_id: int, year: int = None) -> dict:
    if year is None:
        year = datetime.now(timezone.utc).year

    goal = get_or_create_goal(db, user_id, year)
    goal = update_goal_progress(db, user_id, year)

    now = datetime.now(timezone.utc)
    day_of_year = now.timetuple().tm_yday
    days_in_year = 366 if (year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)) else 365
    days_remaining = days_in_year - day_of_year

    rate = goal.books_completed / day_of_year if day_of_year > 0 else 0
    projected = int(rate * days_in_year)

    books_remaining = max(0, goal.target_books - goal.books_completed)
    if books_remaining > 0 and days_remaining > 0:
        days_per_book_needed = days_remaining / books_remaining
    else:
        days_per_book_needed = 0

    return {
        "id": goal.id,
        "year": goal.year,
        "target_books": goal.target_books,
        "books_completed": goal.books_completed,
        "is_achieved": goal.is_achieved,
        "projected_total": projected,
        "on_track": projected >= goal.target_books,
        "days_per_book_needed": round(days_per_book_needed, 1),
        "progress_percentage": round(goal.books_completed / goal.target_books * 100, 1) if goal.target_books > 0 else 0,
    }
