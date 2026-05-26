import math
from collections import Counter
from sqlalchemy.orm import Session
from models.book import Book
from models.reading_log import ReadingLog


def get_diversity_metrics(db: Session, user_id: int) -> dict:
    books = db.query(Book).filter(Book.user_id == user_id).all()
    logs = db.query(ReadingLog).filter(
        ReadingLog.user_id == user_id,
        ReadingLog.status == "finished",
    ).all()

    finished_book_ids = {l.book_id for l in logs}
    finished_books = [b for b in books if b.id in finished_book_ids]

    if not finished_books:
        return {
            "genre_diversity_score": 0,
            "genre_distribution": {},
            "author_gender_balance": {},
            "author_nationality_diversity": 0,
            "unique_nationalities": [],
            "decade_distribution": {},
            "rating_variance_by_genre": {},
        }

    # Genre diversity - Shannon entropy
    genres = [b.genre or "Unknown" for b in finished_books]
    genre_counts = Counter(genres)
    total = len(genres)
    genre_distribution = {g: c for g, c in genre_counts.items()}

    genre_diversity_score = _shannon_entropy_normalized(genre_counts, total)

    # Author gender balance
    genders = [b.author_gender or "unknown" for b in finished_books]
    gender_counts = Counter(genders)
    gender_balance = {g: round(c / total * 100, 1) for g, c in gender_counts.items()}

    # Author nationality diversity
    nationalities = [b.author_nationality for b in finished_books if b.author_nationality]
    unique_nats = list(set(nationalities))
    nat_diversity = round(len(unique_nats) / total * 100, 1) if total > 0 else 0

    # Decade distribution
    decades = {}
    for b in finished_books:
        if b.published_year:
            decade = (b.published_year // 10) * 10
            decades[f"{decade}s"] = decades.get(f"{decade}s", 0) + 1

    # Rating variance by genre
    logs_map = {l.book_id: l for l in logs}
    genre_ratings = {}
    for b in finished_books:
        genre = b.genre or "Unknown"
        log = logs_map.get(b.id)
        if log and log.rating:
            genre_ratings.setdefault(genre, []).append(log.rating)

    rating_variance = {}
    for genre, ratings in genre_ratings.items():
        if len(ratings) >= 2:
            mean = sum(ratings) / len(ratings)
            variance = sum((r - mean) ** 2 for r in ratings) / len(ratings)
            rating_variance[genre] = round(variance, 2)

    return {
        "genre_diversity_score": genre_diversity_score,
        "genre_distribution": genre_distribution,
        "author_gender_balance": gender_balance,
        "author_nationality_diversity": nat_diversity,
        "unique_nationalities": unique_nats,
        "decade_distribution": decades,
        "rating_variance_by_genre": rating_variance,
    }


def _shannon_entropy_normalized(counter: Counter, total: int) -> float:
    if total == 0 or len(counter) <= 1:
        return 0.0

    entropy = 0.0
    for count in counter.values():
        p = count / total
        if p > 0:
            entropy -= p * math.log2(p)

    max_entropy = math.log2(len(counter))
    if max_entropy == 0:
        return 0.0

    return round((entropy / max_entropy) * 100, 1)
