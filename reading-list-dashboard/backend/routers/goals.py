from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from database import get_db
from models.user import User
from models.reading_goal import ReadingGoal
from schemas.goal import GoalCreate, GoalUpdate, GoalResponse
from services.auth_service import get_current_user
from services.goal_service import get_or_create_goal, update_goal_progress, get_goal_with_projection

router = APIRouter(prefix="/goals", tags=["Reading Goals"])


@router.post("", response_model=GoalResponse, status_code=201)
def create_goal(goal_data: GoalCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    existing = db.query(ReadingGoal).filter(
        ReadingGoal.user_id == current_user.id,
        ReadingGoal.year == goal_data.year,
    ).first()
    if existing:
        raise HTTPException(status_code=400, detail=f"Goal for {goal_data.year} already exists")

    goal = get_or_create_goal(db, current_user.id, goal_data.year, goal_data.target_books)
    update_goal_progress(db, current_user.id, goal_data.year)
    db.refresh(goal)
    return goal


@router.get("", response_model=List[GoalResponse])
def list_goals(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    goals = db.query(ReadingGoal).filter(ReadingGoal.user_id == current_user.id).order_by(ReadingGoal.year.desc()).all()
    for g in goals:
        update_goal_progress(db, current_user.id, g.year)
    return goals


@router.get("/projection")
def get_projection(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return get_goal_with_projection(db, current_user.id)


@router.put("/{goal_id}", response_model=GoalResponse)
def update_goal(goal_id: int, goal_data: GoalUpdate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    goal = db.query(ReadingGoal).filter(ReadingGoal.id == goal_id, ReadingGoal.user_id == current_user.id).first()
    if not goal:
        raise HTTPException(status_code=404, detail="Goal not found")

    if goal_data.target_books is not None:
        goal.target_books = goal_data.target_books

    db.commit()
    update_goal_progress(db, current_user.id, goal.year)
    db.refresh(goal)
    return goal
