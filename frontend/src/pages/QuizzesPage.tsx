import { useState, useEffect } from 'react';
import { useTranslation } from '../hooks/useTranslation';
import { Quiz } from '../types';
import api from '../lib/api';
import toast from 'react-hot-toast';

export function QuizzesPage() {
  const { t } = useTranslation();
  const [quizzes, setQuizzes] = useState<Quiz[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchQuizzes();
  }, []);

  const fetchQuizzes = async () => {
    try {
      const response = await api.get('/quizzes/');
      setQuizzes(response.data);
    } catch (error) {
      toast.error(t('error'));
      console.error('Error fetching quizzes:', error);
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="animate-spin rounded-full h-32 w-32 border-b-2 border-accent"></div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-light-bg dark:bg-dark-bg py-12">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="text-center mb-12">
          <h1 className="text-4xl md:text-5xl font-bold text-primary dark:text-accent font-arabic mb-4">
            اختبارات الشخصية
          </h1>
          <p className="text-xl text-light-muted dark:text-dark-muted font-arabic max-w-3xl mx-auto">
            اكتشف جوانب مختلفة من شخصيتك من خلال اختباراتنا المتنوعة والمدعومة بالذكاء الاصطناعي
          </p>
        </div>

        {quizzes.length === 0 ? (
          <div className="text-center py-12">
            <div className="w-24 h-24 bg-accent/10 rounded-full flex items-center justify-center mx-auto mb-4">
              <svg className="w-12 h-12 text-accent" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9.663 17h4.673M12 3v1m6.364 1.636l-.707.707M21 12h-1M4 12H3m3.343-5.657l-.707-.707m2.828 9.9a5 5 0 117.072 0l-.548.547A3.374 3.374 0 0014 18.469V19a2 2 0 11-4 0v-.531c0-.895-.356-1.754-.988-2.386l-.548-.547z" />
              </svg>
            </div>
            <h3 className="text-xl font-semibold text-primary dark:text-accent font-arabic mb-2">
              لا توجد اختبارات متاحة حالياً
            </h3>
            <p className="text-light-muted dark:text-dark-muted font-arabic">
              سيتم إضافة اختبارات جديدة قريباً
            </p>
          </div>
        ) : (
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
            {quizzes.map((quiz) => (
              <div
                key={quiz.id}
                className="bg-light-surface dark:bg-dark-surface rounded-lg shadow-lg hover:shadow-xl transition-all duration-300 transform hover:scale-105 overflow-hidden"
              >
                <div className="aspect-w-16 aspect-h-9">
                  <img
                    src={quiz.cover_image || '/placeholder-quiz.jpg'}
                    alt={quiz.title_ar}
                    className="w-full h-48 object-cover"
                  />
                </div>
                <div className="p-6">
                  <h3 className="text-xl font-semibold text-primary dark:text-accent font-arabic mb-3">
                    {quiz.title_ar}
                  </h3>
                  <p className="text-light-muted dark:text-dark-muted font-arabic mb-4">
                    {quiz.description_ar}
                  </p>
                  <a
                    href={`/quiz/${quiz.id}`}
                    className="w-full bg-accent hover:bg-accent-600 text-white py-3 px-4 rounded-lg font-semibold transition-colors duration-300 font-arabic text-center block"
                  >
                    {t('takeQuiz')}
                  </a>
                </div>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  );
}
