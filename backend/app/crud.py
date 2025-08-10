from sqlalchemy.orm import Session
from sqlalchemy import desc
from typing import List, Optional, Dict, Any
from . import models
from . import schemas
import json

def get_user(db: Session, user_id: int) -> Optional[models.User]:
    return db.query(models.User).filter(models.User.id == user_id).first()

def get_user_by_email(db: Session, email: str) -> Optional[models.User]:
    return db.query(models.User).filter(models.User.email == email).first()

def get_user_by_google_id(db: Session, google_id: str) -> Optional[models.User]:
    return db.query(models.User).filter(models.User.google_id == google_id).first()

def create_user(db: Session, user: schemas.UserCreate) -> models.User:
    db_user = models.User(**user.dict())
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def update_user(db: Session, user_id: int, user_update: dict) -> Optional[models.User]:
    db_user = db.query(models.User).filter(models.User.id == user_id).first()
    if db_user:
        for key, value in user_update.items():
            setattr(db_user, key, value)
        db.commit()
        db.refresh(db_user)
    return db_user

def get_quiz(db: Session, quiz_id: int) -> Optional[models.Quiz]:
    return db.query(models.Quiz).filter(models.Quiz.id == quiz_id).first()

def get_quizzes(db: Session, skip: int = 0, limit: int = 100, active_only: bool = True) -> List[models.Quiz]:
    query = db.query(models.Quiz)
    if active_only:
        query = query.filter(models.Quiz.is_active == True)
    return query.order_by(desc(models.Quiz.created_at)).offset(skip).limit(limit).all()

def create_quiz(db: Session, quiz: schemas.QuizCreate) -> models.Quiz:
    db_quiz = models.Quiz(**quiz.dict())
    db.add(db_quiz)
    db.commit()
    db.refresh(db_quiz)
    return db_quiz

def update_quiz(db: Session, quiz_id: int, quiz_update: schemas.QuizUpdate) -> Optional[models.Quiz]:
    db_quiz = db.query(models.Quiz).filter(models.Quiz.id == quiz_id).first()
    if db_quiz:
        update_data = quiz_update.dict(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_quiz, key, value)
        db.commit()
        db.refresh(db_quiz)
    return db_quiz

def delete_quiz(db: Session, quiz_id: int) -> bool:
    db_quiz = db.query(models.Quiz).filter(models.Quiz.id == quiz_id).first()
    if db_quiz:
        db.delete(db_quiz)
        db.commit()
        return True
    return False

def create_question(db: Session, question: schemas.QuestionCreate, quiz_id: int) -> models.Question:
    question_data = question.dict(exclude={'answers'})
    db_question = models.Question(**question_data, quiz_id=quiz_id)
    db.add(db_question)
    db.commit()
    db.refresh(db_question)
    
    for answer_data in question.answers:
        create_answer(db, answer_data, db_question.id)
    
    return db_question

def get_quiz_questions(db: Session, quiz_id: int) -> List[models.Question]:
    return db.query(models.Question).filter(
        models.Question.quiz_id == quiz_id
    ).order_by(models.Question.order_index).all()

def create_answer(db: Session, answer: schemas.AnswerCreate, question_id: int) -> models.Answer:
    db_answer = models.Answer(**answer.dict(), question_id=question_id)
    db.add(db_answer)
    db.commit()
    db.refresh(db_answer)
    return db_answer

def create_personality(db: Session, personality: schemas.PersonalityCreate, quiz_id: int) -> models.Personality:
    db_personality = models.Personality(**personality.dict(), quiz_id=quiz_id)
    db.add(db_personality)
    db.commit()
    db.refresh(db_personality)
    return db_personality

def get_quiz_personalities(db: Session, quiz_id: int) -> List[models.Personality]:
    return db.query(models.Personality).filter(models.Personality.quiz_id == quiz_id).all()

def create_quiz_result(db: Session, result: schemas.QuizResultCreate, user_id: Optional[int] = None) -> models.QuizResult:
    personality_id = calculate_personality_result(db, result.quiz_id, result.answers_data)
    
    db_result = models.QuizResult(
        user_id=user_id,
        quiz_id=result.quiz_id,
        personality_id=personality_id,
        answers_data=result.answers_data,
        session_id=result.session_id
    )
    db.add(db_result)
    db.commit()
    db.refresh(db_result)
    return db_result

def get_user_quiz_results(db: Session, user_id: int, skip: int = 0, limit: int = 100) -> List[models.QuizResult]:
    return db.query(models.QuizResult).filter(
        models.QuizResult.user_id == user_id
    ).order_by(desc(models.QuizResult.created_at)).offset(skip).limit(limit).all()

def calculate_personality_result(db: Session, quiz_id: int, answers_data: Dict[str, Any]) -> int:
    """Calculate which personality matches best based on user answers"""
    personalities = get_quiz_personalities(db, quiz_id)
    questions = get_quiz_questions(db, quiz_id)
    
    personality_scores = {p.id: 0.0 for p in personalities}
    
    for question in questions:
        question_id_str = str(question.id)
        if question_id_str in answers_data:
            selected_answer_id = answers_data[question_id_str]
            
            for answer in question.answers:
                if answer.id == selected_answer_id:
                    if answer.personality_weights:
                        for i, personality in enumerate(personalities):
                            weight_key = f"personality_{i}"
                            if weight_key in answer.personality_weights:
                                personality_scores[personality.id] += answer.personality_weights[weight_key]
                    break
    
    if personality_scores:
        return max(personality_scores.items(), key=lambda x: x[1])[0]
    
    return personalities[0].id if personalities else personalities[0].id

def get_site_settings(db: Session) -> Optional[models.SiteSettings]:
    return db.query(models.SiteSettings).first()

def update_site_settings(db: Session, settings_update: schemas.SiteSettingsUpdate) -> models.SiteSettings:
    db_settings = db.query(models.SiteSettings).first()
    
    if not db_settings:
        db_settings = models.SiteSettings()
        db.add(db_settings)
    
    update_data = settings_update.dict(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_settings, key, value)
    
    db.commit()
    db.refresh(db_settings)
    return db_settings

def create_life_plan(db: Session, plan: schemas.LifePlanCreate, ai_response: Dict[str, str], user_id: Optional[int] = None) -> models.LifePlan:
    db_plan = models.LifePlan(
        user_id=user_id,
        session_id=plan.session_id,
        user_input_ar=plan.user_input_ar,
        user_input_en=plan.user_input_en,
        ai_response_ar=ai_response["ar"],
        ai_response_en=ai_response["en"]
    )
    db.add(db_plan)
    db.commit()
    db.refresh(db_plan)
    return db_plan

def get_user_life_plans(db: Session, user_id: int, skip: int = 0, limit: int = 10) -> List[models.LifePlan]:
    return db.query(models.LifePlan).filter(
        models.LifePlan.user_id == user_id
    ).order_by(desc(models.LifePlan.created_at)).offset(skip).limit(limit).all()
