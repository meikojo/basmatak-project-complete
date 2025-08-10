from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from ..database import get_db
from ..schemas import (
    QuizGenerationRequest, QuizGenerationResponse, 
    SiteSettings, SiteSettingsUpdate,
    Quiz, Question, Personality
)
from ..auth import get_admin_user
from ..schemas import User as UserSchema
from ..ai_service import ai_service
from .. import crud

router = APIRouter(prefix="/admin", tags=["admin"])

@router.post("/generate-quiz", response_model=dict)
async def generate_quiz(
    request: QuizGenerationRequest,
    db: Session = Depends(get_db),
    admin_user: UserSchema = Depends(get_admin_user)
):
    """Generate quiz content using AI"""
    try:
        quiz_data = await ai_service.generate_quiz_content(request)
        
        quiz_create = crud.create_quiz(db, quiz_data["quiz"])
        
        personalities = []
        for personality_data in quiz_data["personalities"]:
            personality = crud.create_personality(db, personality_data, quiz_create.id)
            personalities.append(personality)
        
        questions = []
        for question_data in quiz_data["questions"]:
            question = crud.create_question(db, question_data, quiz_create.id)
            questions.append(question)
        
        cover_prompt = await ai_service.generate_cover_image_prompt(
            quiz_create.title_en, 
            quiz_create.description_en
        )
        
        return {
            "quiz": quiz_create,
            "personalities": personalities,
            "questions": questions,
            "cover_image_prompt": cover_prompt,
            "message": "Quiz generated successfully"
        }
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to generate quiz: {str(e)}"
        )

@router.get("/site-settings", response_model=SiteSettings)
async def get_site_settings(
    db: Session = Depends(get_db),
    admin_user: UserSchema = Depends(get_admin_user)
):
    """Get site settings"""
    settings = crud.get_site_settings(db)
    if not settings:
        default_settings = SiteSettingsUpdate()
        settings = crud.update_site_settings(db, default_settings)
    return settings

@router.put("/site-settings", response_model=SiteSettings)
async def update_site_settings(
    settings_update: SiteSettingsUpdate,
    db: Session = Depends(get_db),
    admin_user: UserSchema = Depends(get_admin_user)
):
    """Update site settings"""
    settings = crud.update_site_settings(db, settings_update)
    return settings

@router.get("/quizzes", response_model=List[Quiz])
async def get_all_quizzes_admin(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    admin_user: UserSchema = Depends(get_admin_user)
):
    """Get all quizzes including inactive ones (admin only)"""
    return crud.get_quizzes(db, skip=skip, limit=limit, active_only=False)

@router.post("/daily-content-generation")
async def daily_content_generation(
    db: Session = Depends(get_db)
):
    """Daily cron job endpoint for automated content generation"""
    try:
        import random
        
        quiz_ideas = [
            {
                "idea": "اكتشف نوع شخصيتك في العمل",
                "description": "اختبار لمعرفة أسلوبك في العمل والقيادة",
                "keywords": "شخصية، عمل، قيادة، مهنة"
            },
            {
                "idea": "ما هو أسلوب تعلمك المفضل؟",
                "description": "اكتشف الطريقة الأمثل لتعلم مهارات جديدة",
                "keywords": "تعلم، تعليم، مهارات، دراسة"
            },
            {
                "idea": "اكتشف نمط حياتك المثالي",
                "description": "اختبار لمعرفة أسلوب الحياة الذي يناسبك",
                "keywords": "حياة، نمط، أسلوب، شخصية"
            }
        ]
        
        selected_idea = random.choice(quiz_ideas)
        request = QuizGenerationRequest(**selected_idea, language="ar")
        
        quiz_data = await ai_service.generate_quiz_content(request)
        
        quiz_create = crud.create_quiz(db, quiz_data["quiz"])
        
        for personality_data in quiz_data["personalities"]:
            crud.create_personality(db, personality_data, quiz_create.id)
        
        for question_data in quiz_data["questions"]:
            crud.create_question(db, question_data, quiz_create.id)
        
        return {
            "message": "Daily content generated successfully",
            "quiz_id": quiz_create.id,
            "quiz_title": quiz_create.title_ar
        }
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to generate daily content: {str(e)}"
        )
