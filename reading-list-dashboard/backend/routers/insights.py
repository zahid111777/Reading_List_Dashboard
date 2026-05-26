from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
from models.user import User
from schemas.llm import MoodRecommendRequest, QARequest
from services.auth_service import get_current_user
from services.insight_service import get_mood_recommendations, get_wrapped_narrative, answer_reading_qa

router = APIRouter(prefix="/insights", tags=["AI Insights"])


@router.post("/recommend")
async def recommend(req: MoodRecommendRequest, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return await get_mood_recommendations(db, current_user.id, req.mood)


@router.post("/wrapped/{year}")
async def wrapped(year: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return await get_wrapped_narrative(db, current_user.id, year)


@router.post("/qa")
async def qa(req: QARequest, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return await answer_reading_qa(db, current_user.id, req.question)
