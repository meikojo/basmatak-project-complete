import { useState, useEffect } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { useTranslation } from '../hooks/useTranslation';
import { Quiz, Question, QuizResult } from '../types';
import api from '../lib/api';
import toast from 'react-hot-toast';

export function QuizPage() {
  const { id } = useParams<{ id: string }>();
  const navigate = useNavigate();
  const { t } = useTranslation();
  
  const [quiz, setQuiz] = useState<Quiz | null>(null);
  const [questions, setQuestions] = useState<Question[]>([]);
  const [currentQuestionIndex, setCurrentQuestionIndex] = useState(0);
  const [answers, setAnswers] = useState<Record<number, number>>({});
  const [result, setResult] = useState<QuizResult | null>(null);
  const [loading, setLoading] = useState(true);
  const [submitting, setSubmitting] = useState(false);

  useEffect(() => {
    if (id) {
      fetchQuiz();
    }
  }, [id]);

  const fetchQuiz = async () => {
    try {
      const [quizResponse, questionsResponse] = await Promise.all([
        api.get(`/quizzes/${id}`),
        api.get(`/quizzes/${id}/questions`)
      ]);
      
      setQuiz(quizResponse.data);
      setQuestions(questionsResponse.data);
    } catch (error) {
      toast.error(t('error'));
      console.error('Error fetching quiz:', error);
      navigate('/quizzes');
    } finally {
      setLoading(false);
    }
  };

  const handleAnswerSelect = (answerId: number) => {
    setAnswers(prev => ({
      ...prev,
      [questions[currentQuestionIndex].id]: answerId
    }));
  };

  const handleNext = () => {
    if (currentQuestionIndex < questions.length - 1) {
      setCurrentQuestionIndex(prev => prev + 1);
    } else {
      submitQuiz();
    }
  };

  const handlePrevious = () => {
    if (currentQuestionIndex > 0) {
      setCurrentQuestionIndex(prev => prev - 1);
    }
  };

  const submitQuiz = async () => {
    setSubmitting(true);
    try {
      const response = await api.post(`/quizzes/${id}/submit`, {
        answers
      });
      setResult(response.data);
    } catch (error) {
      toast.error(t('error'));
      console.error('Error submitting quiz:', error);
    } finally {
      setSubmitting(false);
    }
  };

  const shareResult = () => {
    if (result && quiz) {
      const shareText = `لقد أكملت اختبار "${quiz.title_ar}" وحصلت على نتيجة: ${result.personality.name_ar}`;
      const shareUrl = window.location.href;
      
      if (navigator.share) {
        navigator.share({
          title: quiz.title_ar,
          text: shareText,
          url: shareUrl,
        });
      } else {
        navigator.clipboard.writeText(`${shareText}\n${shareUrl}`);
        toast.success('تم نسخ الرابط');
      }
    }
  };

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="animate-spin rounded-full h-32 w-32 border-b-2 border-accent"></div>
      </div>
    );
  }

  if (!quiz || questions.length === 0) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="text-center">
          <h2 className="text-2xl font-bold text-primary dark:text-accent font-arabic mb-4">
            الاختبار غير متاح
          </h2>
          <button
            onClick={() => navigate('/quizzes')}
            className="bg-accent text-white px-6 py-3 rounded-lg font-arabic"
          >
            العودة للاختبارات
          </button>
        </div>
      </div>
    );
  }

  if (result) {
    return (
      <div className="min-h-screen bg-gradient-to-br from-primary-50 to-accent-50 dark:from-dark-bg dark:to-dark-surface py-12">
        <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="bg-light-surface dark:bg-dark-surface rounded-lg shadow-xl p-8 text-center">
            <div className="mb-8">
              <img
                src={result.personality.image_url || '/placeholder-personality.jpg'}
                alt={result.personality.name_ar}
                className="w-32 h-32 rounded-full mx-auto mb-6 object-cover"
              />
              <h1 className="text-3xl md:text-4xl font-bold text-primary dark:text-accent font-arabic mb-4">
                {t('yourPersonality')}
              </h1>
              <h2 className="text-2xl md:text-3xl font-semibold text-accent font-arabic mb-6">
                {result.personality.name_ar}
              </h2>
              <p className="text-lg text-light-muted dark:text-dark-muted font-arabic max-w-2xl mx-auto">
                {result.personality.description_ar}
              </p>
            </div>

            <div className="flex flex-col sm:flex-row gap-4 justify-center">
              <button
                onClick={shareResult}
                className="bg-accent hover:bg-accent-600 text-white px-8 py-3 rounded-lg font-semibold transition-colors font-arabic"
              >
                {t('shareResult')}
              </button>
              <button
                onClick={() => window.location.reload()}
                className="bg-transparent border-2 border-accent text-accent hover:bg-accent hover:text-white px-8 py-3 rounded-lg font-semibold transition-colors font-arabic"
              >
                {t('retakeQuiz')}
              </button>
              <button
                onClick={() => navigate('/quizzes')}
                className="bg-primary hover:bg-primary-600 text-white px-8 py-3 rounded-lg font-semibold transition-colors font-arabic"
              >
                اختبارات أخرى
              </button>
            </div>
          </div>
        </div>
      </div>
    );
  }

  const currentQuestion = questions[currentQuestionIndex];
  const progress = ((currentQuestionIndex + 1) / questions.length) * 100;

  return (
    <div className="min-h-screen bg-light-bg dark:bg-dark-bg py-12">
      <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8">
        {/* Progress Bar */}
        <div className="mb-8">
          <div className="flex justify-between items-center mb-2">
            <span className="text-sm font-medium text-light-muted dark:text-dark-muted font-arabic">
              السؤال {currentQuestionIndex + 1} من {questions.length}
            </span>
            <span className="text-sm font-medium text-light-muted dark:text-dark-muted font-arabic">
              {Math.round(progress)}%
            </span>
          </div>
          <div className="w-full bg-gray-200 dark:bg-gray-700 rounded-full h-2">
            <div
              className="bg-accent h-2 rounded-full transition-all duration-300"
              style={{ width: `${progress}%` }}
            ></div>
          </div>
        </div>

        {/* Question Card */}
        <div className="bg-light-surface dark:bg-dark-surface rounded-lg shadow-lg p-8 mb-8">
          <h2 className="text-2xl md:text-3xl font-bold text-primary dark:text-accent font-arabic mb-8 text-center">
            {currentQuestion.question_ar}
          </h2>

          <div className="space-y-4">
            {currentQuestion.answers.map((answer) => (
              <button
                key={answer.id}
                onClick={() => handleAnswerSelect(answer.id)}
                className={`w-full p-4 text-right rounded-lg border-2 transition-all duration-300 font-arabic ${
                  answers[currentQuestion.id] === answer.id
                    ? 'border-accent bg-accent/10 text-accent'
                    : 'border-gray-200 dark:border-gray-600 hover:border-accent hover:bg-accent/5'
                }`}
              >
                {answer.answer_ar}
              </button>
            ))}
          </div>
        </div>

        {/* Navigation */}
        <div className="flex justify-between">
          <button
            onClick={handlePrevious}
            disabled={currentQuestionIndex === 0}
            className="px-6 py-3 bg-gray-300 dark:bg-gray-600 text-gray-700 dark:text-gray-300 rounded-lg font-semibold disabled:opacity-50 disabled:cursor-not-allowed font-arabic"
          >
            {t('previous')}
          </button>

          <button
            onClick={handleNext}
            disabled={!answers[currentQuestion.id] || submitting}
            className="px-6 py-3 bg-accent hover:bg-accent-600 text-white rounded-lg font-semibold disabled:opacity-50 disabled:cursor-not-allowed font-arabic"
          >
            {submitting ? t('loading') : currentQuestionIndex === questions.length - 1 ? t('submit') : t('next')}
          </button>
        </div>
      </div>
    </div>
  );
}
