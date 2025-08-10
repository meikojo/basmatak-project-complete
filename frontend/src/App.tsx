import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import { Toaster } from 'react-hot-toast';
import { AppProvider } from './contexts/AppContext';
import { Layout } from './components/Layout/Layout';
import { HomePage } from './pages/HomePage';
import { QuizzesPage } from './pages/QuizzesPage';
import { QuizPage } from './pages/QuizPage';
import { LifePlannerPage } from './pages/LifePlannerPage';
import { AdminDashboard } from './pages/AdminDashboard';
import './index.css';

function App() {
  return (
    <AppProvider>
      <Router>
        <Layout>
          <Routes>
            <Route path="/" element={<HomePage />} />
            <Route path="/quizzes" element={<QuizzesPage />} />
            <Route path="/quiz/:id" element={<QuizPage />} />
            <Route path="/life-planner" element={<LifePlannerPage />} />
            <Route path="/dashboard" element={<AdminDashboard />} />
          </Routes>
        </Layout>
        <Toaster
          position="top-center"
          toastOptions={{
            duration: 4000,
            style: {
              background: 'var(--toast-bg)',
              color: 'var(--toast-color)',
            },
          }}
        />
      </Router>
    </AppProvider>
  );
}

export default App;
