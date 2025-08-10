import { useState } from 'react';
import { useTranslation } from '../hooks/useTranslation';
import { LifePlan } from '../types';
import api from '../lib/api';

export function LifePlannerPage() {
  const { t } = useTranslation();
  const [userInput, setUserInput] = useState('');
  const [lifePlan, setLifePlan] = useState<LifePlan | null>(null);
  const [loading, setLoading] = useState(false);

  const generateLifePlan = async () => {
    if (!userInput.trim()) {
      alert('يرجى إدخال أهدافك وطموحاتك');
      return;
    }

    setLoading(true);
    try {
      const response = await api.post('/life-planner/generate', {
        user_input_ar: userInput
      });
      setLifePlan(response.data);
      alert('تم إنشاء الخطة بنجاح');
    } catch (error) {
      alert('حدث خطأ في إنشاء الخطة');
      console.error('Error generating life plan:', error);
    } finally {
      setLoading(false);
    }
  };

  const shareLifePlan = () => {
    if (lifePlan) {
      const shareText = `لقد حصلت على خطة حياة مخصصة من بصمتك`;
      const shareUrl = window.location.href;
      
      if (navigator.share) {
        navigator.share({
          title: 'خطة حياتي من بصمتك',
          text: shareText,
          url: shareUrl,
        });
      } else {
        navigator.clipboard.writeText(`${shareText}\n${shareUrl}`);
        alert('تم نسخ الرابط');
      }
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-primary-50 to-accent-50 dark:from-dark-bg dark:to-dark-surface py-12">
      <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="text-center mb-12">
          <h1 className="text-4xl md:text-5xl font-bold text-primary dark:text-accent font-arabic mb-4">
            {t('lifePlannerTitle')}
          </h1>
          <p className="text-xl text-light-muted dark:text-dark-muted font-arabic max-w-3xl mx-auto">
            {t('lifePlannerDescription')}
          </p>
        </div>

        {!lifePlan ? (
          <div className="bg-light-surface dark:bg-dark-surface rounded-lg shadow-xl p-8">
            <div className="mb-6">
              <label className="block text-lg font-semibold text-primary dark:text-accent font-arabic mb-3">
                {t('enterGoals')}
              </label>
              <textarea
                value={userInput}
                onChange={(e) => setUserInput(e.target.value)}
                placeholder="أخبرنا عن أهدافك، طموحاتك، والمجالات التي تريد تطويرها في حياتك..."
                className="w-full h-40 p-4 border-2 border-gray-200 dark:border-gray-600 rounded-lg focus:border-accent focus:outline-none resize-none font-arabic text-right bg-light-bg dark:bg-dark-bg text-light-text dark:text-dark-text"
                dir="rtl"
              />
            </div>

            <div className="text-center">
              <button
                onClick={generateLifePlan}
                disabled={loading || !userInput.trim()}
                className="bg-accent hover:bg-accent-600 text-white px-8 py-4 rounded-lg text-lg font-semibold transition-all duration-300 transform hover:scale-105 disabled:opacity-50 disabled:cursor-not-allowed disabled:transform-none font-arabic"
              >
                {loading ? (
                  <div className="flex items-center justify-center">
                    <div className="animate-spin rounded-full h-5 w-5 border-b-2 border-white mr-2"></div>
                    جاري إنشاء الخطة...
                  </div>
                ) : (
                  t('generatePlan')
                )}
              </button>
            </div>

            <div className="mt-8 p-6 bg-accent/10 rounded-lg">
              <h3 className="text-lg font-semibold text-primary dark:text-accent font-arabic mb-3">
                نصائح للحصول على أفضل خطة:
              </h3>
              <ul className="space-y-2 text-light-muted dark:text-dark-muted font-arabic">
                <li>• كن محدداً في وصف أهدافك</li>
                <li>• اذكر المجالات التي تريد التركيز عليها</li>
                <li>• أضف معلومات عن وضعك الحالي</li>
                <li>• حدد الإطار الزمني المطلوب</li>
              </ul>
            </div>
          </div>
        ) : (
          <div className="bg-light-surface dark:bg-dark-surface rounded-lg shadow-xl p-8">
            <div className="text-center mb-8">
              <h2 className="text-3xl font-bold text-primary dark:text-accent font-arabic mb-4">
                {t('yourLifePlan')}
              </h2>
              <div className="w-16 h-1 bg-accent mx-auto"></div>
            </div>

            <div className="prose prose-lg max-w-none font-arabic text-right">
              <div 
                className="text-light-text dark:text-dark-text leading-relaxed whitespace-pre-wrap"
                dangerouslySetInnerHTML={{ __html: (lifePlan.plan_ar || '').replace(/\n/g, '<br>') }}
              />
            </div>

            <div className="mt-8 pt-8 border-t border-gray-200 dark:border-gray-600">
              <div className="flex flex-col sm:flex-row gap-4 justify-center">
                <button
                  onClick={shareLifePlan}
                  className="bg-accent hover:bg-accent-600 text-white px-8 py-3 rounded-lg font-semibold transition-colors font-arabic"
                >
                  {t('share')}
                </button>
                <button
                  onClick={() => {
                    setLifePlan(null);
                    setUserInput('');
                  }}
                  className="bg-transparent border-2 border-accent text-accent hover:bg-accent hover:text-white px-8 py-3 rounded-lg font-semibold transition-colors font-arabic"
                >
                  إنشاء خطة جديدة
                </button>
                <a
                  href="/quizzes"
                  className="bg-primary hover:bg-primary-600 text-white px-8 py-3 rounded-lg font-semibold transition-colors font-arabic text-center"
                >
                  جرب اختباراتنا
                </a>
              </div>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}
