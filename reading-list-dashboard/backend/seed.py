"""
Seed script — creates demo users with full reading data so every dashboard
module shows real content without any manual data entry.

Demo accounts created (idempotent — skips if email already exists):
  Regular user : zara.khan@readtracker.com   /  ReadPakistan@2025
  Admin user   : admin@readtracker.com       /  Admin@ReadTracker25
"""

import sys
import os
import json

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from datetime import date
from database import SessionLocal, engine, Base
from models.user import User
from models.book import Book
from models.reading_log import ReadingLog
from models.reading_goal import ReadingGoal
from services.auth_service import hash_password

Base.metadata.create_all(bind=engine)

# ---------------------------------------------------------------------------
# Credentials
# ---------------------------------------------------------------------------
REGULAR_EMAIL = "zara.khan@readtracker.com"
REGULAR_PASS  = "ReadPakistan@2025"
ADMIN_EMAIL   = "admin@readtracker.com"
ADMIN_PASS    = "Admin@ReadTracker25"


def _d(year: int, month: int, day: int) -> date:
    return date(year, month, day)


def _book(db: "Session", user_id: int, book_kwargs: dict, log_kwargs: dict) -> None:  # type: ignore[name-defined]
    book = Book(user_id=user_id, **book_kwargs)
    db.add(book)
    db.flush()
    log = ReadingLog(user_id=user_id, book_id=book.id, **log_kwargs)
    db.add(log)


