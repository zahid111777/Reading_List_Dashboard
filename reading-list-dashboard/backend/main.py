import sys
import os

# Add backend directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database import engine, Base
from models.user import User
from models.book import Book
from models.reading_log import ReadingLog
from models.reading_goal import ReadingGoal
from routers import auth, books, logs, goals, search, analytics, insights, export, settings, admin
from seed import seed

# Create all tables
Base.metadata.create_all(bind=engine)

# Seed demo data (no-op if already present)
seed()

app = FastAPI(
    title="Reading List Dashboard API",
    description="AI-Powered Reading List Dashboard",
    version="1.0.0",
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000", "http://localhost:3001", "http://127.0.0.1:3001"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register routers
app.include_router(auth.router)
app.include_router(books.router)
app.include_router(logs.router)
app.include_router(goals.router)
app.include_router(search.router)
app.include_router(analytics.router)
app.include_router(insights.router)
app.include_router(export.router)
app.include_router(settings.router)
app.include_router(admin.router)


@app.get("/")
def root():
    return {"message": "Reading List Dashboard API", "version": "1.0.0", "docs": "/docs"}
