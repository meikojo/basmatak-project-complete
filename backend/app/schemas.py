from pydantic import BaseModel, EmailStr
from typing import Optional, List, Dict, Any
from datetime import datetime

class UserBase(BaseModel):
    email: EmailStr
    name: str
    preferred_language: Optional[str] = "ar"
    theme_preference: Optional[str] = "light"

class UserCreate(UserBase):
    google_id: str
    profile_picture: Optional[str] = None

class User(UserBase):
    id: int
    google_id: Optional[str]
    profile_picture: Optional[str]
    is_admin: bool
    created_at: datetime
    
    class Config:
        from_attributes = True

class QuizBase(BaseModel):
    title_ar: str
    title_en: str
    description_ar: Optional[str] = None
    description_en: Optional[str] = None
    keywords: Optional[str] = None
    seo_title_ar: Optional[str] = None
    seo_title_en: Optional[str] = None
    seo_description_ar: Optional[str] = None
    seo_description_en: Optional[str] = None

class QuizCreate(QuizBase):
    pass

class QuizUpdate(BaseModel):
    title_ar: Optional[str] = None
    title_en: Optional[str] = None
    description_ar: Optional[str] = None
    description_en: Optional[str] = None
    keywords: Optional[str] = None
    is_active: Optional[bool] = None
    seo_title_ar: Optional[str] = None
    seo_title_en: Optional[str] = None
    seo_description_ar: Optional[str] = None
    seo_description_en: Optional[str] = None

class Quiz(QuizBase):
    id: int
    cover_image_url: Optional[str]
    is_active: bool
    created_at: datetime
    
    class Config:
        from_attributes = True

class AnswerBase(BaseModel):
    answer_text_ar: str
    answer_text_en: str
    personality_weights: Dict[str, float]
    order_index: int

class AnswerCreate(AnswerBase):
    pass

class Answer(AnswerBase):
    id: int
    question_id: int
    
    class Config:
        from_attributes = True

class QuestionBase(BaseModel):
    question_text_ar: str
    question_text_en: str
    order_index: int

class QuestionCreate(QuestionBase):
    answers: List[AnswerCreate]

class Question(QuestionBase):
    id: int
    quiz_id: int
    answers: List[Answer] = []
    
    class Config:
        from_attributes = True

class PersonalityBase(BaseModel):
    name_ar: str
    name_en: str
    description_ar: str
    description_en: str
    traits_ar: List[str]
    traits_en: List[str]
    advice_ar: Optional[str] = None
    advice_en: Optional[str] = None

class PersonalityCreate(PersonalityBase):
    pass

class Personality(PersonalityBase):
    id: int
    quiz_id: int
    image_url: Optional[str]
    created_at: datetime
    
    class Config:
        from_attributes = True

class QuizResultCreate(BaseModel):
    quiz_id: int
    answers_data: Dict[str, Any]
    session_id: Optional[str] = None

class QuizResult(BaseModel):
    id: int
    quiz_id: int
    personality_id: int
    answers_data: Dict[str, Any]
    created_at: datetime
    personality: Personality
    
    class Config:
        from_attributes = True

class SiteSettingsUpdate(BaseModel):
    site_name_ar: Optional[str] = None
    site_name_en: Optional[str] = None
    logo_url: Optional[str] = None
    meta_title_ar: Optional[str] = None
    meta_title_en: Optional[str] = None
    meta_description_ar: Optional[str] = None
    meta_description_en: Optional[str] = None
    meta_keywords: Optional[str] = None
    google_adsense_header: Optional[str] = None
    google_adsense_sidebar: Optional[str] = None
    google_adsense_after_result: Optional[str] = None
    video_interstitial_frequency: Optional[int] = None

class SiteSettings(BaseModel):
    id: int
    site_name_ar: str
    site_name_en: str
    logo_url: Optional[str]
    meta_title_ar: Optional[str]
    meta_title_en: Optional[str]
    meta_description_ar: Optional[str]
    meta_description_en: Optional[str]
    meta_keywords: Optional[str]
    google_adsense_header: Optional[str]
    google_adsense_sidebar: Optional[str]
    google_adsense_after_result: Optional[str]
    video_interstitial_frequency: int
    
    class Config:
        from_attributes = True

class LifePlanCreate(BaseModel):
    user_input_ar: Optional[str] = None
    user_input_en: Optional[str] = None
    session_id: Optional[str] = None

class LifePlan(BaseModel):
    id: int
    user_input_ar: Optional[str]
    user_input_en: Optional[str]
    ai_response_ar: str
    ai_response_en: str
    goals: Optional[Dict[str, Any]]
    created_at: datetime
    
    class Config:
        from_attributes = True

class QuizGenerationRequest(BaseModel):
    idea: str
    description: str
    keywords: str
    language: str = "ar"

class QuizGenerationResponse(BaseModel):
    quiz: QuizCreate
    questions: List[QuestionCreate]
    personalities: List[PersonalityCreate]
    cover_image_url: str
