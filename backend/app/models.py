from sqlalchemy import Column, Integer, String, Text, Boolean, DateTime, ForeignKey, JSON
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from .database import Base

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(255), unique=True, index=True, nullable=False)
    name = Column(String(255), nullable=False)
    google_id = Column(String(255), unique=True, index=True)
    profile_picture = Column(String(500))
    is_admin = Column(Boolean, default=False)
    preferred_language = Column(String(10), default="ar")
    theme_preference = Column(String(10), default="light")
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    quiz_results = relationship("QuizResult", back_populates="user")

class Quiz(Base):
    __tablename__ = "quizzes"
    
    id = Column(Integer, primary_key=True, index=True)
    title_ar = Column(String(255), nullable=False)
    title_en = Column(String(255), nullable=False)
    description_ar = Column(Text)
    description_en = Column(Text)
    cover_image_url = Column(String(500))
    keywords = Column(String(500))
    is_active = Column(Boolean, default=True)
    seo_title_ar = Column(String(255))
    seo_title_en = Column(String(255))
    seo_description_ar = Column(Text)
    seo_description_en = Column(Text)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    questions = relationship("Question", back_populates="quiz", cascade="all, delete-orphan")
    personalities = relationship("Personality", back_populates="quiz", cascade="all, delete-orphan")
    quiz_results = relationship("QuizResult", back_populates="quiz")

class Question(Base):
    __tablename__ = "questions"
    
    id = Column(Integer, primary_key=True, index=True)
    quiz_id = Column(Integer, ForeignKey("quizzes.id"), nullable=False)
    question_text_ar = Column(Text, nullable=False)
    question_text_en = Column(Text, nullable=False)
    order_index = Column(Integer, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    quiz = relationship("Quiz", back_populates="questions")
    answers = relationship("Answer", back_populates="question", cascade="all, delete-orphan")

class Answer(Base):
    __tablename__ = "answers"
    
    id = Column(Integer, primary_key=True, index=True)
    question_id = Column(Integer, ForeignKey("questions.id"), nullable=False)
    answer_text_ar = Column(Text, nullable=False)
    answer_text_en = Column(Text, nullable=False)
    personality_weights = Column(JSON)  # Store personality scoring weights
    order_index = Column(Integer, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    question = relationship("Question", back_populates="answers")

class Personality(Base):
    __tablename__ = "personalities"
    
    id = Column(Integer, primary_key=True, index=True)
    quiz_id = Column(Integer, ForeignKey("quizzes.id"), nullable=False)
    name_ar = Column(String(255), nullable=False)
    name_en = Column(String(255), nullable=False)
    description_ar = Column(Text, nullable=False)
    description_en = Column(Text, nullable=False)
    traits_ar = Column(JSON)  # List of traits in Arabic
    traits_en = Column(JSON)  # List of traits in English
    advice_ar = Column(Text)
    advice_en = Column(Text)
    image_url = Column(String(500))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    quiz = relationship("Quiz", back_populates="personalities")
    quiz_results = relationship("QuizResult", back_populates="personality")

class QuizResult(Base):
    __tablename__ = "quiz_results"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=True)  # Nullable for anonymous users
    quiz_id = Column(Integer, ForeignKey("quizzes.id"), nullable=False)
    personality_id = Column(Integer, ForeignKey("personalities.id"), nullable=False)
    answers_data = Column(JSON)  # Store user's answers
    session_id = Column(String(255))  # For anonymous users
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    user = relationship("User", back_populates="quiz_results")
    quiz = relationship("Quiz", back_populates="quiz_results")
    personality = relationship("Personality", back_populates="quiz_results")

class SiteSettings(Base):
    __tablename__ = "site_settings"
    
    id = Column(Integer, primary_key=True, index=True)
    site_name_ar = Column(String(255), default="بصمتك")
    site_name_en = Column(String(255), default="Basmatak")
    logo_url = Column(String(500))
    meta_title_ar = Column(String(255))
    meta_title_en = Column(String(255))
    meta_description_ar = Column(Text)
    meta_description_en = Column(Text)
    meta_keywords = Column(String(500))
    google_adsense_header = Column(Text)
    google_adsense_sidebar = Column(Text)
    google_adsense_after_result = Column(Text)
    video_interstitial_frequency = Column(Integer, default=1)  # Times per session
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

class LifePlan(Base):
    __tablename__ = "life_plans"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    session_id = Column(String(255))  # For anonymous users
    user_input_ar = Column(Text)
    user_input_en = Column(Text)
    ai_response_ar = Column(Text, nullable=False)
    ai_response_en = Column(Text, nullable=False)
    goals = Column(JSON)  # Structured goals data
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    user = relationship("User")
