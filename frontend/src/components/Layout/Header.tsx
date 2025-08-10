import { useApp } from '../../contexts/AppContext';
import { useTranslation } from '../../hooks/useTranslation';
import { SunIcon, MoonIcon, LanguageIcon } from '@heroicons/react/24/outline';

export function Header() {
  const { state, dispatch } = useApp();
  const { t } = useTranslation();

  const toggleTheme = () => {
    dispatch({ 
      type: 'SET_THEME', 
      payload: state.theme === 'light' ? 'dark' : 'light' 
    });
  };

  const toggleLanguage = () => {
    dispatch({ 
      type: 'SET_LANGUAGE', 
      payload: state.language === 'ar' ? 'en' : 'ar' 
    });
  };

  const handleGoogleLogin = () => {
    console.log('Google login clicked');
  };

  return (
    <header className="bg-light-surface dark:bg-dark-surface shadow-sm border-b border-gray-200 dark:border-gray-700">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex justify-between items-center h-16">
          {/* Logo */}
          <div className="flex items-center">
            <h1 className="text-2xl font-bold text-primary dark:text-accent font-arabic">
              بصمتك
            </h1>
          </div>

          {/* Navigation */}
          <nav className="hidden md:flex space-x-8 rtl:space-x-reverse">
            <a
              href="/"
              className="text-light-text dark:text-dark-text hover:text-accent transition-colors font-arabic"
            >
              {t('home')}
            </a>
            <a
              href="/quizzes"
              className="text-light-text dark:text-dark-text hover:text-accent transition-colors font-arabic"
            >
              {t('quizzes')}
            </a>
            <a
              href="/life-planner"
              className="text-light-text dark:text-dark-text hover:text-accent transition-colors font-arabic"
            >
              {t('lifePlanner')}
            </a>
          </nav>

          {/* Actions */}
          <div className="flex items-center space-x-4 rtl:space-x-reverse">
            {/* Theme Toggle */}
            <button
              onClick={toggleTheme}
              className="p-2 rounded-lg hover:bg-gray-100 dark:hover:bg-gray-700 transition-colors"
              aria-label={state.theme === 'light' ? t('darkMode') : t('lightMode')}
            >
              {state.theme === 'light' ? (
                <MoonIcon className="h-5 w-5 text-light-text dark:text-dark-text" />
              ) : (
                <SunIcon className="h-5 w-5 text-light-text dark:text-dark-text" />
              )}
            </button>

            {/* Language Toggle */}
            <button
              onClick={toggleLanguage}
              className="p-2 rounded-lg hover:bg-gray-100 dark:hover:bg-gray-700 transition-colors"
              aria-label={state.language === 'ar' ? t('english') : t('arabic')}
            >
              <LanguageIcon className="h-5 w-5 text-light-text dark:text-dark-text" />
            </button>

            {/* User Menu */}
            {state.user ? (
              <div className="flex items-center space-x-3 rtl:space-x-reverse">
                <img
                  src={state.user.profile_picture || '/default-avatar.png'}
                  alt={state.user.name}
                  className="h-8 w-8 rounded-full"
                />
                <span className="text-light-text dark:text-dark-text font-arabic">
                  {state.user.name}
                </span>
                <button
                  onClick={() => dispatch({ type: 'SET_USER', payload: null })}
                  className="text-sm text-light-muted dark:text-dark-muted hover:text-accent transition-colors font-arabic"
                >
                  {t('logout')}
                </button>
              </div>
            ) : (
              <button
                onClick={handleGoogleLogin}
                className="bg-accent hover:bg-accent-600 text-white px-4 py-2 rounded-lg transition-colors font-arabic"
              >
                {t('signInWithGoogle')}
              </button>
            )}
          </div>
        </div>
      </div>
    </header>
  );
}
