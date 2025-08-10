from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import List, Optional

from ..database import get_db
from ..schemas import Quiz, QuizCreate, QuizUpdate, Question, QuizResult, QuizResultCreate
from ..auth import get_current_user, get_admin_user, generate_session_id
from ..schemas import User as UserSchema
from .. import crud

router = APIRouter(prefix="/quizzes", tags=["quizzes"])

@router.get("/", response_model=List[Quiz])
async def get_quizzes(
    skip: int = 0,
    limit: int = 100,
    active_only: bool = True,
    db: Session = Depends(get_db)
):
    """Get list of quizzes"""
    quizzes = crud.get_quizzes(db, skip=skip, limit=limit, active_only=active_only)
    return quizzes

@router.get("/{quiz_id}", response_model=Quiz)
async def get_quiz(quiz_id: int, db: Session = Depends(get_db)):
    """Get specific quiz by ID"""
    quiz = crud.get_quiz(db, quiz_id)
    if not quiz:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Quiz not found"
        )
    return quiz

@router.get("/{quiz_id}/questions", response_model=List[Question])
async def get_quiz_questions(quiz_id: int, db: Session = Depends(get_db)):
    """Get questions for a specific quiz"""
    quiz = crud.get_quiz(db, quiz_id)
    if not quiz:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Quiz not found"
        )
    
    questions = crud.get_quiz_questions(db, quiz_id)
    return questions

@router.post("/{quiz_id}/submit", response_model=QuizResult)
async def submit_quiz(
    quiz_id: int,
    result: QuizResultCreate,
    db: Session = Depends(get_db),
    current_user: Optional[UserSchema] = Depends(get_current_user)
):
    """Submit quiz answers and get result"""
    quiz = crud.get_quiz(db, quiz_id)
    if not quiz:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Quiz not found"
        )
    
    if not current_user and not result.session_id:
        result.session_id = generate_session_id()
    
    user_id = current_user.id if current_user else None
    quiz_result = crud.create_quiz_result(db, result, user_id)
    
    return quiz_result

@router.post("/", response_model=Quiz)
async def create_quiz(
    quiz: QuizCreate,
    db: Session = Depends(get_db),
    admin_user: UserSchema = Depends(get_admin_user)
):
    """Create new quiz (admin only)"""
    return crud.create_quiz(db, quiz)

@router.put("/{quiz_id}", response_model=Quiz)
async def update_quiz(
    quiz_id: int,
    quiz_update: QuizUpdate,
    db: Session = Depends(get_db),
    admin_user: UserSchema = Depends(get_admin_user)
):
    """Update quiz (admin only)"""
    quiz = crud.update_quiz(db, quiz_id, quiz_update)
    if not quiz:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Quiz not found"
        )
    return quiz

@router.delete("/{quiz_id}")
async def delete_quiz(
    quiz_id: int,
    db: Session = Depends(get_db),
    admin_user: UserSchema = Depends(get_admin_user)
):
    """Delete quiz (admin only)"""
    success = crud.delete_quiz(db, quiz_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Quiz not found"
        )
    return {"message": "Quiz deleted successfully"}