# ---------------------------------------------------------------------------
# Book + log pairs
# ---------------------------------------------------------------------------
# Each tuple: (book_fields, log_fields)
# 16 finished in 2025  ·  1 abandoned  ·  2 currently reading  ·  2 want_to_read
# ---------------------------------------------------------------------------
BOOKS = [
    # ── FINISHED (2025) ─────────────────────────────────────────────────────
    (
        dict(
            title="The Alchemist", author="Paulo Coelho",
            author_gender="male", author_nationality="Brazilian",
            genre="Fiction", subgenre="Philosophical Fiction",
            total_pages=208, published_year=1988,
            isbn="9780062315007",
            cover_url="https://covers.openlibrary.org/b/isbn/9780062315007-L.jpg",
            description="A young shepherd's magical journey of self-discovery.",
        ),
        dict(
            status="finished",
            start_date=_d(2024, 12, 25), finish_date=_d(2025, 1, 8),
            days_to_read=14, pages_per_day=14.9,
            rating=5, review="Absolutely transformative. Every page felt like a life lesson.",
        ),
    ),
    (
        dict(
            title="Atomic Habits", author="James Clear",
            author_gender="male", author_nationality="American",
            genre="Self-Help", subgenre="Productivity",
            total_pages=320, published_year=2018,
            isbn="9780735211292",
            cover_url="https://covers.openlibrary.org/b/isbn/9780735211292-L.jpg",
            description="How tiny changes produce remarkable results.",
        ),
        dict(
            status="finished",
            start_date=_d(2025, 1, 9), finish_date=_d(2025, 1, 25),
            days_to_read=16, pages_per_day=20.0,
            rating=5, review="Changed my entire approach to building habits. A must-read.",
        ),
    ),
    (
        dict(
            title="The Kite Runner", author="Khaled Hosseini",
            author_gender="male", author_nationality="Afghan-American",
            genre="Fiction", subgenre="Literary Fiction",
            total_pages=371, published_year=2003,
            isbn="9781594480003",
            cover_url="https://covers.openlibrary.org/b/isbn/9781594480003-L.jpg",
            description="A story of friendship, guilt, and redemption set in Afghanistan.",
        ),
        dict(
            status="finished",
            start_date=_d(2025, 1, 26), finish_date=_d(2025, 2, 11),
            days_to_read=16, pages_per_day=23.2,
            rating=5, review="Devastating and beautiful. Hosseini writes with such raw emotion.",
        ),
    ),
    (
        dict(
            title="Sapiens: A Brief History of Humankind", author="Yuval Noah Harari",
            author_gender="male", author_nationality="Israeli",
            genre="Non-Fiction", subgenre="History",
            total_pages=443, published_year=2011,
            isbn="9780062316097",
            cover_url="https://covers.openlibrary.org/b/isbn/9780062316097-L.jpg",
            description="A sweeping narrative of humanity's entire history.",
        ),
        dict(
            status="finished",
            start_date=_d(2025, 2, 12), finish_date=_d(2025, 3, 2),
            days_to_read=18, pages_per_day=24.6,
            rating=4, review="Mind-expanding. Made me question everything I thought I knew about humans.",
        ),
    ),
    (
        dict(
            title="1984", author="George Orwell",
            author_gender="male", author_nationality="British",
            genre="Fiction", subgenre="Dystopian",
            total_pages=328, published_year=1949,
            isbn="9780451524935",
            cover_url="https://covers.openlibrary.org/b/isbn/9780451524935-L.jpg",
            description="A chilling vision of a totalitarian future state.",
        ),
        dict(
            status="finished",
            start_date=_d(2025, 3, 3), finish_date=_d(2025, 3, 18),
            days_to_read=15, pages_per_day=21.9,
            rating=5, review="Still as terrifyingly relevant as ever. Big Brother is watching.",
        ),
    ),
    (
        dict(
            title="The Power of Now", author="Eckhart Tolle",
            author_gender="male", author_nationality="German-Canadian",
            genre="Self-Help", subgenre="Spirituality",
            total_pages=236, published_year=1997,
            isbn="9781577314806",
            cover_url="https://covers.openlibrary.org/b/isbn/9781577314806-L.jpg",
            description="A guide to spiritual enlightenment through present-moment awareness.",
        ),
        dict(
            status="finished",
            start_date=_d(2025, 3, 19), finish_date=_d(2025, 4, 5),
            days_to_read=17, pages_per_day=13.9,
            rating=4, review="Profound ideas. Took time to really absorb each chapter.",
        ),
    ),
    (
        dict(
            title="To Kill a Mockingbird", author="Harper Lee",
            author_gender="female", author_nationality="American",
            genre="Fiction", subgenre="Legal Drama",
            total_pages=281, published_year=1960,
            isbn="9780061935466",
            cover_url="https://covers.openlibrary.org/b/isbn/9780061935466-L.jpg",
            description="A lawyer defends a Black man in the American Deep South.",
        ),
        dict(
            status="finished",
            start_date=_d(2025, 4, 6), finish_date=_d(2025, 4, 21),
            days_to_read=15, pages_per_day=18.7,
            rating=5, review="A timeless classic. Atticus Finch is one of literature's greatest characters.",
        ),
    ),
    (
        dict(
            title="Thinking, Fast and Slow", author="Daniel Kahneman",
            author_gender="male", author_nationality="Israeli-American",
            genre="Non-Fiction", subgenre="Psychology",
            total_pages=499, published_year=2011,
            isbn="9780374533557",
            cover_url="https://covers.openlibrary.org/b/isbn/9780374533557-L.jpg",
            description="Two systems that drive the way we think.",
        ),
        dict(
            status="finished",
            start_date=_d(2025, 4, 22), finish_date=_d(2025, 5, 8),
            days_to_read=16, pages_per_day=31.2,
            rating=4, review="Dense but incredibly rewarding. Changed how I understand my own biases.",
        ),
    ),
    (
        dict(
            title="Brave New World", author="Aldous Huxley",
            author_gender="male", author_nationality="British",
            genre="Fiction", subgenre="Dystopian",
            total_pages=311, published_year=1932,
            isbn="9780060850524",
            cover_url="https://covers.openlibrary.org/b/isbn/9780060850524-L.jpg",
            description="A futuristic society built on happiness through conditioning.",
        ),
        dict(
            status="finished",
            start_date=_d(2025, 5, 9), finish_date=_d(2025, 5, 26),
            days_to_read=17, pages_per_day=18.3,
            rating=4, review="Eerily prophetic. More disturbing than 1984 in different ways.",
        ),
    ),
    (
        dict(
            title="Dune", author="Frank Herbert",
            author_gender="male", author_nationality="American",
            genre="Sci-Fi", subgenre="Space Opera",
            total_pages=412, published_year=1965,
            isbn="9780441013593",
            cover_url="https://covers.openlibrary.org/b/isbn/9780441013593-L.jpg",
            description="An epic tale of politics, religion, and survival on a desert planet.",
        ),
        dict(
            status="finished",
            start_date=_d(2025, 5, 27), finish_date=_d(2025, 6, 16),
            days_to_read=20, pages_per_day=20.6,
            rating=4, review="World-building on an unmatched scale. A slow start but absolutely worth it.",
        ),
    ),
    (
        dict(
            title="The Great Gatsby", author="F. Scott Fitzgerald",
            author_gender="male", author_nationality="American",
            genre="Fiction", subgenre="Literary Fiction",
            total_pages=180, published_year=1925,
            isbn="9780743273565",
            cover_url="https://covers.openlibrary.org/b/isbn/9780743273565-L.jpg",
            description="The decline of the American Dream in the Jazz Age.",
        ),
        dict(
            status="finished",
            start_date=_d(2025, 6, 17), finish_date=_d(2025, 7, 5),
            days_to_read=18, pages_per_day=10.0,
            rating=3, review="Beautiful prose but the characters felt hollow. Overrated classic.",
        ),
    ),
    (
        dict(
            title="The Subtle Art of Not Giving a F*ck", author="Mark Manson",
            author_gender="male", author_nationality="American",
            genre="Self-Help", subgenre="Personal Development",
            total_pages=224, published_year=2016,
            isbn="9780062457714",
            cover_url="https://covers.openlibrary.org/b/isbn/9780062457714-L.jpg",
            description="A counterintuitive approach to living a good life.",
        ),
        dict(
            status="finished",
            start_date=_d(2025, 7, 6), finish_date=_d(2025, 8, 4),
            days_to_read=29, pages_per_day=7.7,
            rating=4, review="Refreshingly blunt. A good antidote to toxic positivity.",
        ),
    ),
    (
        dict(
            title="Educated", author="Tara Westover",
            author_gender="female", author_nationality="American",
            genre="Non-Fiction", subgenre="Memoir",
            total_pages=334, published_year=2018,
            isbn="9780399590504",
            cover_url="https://covers.openlibrary.org/b/isbn/9780399590504-L.jpg",
            description="A memoir about a woman who grew up in a survivalist family.",
        ),
        dict(
            status="finished",
            start_date=_d(2025, 8, 5), finish_date=_d(2025, 9, 1),
            days_to_read=27, pages_per_day=12.4,
            rating=5, review="Absolutely gripping. Tara's resilience is beyond inspiring.",
        ),
    ),
    (
        dict(
            title="The Midnight Library", author="Matt Haig",
            author_gender="male", author_nationality="British",
            genre="Fiction", subgenre="Magical Realism",
            total_pages=304, published_year=2020,
            isbn="9780525559474",
            cover_url="https://covers.openlibrary.org/b/isbn/9780525559474-L.jpg",
            description="Between life and death there is a library with books of possible lives.",
        ),
        dict(
            status="finished",
            start_date=_d(2025, 9, 2), finish_date=_d(2025, 9, 28),
            days_to_read=26, pages_per_day=11.7,
            rating=4, review="Charming and thought-provoking. Left me smiling for days.",
        ),
    ),
    (
        dict(
            title="Where the Crawdads Sing", author="Delia Owens",
            author_gender="female", author_nationality="American",
            genre="Fiction", subgenre="Mystery",
            total_pages=368, published_year=2018,
            isbn="9780735224292",
            cover_url="https://covers.openlibrary.org/b/isbn/9780735224292-L.jpg",
            description="A mystery about a girl raised alone in the marshes of North Carolina.",
        ),
        dict(
            status="finished",
            start_date=_d(2025, 9, 29), finish_date=_d(2025, 10, 31),
            days_to_read=32, pages_per_day=11.5,
            rating=4, review="Beautifully written. The mystery kept me turning pages all night.",
        ),
    ),
    (
        dict(
            title="The Body Keeps the Score", author="Bessel van der Kolk",
            author_gender="male", author_nationality="Dutch-American",
            genre="Non-Fiction", subgenre="Psychology",
            total_pages=464, published_year=2014,
            isbn="9780143127741",
            cover_url="https://covers.openlibrary.org/b/isbn/9780143127741-L.jpg",
            description="How trauma reshapes body and brain.",
        ),
        dict(
            status="finished",
            start_date=_d(2025, 11, 1), finish_date=_d(2025, 12, 5),
            days_to_read=34, pages_per_day=13.6,
            rating=4, review="Heavy but essential reading. Everyone should understand trauma.",
        ),
    ),
    # ── ABANDONED ───────────────────────────────────────────────────────────
    (
        dict(
            title="Crime and Punishment", author="Fyodor Dostoevsky",
            author_gender="male", author_nationality="Russian",
            genre="Fiction", subgenre="Psychological Fiction",
            total_pages=671, published_year=1866,
            isbn="9780486415871",
            cover_url="https://covers.openlibrary.org/b/isbn/9780486415871-L.jpg",
            description="A psychological portrait of a murderer.",
        ),
        dict(
            status="abandoned",
            start_date=_d(2025, 6, 17), finish_date=None,
            days_to_read=None, pages_per_day=None,
            rating=2, review="Couldn't get through the dense prose. Might try again someday.",
        ),
    ),
    # ── CURRENTLY READING ───────────────────────────────────────────────────
    (
        dict(
            title="A Brief History of Time", author="Stephen Hawking",
            author_gender="male", author_nationality="British",
            genre="Non-Fiction", subgenre="Science",
            total_pages=212, published_year=1988,
            isbn="9780553380163",
            cover_url="https://covers.openlibrary.org/b/isbn/9780553380163-L.jpg",
            description="From the Big Bang to Black Holes.",
        ),
        dict(
            status="currently_reading",
            start_date=_d(2026, 1, 10), finish_date=None,
            days_to_read=None, pages_per_day=None,
            rating=None, review=None,
        ),
    ),
    (
        dict(
            title="The Lord of the Rings", author="J.R.R. Tolkien",
            author_gender="male", author_nationality="British",
            genre="Fiction", subgenre="Fantasy",
            total_pages=1178, published_year=1954,
            isbn="9780618640157",
            cover_url="https://covers.openlibrary.org/b/isbn/9780618640157-L.jpg",
            description="The ultimate fantasy epic of the struggle for Middle-earth.",
        ),
        dict(
            status="currently_reading",
            start_date=_d(2026, 3, 5), finish_date=None,
            days_to_read=None, pages_per_day=None,
            rating=None, review=None,
        ),
    ),
    # ── WANT TO READ ────────────────────────────────────────────────────────
    (
        dict(
            title="Pride and Prejudice", author="Jane Austen",
            author_gender="female", author_nationality="British",
            genre="Fiction", subgenre="Romance",
            total_pages=432, published_year=1813,
            isbn="9780141439518",
            cover_url="https://covers.openlibrary.org/b/isbn/9780141439518-L.jpg",
            description="A timeless story of love, marriage, and social class.",
        ),
        dict(
            status="want_to_read",
            start_date=None, finish_date=None,
            days_to_read=None, pages_per_day=None,
            rating=None, review=None,
        ),
    ),
    (
        dict(
            title="Harry Potter and the Philosopher's Stone", author="J.K. Rowling",
            author_gender="female", author_nationality="British",
            genre="Fiction", subgenre="Fantasy",
            total_pages=332, published_year=1997,
            isbn="9780590353427",
            cover_url="https://covers.openlibrary.org/b/isbn/9780590353427-L.jpg",
            description="A young boy discovers he is a wizard on his 11th birthday.",
        ),
        dict(
            status="want_to_read",
            start_date=None, finish_date=None,
            days_to_read=None, pages_per_day=None,
            rating=None, review=None,
        ),
    ),
]


