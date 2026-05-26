import json
from sqlalchemy.orm import Session
from services.llm_service import call_llm
from services.reading_analytics_service import get_reading_overview, get_monthly_stats, get_rating_stats
from services.diversity_service import get_diversity_metrics
from services.speed_service import get_speed_metrics
from services.goal_service import get_goal_with_projection
from models.book import Book
from models.reading_log import ReadingLog


def _build_reading_summary(db: Session, user_id: int) -> dict:
    overview = get_reading_overview(db, user_id)
    monthly = get_monthly_stats(db, user_id)
    diversity = get_diversity_metrics(db, user_id)
    speed = get_speed_metrics(db, user_id)
    ratings = get_rating_stats(db, user_id)
    goal = get_goal_with_projection(db, user_id)

    # Get recent books for context
    recent_logs = db.query(ReadingLog).filter(
        ReadingLog.user_id == user_id,
        ReadingLog.status == "finished",
        ReadingLog.rating.isnot(None),
    ).order_by(ReadingLog.finish_date.desc()).limit(10).all()

    books_map = {b.id: b for b in db.query(Book).filter(Book.user_id == user_id).all()}
    recent_books = []
    for l in recent_logs:
        book = books_map.get(l.book_id)
        if book:
            recent_books.append({
                "title": book.title,
                "author": book.author,
                "genre": book.genre,
                "rating": l.rating,
            })

    return {
        "overview": overview,
        "monthly": monthly,
        "diversity": diversity,
        "speed": {k: v for k, v in speed.items() if k != "books_with_speed"},
        "ratings": ratings,
        "goal": goal,
        "recent_books": recent_books,
    }


async def get_mood_recommendations(db: Session, user_id: int, mood: str) -> dict:
    summary = _build_reading_summary(db, user_id)

    prompt = f"""You are a book recommendation expert. Based on this reader's history and mood, recommend 5 books.

Reader's mood: "{mood}"

Reading data:
- Top rated genres: {json.dumps(summary['ratings'].get('avg_by_genre', {}))}
- Genre distribution: {json.dumps(summary['diversity'].get('genre_distribution', {}))}
- Recent books (title, author, genre, rating): {json.dumps(summary['recent_books'])}
- Average rating: {summary['overview'].get('avg_rating', 0)}

Respond ONLY with valid JSON (no markdown, no code blocks):
{{
  "recommendations": [
    {{
      "title": "Book Title",
      "author": "Author Name",
      "description": "One-line description",
      "reason": "Why this matches their mood and reading history"
    }}
  ]
}}"""

    response = await call_llm(prompt)

    try:
        # Strip markdown code blocks if present
        cleaned = response.strip()
        if cleaned.startswith("```"):
            cleaned = cleaned.split("\n", 1)[1] if "\n" in cleaned else cleaned
            cleaned = cleaned.rsplit("```", 1)[0]
        data = json.loads(cleaned)
        return {"mood": mood, "recommendations": data.get("recommendations", [])}
    except (json.JSONDecodeError, KeyError):
        return {"mood": mood, "recommendations": [{"title": "Error", "author": "", "description": response[:200], "reason": "Could not parse LLM response"}]}


async def get_wrapped_narrative(db: Session, user_id: int, year: int) -> dict:
    summary = _build_reading_summary(db, user_id)

    prompt = f"""Write a 250-word "Reading Wrapped" narrative for {year} in an upbeat, Spotify Wrapped-style tone.

Stats:
- Books read: {summary['overview']['finished']}
- Total pages: {summary['overview']['total_pages_read']}
- Average rating: {summary['overview']['avg_rating']}
- Genre diversity score: {summary['diversity']['genre_diversity_score']}/100
- Genre breakdown: {json.dumps(summary['diversity']['genre_distribution'])}
- Reading speed trend: {summary['speed'].get('speed_trend', 'stable')}
- Current streak: {summary['overview']['current_streak_weeks']} weeks
- Top rated books: {json.dumps(summary['recent_books'][:3])}
- Goal: {summary['goal'].get('books_completed', 0)}/{summary['goal'].get('target_books', 12)}

Celebrate achievements, highlight interesting patterns, and end with a teaser for what to read next year.
Write in second person ("You read..."). Be fun and encouraging."""

    narrative = await call_llm(prompt)

    return {
        "year": year,
        "stats": summary["overview"],
        "narrative": narrative,
    }


async def answer_reading_qa(db: Session, user_id: int, question: str) -> dict:
    summary = _build_reading_summary(db, user_id)

    prompt = f"""You are a reading analytics assistant. Answer the user's question using ONLY the reading data provided below. Be specific and reference actual numbers.

Reading Data:
{json.dumps(summary, indent=2, default=str)}

User Question: {question}

Give a helpful, concise answer."""

    answer = await call_llm(prompt)

    return {"question": question, "answer": answer}
