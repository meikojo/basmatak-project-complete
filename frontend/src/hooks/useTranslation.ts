import { useApp } from '../contexts/AppContext';

const translations = {
  ar: {
    home: 'الرئيسية',
    quizzes: 'الاختبارات',
    lifePlanner: 'مخطط الحياة',
    dashboard: 'لوحة التحكم',
    login: 'تسجيل الدخول',
    logout: 'تسجيل الخروج',
    
    loading: 'جاري التحميل...',
    error: 'حدث خطأ',
    success: 'تم بنجاح',
    save: 'حفظ',
    cancel: 'إلغاء',
    delete: 'حذف',
    edit: 'تعديل',
    create: 'إنشاء',
    back: 'رجوع',
    next: 'التالي',
    previous: 'السابق',
    submit: 'إرسال',
    share: 'مشاركة',
    
    takeQuiz: 'خذ الاختبار',
    quizResult: 'نتيجة الاختبار',
    yourPersonality: 'شخصيتك هي',
    shareResult: 'شارك النتيجة',
    retakeQuiz: 'إعادة الاختبار',
    
    lifePlannerTitle: 'مخطط الحياة بالذكاء الاصطناعي',
    lifePlannerDescription: 'احصل على خطة حياة مخصصة بناءً على أهدافك وطموحاتك',
    enterGoals: 'أدخل أهدافك وطموحاتك',
    generatePlan: 'إنشاء الخطة',
    yourLifePlan: 'خطة حياتك',
    
    signInWithGoogle: 'تسجيل الدخول بجوجل',
    welcome: 'مرحباً',
    
    adminDashboard: 'لوحة تحكم الإدارة',
    manageQuizzes: 'إدارة الاختبارات',
    siteSettings: 'إعدادات الموقع',
    createQuiz: 'إنشاء اختبار جديد',
    
    lightMode: 'الوضع الفاتح',
    darkMode: 'الوضع الداكن',
    
    arabic: 'العربية',
    english: 'English',
  },
  en: {
    home: 'Home',
    quizzes: 'Quizzes',
    lifePlanner: 'Life Planner',
    dashboard: 'Dashboard',
    login: 'Login',
    logout: 'Logout',
    
    loading: 'Loading...',
    error: 'An error occurred',
    success: 'Success',
    save: 'Save',
    cancel: 'Cancel',
    delete: 'Delete',
    edit: 'Edit',
    create: 'Create',
    back: 'Back',
    next: 'Next',
    previous: 'Previous',
    submit: 'Submit',
    share: 'Share',
    
    takeQuiz: 'Take Quiz',
    quizResult: 'Quiz Result',
    yourPersonality: 'Your personality is',
    shareResult: 'Share Result',
    retakeQuiz: 'Retake Quiz',
    
    lifePlannerTitle: 'AI Life Planner',
    lifePlannerDescription: 'Get a personalized life plan based on your goals and aspirations',
    enterGoals: 'Enter your goals and aspirations',
    generatePlan: 'Generate Plan',
    yourLifePlan: 'Your Life Plan',
    
    signInWithGoogle: 'Sign in with Google',
    welcome: 'Welcome',
    
    adminDashboard: 'Admin Dashboard',
    manageQuizzes: 'Manage Quizzes',
    siteSettings: 'Site Settings',
    createQuiz: 'Create New Quiz',
    
    lightMode: 'Light Mode',
    darkMode: 'Dark Mode',
    
    arabic: 'العربية',
    english: 'English',
  },
};

export function useTranslation() {
  const { state } = useApp();
  
  const t = (key: keyof typeof translations.ar): string => {
    return translations[state.language][key] || key;
  };
  
  return { t, language: state.language };
}
