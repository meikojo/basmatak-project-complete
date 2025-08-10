import google.generativeai as genai
import os
import json
import requests
from typing import Dict, List, Any
from .schemas import QuizGenerationRequest, QuizGenerationResponse, QuizCreate, QuestionCreate, PersonalityCreate, AnswerCreate
from dotenv import load_dotenv

load_dotenv()

class AIService:
    def __init__(self):
        self.api_key = os.getenv("GEMINI_API_KEY")
        if not self.api_key:
            raise ValueError("GEMINI_API_KEY not found in environment variables")
        
        genai.configure(api_key=self.api_key)
        self.model = genai.GenerativeModel('gemini-1.5-flash')
        self.vision_model = genai.GenerativeModel('gemini-1.5-flash')

    async def generate_quiz_content(self, request: QuizGenerationRequest) -> Dict[str, Any]:
        """Generate complete quiz content including questions, answers, and personalities"""
        
        prompt = f"""
        Create a comprehensive personality quiz in both Arabic and English based on the following:
        
        Idea: {request.idea}
        Description: {request.description}
        Keywords: {request.keywords}
        Primary Language: {request.language}
        
        Generate a JSON response with the following structure:
        {{
            "quiz": {{
                "title_ar": "Arabic title",
                "title_en": "English title",
                "description_ar": "Arabic description",
                "description_en": "English description",
                "seo_title_ar": "SEO optimized Arabic title",
                "seo_title_en": "SEO optimized English title",
                "seo_description_ar": "SEO Arabic description",
                "seo_description_en": "SEO English description"
            }},
            "personalities": [
                {{
                    "name_ar": "Arabic personality name",
                    "name_en": "English personality name",
                    "description_ar": "Detailed Arabic description",
                    "description_en": "Detailed English description",
                    "traits_ar": ["trait1", "trait2", "trait3"],
                    "traits_en": ["trait1", "trait2", "trait3"],
                    "advice_ar": "Life advice in Arabic",
                    "advice_en": "Life advice in English"
                }}
            ],
            "questions": [
                {{
                    "question_text_ar": "Arabic question",
                    "question_text_en": "English question",
                    "order_index": 1,
                    "answers": [
                        {{
                            "answer_text_ar": "Arabic answer",
                            "answer_text_en": "English answer",
                            "personality_weights": {{"personality_0": 0.8, "personality_1": 0.2}},
                            "order_index": 1
                        }}
                    ]
                }}
            ]
        }}
        
        Requirements:
        - Create exactly 4-6 distinct personalities
        - Generate 8-12 engaging questions
        - Each question should have 3-4 answer options
        - Personality weights should sum to 1.0 for each answer
        - Content should be culturally appropriate for Arabic speakers
        - Make it engaging and shareable on social media
        - Focus on personal growth and self-discovery
        """
        
        try:
            response = self.model.generate_content(prompt)
            content = response.text
            
            if "```json" in content:
                content = content.split("```json")[1].split("```")[0]
            elif "```" in content:
                content = content.split("```")[1].split("```")[0]
            
            quiz_data = json.loads(content.strip())
            return quiz_data
            
        except Exception as e:
            print(f"Error generating quiz content: {e}")
            return self._get_fallback_quiz_content(request)

    async def generate_cover_image_prompt(self, quiz_title: str, description: str) -> str:
        """Generate a prompt for creating quiz cover images"""
        
        prompt = f"""
        Create a detailed image generation prompt for a quiz cover image based on:
        Title: {quiz_title}
        Description: {description}
        
        The prompt should describe:
        - A modern, clean, and engaging visual style
        - Colors that match the Basmatak brand (#2C3E50, #18BC9C)
        - Elements that represent personal growth and self-discovery
        - Arabic/Middle Eastern cultural elements if appropriate
        - Professional and trustworthy appearance
        - Mobile-friendly composition
        
        Return only the image generation prompt, no additional text.
        """
        
        try:
            response = self.model.generate_content(prompt)
            return response.text.strip()
        except Exception as e:
            print(f"Error generating image prompt: {e}")
            return "Modern personality quiz cover image with teal and blue colors, clean design, personal growth theme"

    async def generate_life_plan(self, user_input: str, language: str = "ar") -> Dict[str, str]:
        """Generate personalized life plan based on user input"""
        
        if language == "ar":
            prompt = f"""
            أنت مستشار تطوير شخصي خبير. بناءً على المعلومات التالية من المستخدم، قم بإنشاء خطة حياة شخصية مفصلة:
            
            معلومات المستخدم: {user_input}
            
            يرجى تقديم:
            1. تحليل شخصي للوضع الحالي
            2. أهداف قصيرة المدى (3-6 أشهر)
            3. أهداف متوسطة المدى (1-2 سنة)
            4. أهداف طويلة المدى (3-5 سنوات)
            5. خطوات عملية محددة
            6. نصائح للتحفيز والاستمرارية
            7. طرق قياس التقدم
            
            اجعل الخطة ملهمة وعملية وقابلة للتطبيق.
            """
        else:
            prompt = f"""
            You are an expert personal development coach. Based on the following user information, create a detailed personal life plan:
            
            User Information: {user_input}
            
            Please provide:
            1. Personal analysis of current situation
            2. Short-term goals (3-6 months)
            3. Medium-term goals (1-2 years)
            4. Long-term goals (3-5 years)
            5. Specific actionable steps
            6. Motivation and consistency tips
            7. Progress measurement methods
            
            Make the plan inspiring, practical, and actionable.
            """
        
        try:
            response = self.model.generate_content(prompt)
            
            ar_response = response.text if language == "ar" else ""
            en_response = response.text if language == "en" else ""
            
            if language == "ar":
                en_prompt = f"""
                Translate and adapt the following Arabic life plan to English, maintaining the same structure and advice:
                {response.text}
                """
                en_response_obj = self.model.generate_content(en_prompt)
                en_response = en_response_obj.text
            else:
                ar_prompt = f"""
                ترجم وتكييف خطة الحياة التالية إلى العربية، مع الحفاظ على نفس الهيكل والنصائح:
                {response.text}
                """
                ar_response_obj = self.model.generate_content(ar_prompt)
                ar_response = ar_response_obj.text
            
            return {
                "ar": ar_response,
                "en": en_response
            }
            
        except Exception as e:
            print(f"Error generating life plan: {e}")
            return {
                "ar": "عذراً، حدث خطأ في إنشاء خطة الحياة. يرجى المحاولة مرة أخرى.",
                "en": "Sorry, there was an error generating your life plan. Please try again."
            }

    def _get_fallback_quiz_content(self, request: QuizGenerationRequest) -> Dict[str, Any]:
        """Fallback quiz content when AI generation fails"""
        return {
            "quiz": {
                "title_ar": f"اختبار شخصية: {request.idea}",
                "title_en": f"Personality Quiz: {request.idea}",
                "description_ar": f"اكتشف شخصيتك من خلال هذا الاختبار المثير: {request.description}",
                "description_en": f"Discover your personality through this exciting quiz: {request.description}",
                "seo_title_ar": f"اختبار شخصية {request.idea} - اكتشف نفسك",
                "seo_title_en": f"{request.idea} Personality Quiz - Discover Yourself",
                "seo_description_ar": f"اختبار شخصية مجاني لاكتشاف {request.idea}. {request.description}",
                "seo_description_en": f"Free personality quiz to discover {request.idea}. {request.description}"
            },
            "personalities": [
                {
                    "name_ar": "الشخصية الأولى",
                    "name_en": "First Personality",
                    "description_ar": "وصف تفصيلي للشخصية الأولى",
                    "description_en": "Detailed description of the first personality",
                    "traits_ar": ["صفة 1", "صفة 2", "صفة 3"],
                    "traits_en": ["Trait 1", "Trait 2", "Trait 3"],
                    "advice_ar": "نصائح للتطوير الشخصي",
                    "advice_en": "Personal development advice"
                }
            ],
            "questions": [
                {
                    "question_text_ar": "ما هو السؤال الأول؟",
                    "question_text_en": "What is the first question?",
                    "order_index": 1,
                    "answers": [
                        {
                            "answer_text_ar": "الإجابة الأولى",
                            "answer_text_en": "First answer",
                            "personality_weights": {"personality_0": 1.0},
                            "order_index": 1
                        }
                    ]
                }
            ]
        }

ai_service = AIService()
