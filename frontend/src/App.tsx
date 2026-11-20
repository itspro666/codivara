import { Navigate, Route, Routes, useLocation } from 'react-router-dom'
import type { ReactNode } from 'react'
import { useAuth } from './context/AuthContext'
import AppLayout from './components/AppLayout'
import DashboardPage from './pages/DashboardPage'
import LibraryPage from './pages/LibraryPage'
import QuestionsPage from './pages/QuestionsPage'
import QuestionDetailPage from './pages/QuestionDetailPage'
import PracticePage from './pages/PracticePage'
import RevisionPage from './pages/RevisionPage'
import BookmarksPage from './pages/BookmarksPage'
import AnalyticsPage from './pages/AnalyticsPage'
import AdminPage from './pages/AdminPage'
import LoginPage from './pages/LoginPage'
import RegisterPage from './pages/RegisterPage'
import NotFoundPage from './pages/NotFoundPage'
import LanguagesPage from './pages/LanguagesPage'
import LanguagePage from './pages/LanguagePage'
import ContentListPage from './pages/ContentListPage'
import ContentDetailPage from './pages/ContentDetailPage'
import ContentAdminPage from './pages/ContentAdminPage'
import DsaQuestionBankAdminPage from './pages/DsaQuestionBankAdminPage'\nimport DsaProblemAuthoringAdminPage from './pages/DsaProblemAuthoringAdminPage'
import SearchPage from './pages/SearchPage'
import DsaCatalogPage from './pages/DsaCatalogPage'
import DsaTopicPage from './pages/DsaTopicPage'
import CodePlaygroundPage from './pages/CodePlaygroundPage'
import StudyPlanPage from './pages/StudyPlanPage'
import RecommendationsPage from './pages/RecommendationsPage'
import ProjectsPage from './pages/ProjectsPage'
import InterviewJournalPage from './pages/InterviewJournalPage'
import InterviewReadinessPage from './pages/InterviewReadinessPage'

function RequireAuth({ children }: { children: ReactNode }) {
  const { user, loading } = useAuth(); const location = useLocation()
  if (loading) return <div className="screen-loader"><div className="spinner" /><span>Restoring your workspace…</span></div>
  return user ? children : <Navigate to="/login" replace state={{ from: `${location.pathname}${location.search}${location.hash}` }} />
}
function RequireAdmin({ children }: { children: ReactNode }) {
  const { user } = useAuth()
  return user?.role === 'ADMIN' ? children : <Navigate to="/" replace />
}

export default function App() {
  return <Routes>
    <Route path="/login" element={<LoginPage />} />
    <Route path="/register" element={<RegisterPage />} />
    <Route element={<RequireAuth><AppLayout /></RequireAuth>}>
      <Route index element={<DashboardPage />} />
      <Route path="library" element={<LibraryPage />} />
      <Route path="search" element={<SearchPage />} />
      <Route path="dsa" element={<DsaCatalogPage />} />
      <Route path="dsa/:slug" element={<DsaTopicPage />} />
      <Route path="languages" element={<LanguagesPage />} />
      <Route path="languages/:slug" element={<LanguagePage />} />
      <Route path="reference" element={<ContentListPage kind="reference" />} />
      <Route path="reference/:id" element={<ContentDetailPage kind="reference" />} />
      <Route path="tutorials" element={<ContentListPage kind="tutorials" />} />
      <Route path="tutorials/:id" element={<ContentDetailPage kind="tutorials" />} />
      <Route path="interviews" element={<ContentListPage kind="interviews" />} />
      <Route path="interviews/:id" element={<ContentDetailPage kind="interviews" />} />
      <Route path="questions" element={<QuestionsPage />} />
      <Route path="questions/:id" element={<QuestionDetailPage />} />
      <Route path="practice" element={<PracticePage />} />
      <Route path="study-plan" element={<StudyPlanPage />} />
      <Route path="recommendations" element={<RecommendationsPage />} />
      <Route path="projects" element={<ProjectsPage />} />
      <Route path="interview-journal" element={<InterviewJournalPage />} />
      <Route path="interview-readiness" element={<InterviewReadinessPage />} />
      <Route path="playground" element={<CodePlaygroundPage />} />
      <Route path="revision" element={<RevisionPage />} />
      <Route path="bookmarks" element={<BookmarksPage />} />
      <Route path="analytics" element={<AnalyticsPage />} />
      <Route path="admin" element={<RequireAdmin><AdminPage /></RequireAdmin>} />
      <Route path="admin/content" element={<RequireAdmin><ContentAdminPage /></RequireAdmin>} />
      <Route path="admin/dsa-question-bank" element={<RequireAdmin><DsaQuestionBankAdminPage /></RequireAdmin>} />\n      <Route path="admin/dsa-authoring" element={<RequireAdmin><DsaProblemAuthoringAdminPage /></RequireAdmin>} />
      <Route path="*" element={<NotFoundPage />} />
    </Route>
  </Routes>
}
