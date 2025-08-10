import { useTranslation } from '../hooks/useTranslation';

export function AdminDashboard() {
  const { t } = useTranslation();

  return (
    <div className="min-h-screen bg-light-bg dark:bg-dark-bg">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <div className="mb-8">
          <h1 className="text-3xl font-bold text-primary dark:text-accent font-arabic mb-2">
            لوحة التحكم الإدارية
          </h1>
          <p className="text-light-muted dark:text-dark-muted font-arabic">
            إدارة المحتوى وإعدادات الموقع
          </p>
        </div>
        
        <div className="bg-light-surface dark:bg-dark-surface rounded-lg shadow-lg p-8">
          <p className="text-center text-lg font-arabic text-primary dark:text-accent">
            لوحة التحكم قيد التطوير
          </p>
        </div>
      </div>
    </div>
  );
}
