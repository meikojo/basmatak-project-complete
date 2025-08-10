import { useTranslation } from '../hooks/useTranslation';

export function HomePage() {
  const { t } = useTranslation();

  return (
    <div className="min-h-screen bg-gradient-to-br from-primary-50 to-accent-50 dark:from-dark-bg dark:to-dark-surface">
      {/* Hero Section */}
      <section className="relative overflow-hidden py-20 px-4 sm:px-6 lg:px-8">
        <div className="max-w-7xl mx-auto text-center">
          <h1 className="text-4xl md:text-6xl font-bold text-primary dark:text-accent font-arabic mb-6 animate-fade-in">
            اكتشف شخصيتك الحقيقية
          </h1>
          <p className="text-xl md:text-2xl text-light-muted dark:text-dark-muted font-arabic mb-8 max-w-3xl mx-auto animate-slide-up">
            منصة النمو الشخصي المدعومة بالذكاء الاصطناعي لمساعدتك على فهم نفسك وتطوير حياتك
          </p>
          <div className="flex flex-col sm:flex-row gap-4 justify-center items-center animate-slide-up">
            <a
              href="/quizzes"
              className="bg-accent hover:bg-accent-600 text-white px-8 py-4 rounded-lg text-lg font-semibold transition-all duration-300 transform hover:scale-105 font-arabic"
            >
              {t('takeQuiz')}
            </a>
            <a
              href="/life-planner"
              className="bg-transparent border-2 border-accent text-accent hover:bg-accent hover:text-white px-8 py-4 rounded-lg text-lg font-semibold transition-all duration-300 font-arabic"
            >
              {t('lifePlanner')}
            </a>
          </div>
        </div>
      </section>

      {/* Features Section */}
      <section className="py-20 bg-light-surface dark:bg-dark-surface">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <h2 className="text-3xl md:text-4xl font-bold text-center text-primary dark:text-accent font-arabic mb-16">
            لماذا بصمتك؟
          </h2>
          <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
            <div className="text-center p-6 rounded-lg bg-light-bg dark:bg-dark-bg shadow-lg hover:shadow-xl transition-shadow duration-300">
              <div className="w-16 h-16 bg-accent rounded-full flex items-center justify-center mx-auto mb-4">
                <svg className="w-8 h-8 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9.663 17h4.673M12 3v1m6.364 1.636l-.707.707M21 12h-1M4 12H3m3.343-5.657l-.707-.707m2.828 9.9a5 5 0 117.072 0l-.548.547A3.374 3.374 0 0014 18.469V19a2 2 0 11-4 0v-.531c0-.895-.356-1.754-.988-2.386l-.548-.547z" />
                </svg>
              </div>
              <h3 className="text-xl font-semibold text-primary dark:text-accent font-arabic mb-3">
                اختبارات ذكية
              </h3>
              <p className="text-light-muted dark:text-dark-muted font-arabic">
                اختبارات شخصية متطورة مدعومة بالذكاء الاصطناعي لفهم أعمق لشخصيتك
              </p>
            </div>

            <div className="text-center p-6 rounded-lg bg-light-bg dark:bg-dark-bg shadow-lg hover:shadow-xl transition-shadow duration-300">
              <div className="w-16 h-16 bg-accent rounded-full flex items-center justify-center mx-auto mb-4">
                <svg className="w-8 h-8 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z" />
                </svg>
              </div>
              <h3 className="text-xl font-semibold text-primary dark:text-accent font-arabic mb-3">
                خطط حياة مخصصة
              </h3>
              <p className="text-light-muted dark:text-dark-muted font-arabic">
                احصل على خطة حياة مخصصة بناءً على أهدافك وطموحاتك الشخصية
              </p>
            </div>

            <div className="text-center p-6 rounded-lg bg-light-bg dark:bg-dark-bg shadow-lg hover:shadow-xl transition-shadow duration-300">
              <div className="w-16 h-16 bg-accent rounded-full flex items-center justify-center mx-auto mb-4">
                <svg className="w-8 h-8 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M13 10V3L4 14h7v7l9-11h-7z" />
                </svg>
              </div>
              <h3 className="text-xl font-semibold text-primary dark:text-accent font-arabic mb-3">
                نتائج فورية
              </h3>
              <p className="text-light-muted dark:text-dark-muted font-arabic">
                احصل على نتائج فورية ومفصلة مع إمكانية المشاركة مع الأصدقاء
              </p>
            </div>
          </div>
        </div>
      </section>

      {/* CTA Section */}
      <section className="py-20 bg-gradient-to-r from-primary to-accent">
        <div className="max-w-4xl mx-auto text-center px-4 sm:px-6 lg:px-8">
          <h2 className="text-3xl md:text-4xl font-bold text-white font-arabic mb-6">
            ابدأ رحلتك نحو فهم أفضل لذاتك
          </h2>
          <p className="text-xl text-white/90 font-arabic mb-8">
            انضم إلى آلاف المستخدمين الذين اكتشفوا شخصيتهم الحقيقية وطوروا حياتهم
          </p>
          <a
            href="/quizzes"
            className="bg-white text-primary hover:bg-gray-100 px-8 py-4 rounded-lg text-lg font-semibold transition-all duration-300 transform hover:scale-105 font-arabic inline-block"
          >
            ابدأ الآن مجاناً
          </a>
        </div>
      </section>
    </div>
  );
}
