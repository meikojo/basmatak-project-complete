export interface User {
  id: number;
  email: string;
  name: string;
  google_id?: string;
  profile_picture?: string;
  is_admin: boolean;
  created_at: string;
}

export interface Quiz {
  id: number;
  title_ar: string;
  title_en: string;
  description_ar: string;
  description_en: string;
  cover_image: string;
  is_active: boolean;
  created_at: string;
  questions?: Question[];
}

export interface Question {
  id: number;
  quiz_id: number;
  question_ar: string;
  question_en: string;
  order: number;
  answers: Answer[];
}

export interface Answer {
  id: number;
  question_id: number;
  answer_ar: string;
  answer_en: string;
  personality_weights: Record<string, number>;
}

export interface Personality {
  id: number;
  quiz_id: number;
  name_ar: string;
  name_en: string;
  description_ar: string;
  description_en: string;
  image_url: string;
}

export interface QuizResult {
  id: number;
  quiz_id: number;
  user_id?: number;
  session_id?: string;
  personality_id: number;
  answers: Record<string, number>;
  created_at: string;
  personality: Personality;
}

export interface LifePlan {
  id: number;
  user_id?: number;
  session_id?: string;
  user_input_ar?: string;
  user_input_en?: string;
  plan_ar: string;
  plan_en: string;
  created_at: string;
}

export interface SiteSettings {
  id: number;
  site_name_ar: string;
  site_name_en: string;
  logo_url?: string;
  meta_title_ar: string;
  meta_title_en: string;
  meta_description_ar: string;
  meta_description_en: string;
  meta_keywords_ar: string;
  meta_keywords_en: string;
  google_adsense_code?: string;
  video_ad_frequency: number;
}

export type Language = 'ar' | 'en';
export type Theme = 'light' | 'dark';