def seed() -> None:
    db = SessionLocal()
    try:
        # Idempotent — skip entirely if regular user already exists
        if db.query(User).filter(User.email == REGULAR_EMAIL).first():
            print("Seed data already present — skipping.")
            return

        # ── Regular user ──────────────────────────────────────────────────
        zara = User(
            full_name="Zara Khan",
            email=REGULAR_EMAIL,
            hashed_password=hash_password(REGULAR_PASS),
            role="user",
            annual_reading_goal=20,
            preferred_genres=json.dumps(["Fiction", "Non-Fiction", "Self-Help", "Sci-Fi"]),
            is_active=True,
        )
        db.add(zara)

        # ── Admin user ────────────────────────────────────────────────────
        admin_exists = db.query(User).filter(User.email == ADMIN_EMAIL).first()
        if not admin_exists:
            admin = User(
                full_name="Admin ReadTracker",
                email=ADMIN_EMAIL,
                hashed_password=hash_password(ADMIN_PASS),
                role="admin",
                annual_reading_goal=12,
                is_active=True,
            )
            db.add(admin)

        db.flush()  # assign IDs before FK inserts

        # ── Reading goal for 2025 ─────────────────────────────────────────
        db.add(ReadingGoal(
            user_id=zara.id,
            year=2025,
            target_books=20,
            books_completed=16,
            is_achieved=False,
        ))

        # ── Books + logs ──────────────────────────────────────────────────
        for book_kwargs, log_kwargs in BOOKS:
            _book(db, zara.id, book_kwargs, log_kwargs)

        db.commit()
        print("Seed complete.")
        print(f"  Regular : {REGULAR_EMAIL}  /  {REGULAR_PASS}")
        print(f"  Admin   : {ADMIN_EMAIL}  /  {ADMIN_PASS}")

    except Exception:
        db.rollback()
        raise
    finally:
        db.close()


if __name__ == "__main__":
    seed()
