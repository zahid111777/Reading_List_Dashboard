from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
from models.user import User
from services.auth_service import get_current_user
from services.reading_analytics_service import (
    get_reading_overview, get_monthly_stats, get_rating_stats, get_currently_reading,
)
from services.diversity_service import get_diversity_metrics
from services.speed_service import get_speed_metrics

router = APIRouter(prefix="/analytics", tags=["Analytics"])


@router.get("/overview")
def analytics_overview(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return get_reading_overview(db, current_user.id)


@router.get("/monthly")
def analytics_monthly(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return get_monthly_stats(db, current_user.id)


@router.get("/diversity")
def analytics_diversity(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return get_diversity_metrics(db, current_user.id)


@router.get("/speed")
def analytics_speed(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return get_speed_metrics(db, current_user.id)


@router.get("/ratings")
def analytics_ratings(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return get_rating_stats(db, current_user.id)


@router.get("/currently-reading")
def analytics_currently_reading(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return get_currently_reading(db, current_user.id)
