export type User = { id: number; displayName: string; email: string; role: 'USER' | 'ADMIN' }
export type AuthResponse = { accessToken: string; tokenType: string; expiresInSeconds: number; user: User }
export type Language = { id: number; name: string; slug: string; description?: string }
export type Technology = { id: number; languageId: number; languageName: string; name: string; slug: string; description?: string }
export type Topic = { id: number; technologyId: number; technologyName: string; title: string; slug: string; description?: string; sortOrder: number }
export type Option = { id: number; optionText: string; sortOrder: number }
export type Question = {
  id: number; title: string; difficulty: string; experienceLevel: string; questionType: string;
  shortAnswer: string; detailedAnswer: string; codeExample?: string; codeLanguage?: string;
  realWorldExample?: string; commonMistakes?: string; followUpQuestions?: string; officialResources?: string;
  tags?: string; topicId: number; topicTitle: string; technologyId: number; technologyName: string;
  languageName: string; options: Option[]; bookmarked: boolean; progressStatus?: 'LEARNING' | 'REVIEW' | 'GOT_IT' | null;
}
export type Page<T> = { content: T[]; totalElements: number; totalPages: number; number: number; size: number }
export type DashboardSummary = { totalQuestions: number; completedQuestions: number; needsReview: number; bookmarkedQuestions: number; averageQuizScore: number; quizAttempts: number }
export type ProgressSummary = { learning: number; review: number; gotIt: number; dueToday: number }
export type QuizAttempt = { id: number; mode: string; totalQuestions: number; correctAnswers: number; scorePercent: number; durationSeconds: number; createdAt: string }
export type QuizStart = { sessionId: string; topicId: number | null; topicTitle: string; questions: { id: number; title: string; difficulty: string; options: Option[] }[] }
export type QuizResult = { attemptId: number; totalQuestions: number; correctAnswers: number; scorePercent: number; durationSeconds: number; results: { questionId: number; questionTitle: string; selectedOptionId?: number; selectedOptionText?: string; correctOptionId?: number; correctOptionText?: string; correct: boolean }[] }

const API_ROOT = '/api'
export const TOKEN_KEY = 'backendatlas.accessToken'
export const USER_KEY = 'backendatlas.user'

export function getToken() { return localStorage.getItem(TOKEN_KEY) }
export function setSession(auth: AuthResponse) {
  localStorage.setItem(TOKEN_KEY, auth.accessToken)
  localStorage.setItem(USER_KEY, JSON.stringify(auth.user))
}
export function clearSession() { localStorage.removeItem(TOKEN_KEY); localStorage.removeItem(USER_KEY) }

export async function api<T>(path: string, options: RequestInit = {}): Promise<T> {
  const headers = new Headers(options.headers)
  if (!(options.body instanceof FormData) && !headers.has('Content-Type')) headers.set('Content-Type', 'application/json')
  // Bind the authorization header and any 401 cleanup to the same token.
  // A delayed response from an older session must never erase a newer login.
  const requestToken = getToken()
  if (requestToken) headers.set('Authorization', `Bearer ${requestToken}`)
  const response = await fetch(`${API_ROOT}${path}`, { ...options, headers })
  if (response.status === 204) return undefined as T
  const payload = await response.json().catch(() => ({}))
  if (!response.ok) {
    if (response.status === 401 && requestToken && getToken() === requestToken) {
      clearSession()
      if (typeof window !== 'undefined') window.dispatchEvent(new Event('backendatlas:unauthorized'))
    }
    throw new Error(payload.message || payload.error || `Request failed (${response.status})`)
  }
  return payload as T
}

export const get = <T,>(path: string) => api<T>(path)
export const post = <T,>(path: string, body?: unknown) => api<T>(path, { method: 'POST', body: JSON.stringify(body ?? {}) })
export const put = <T,>(path: string, body?: unknown) => api<T>(path, { method: 'PUT', body: JSON.stringify(body ?? {}) })
export const patch = <T,>(path: string, body?: unknown) => api<T>(path, { method: 'PATCH', body: JSON.stringify(body ?? {}) })
export const del = <T,>(path: string) => api<T>(path, { method: 'DELETE' })

export type StudyPlanActivityDay = { date: string; questionsCompleted: number; minutesPracticed: number; quizAttempts: number; goalMet: boolean }
export type StudyPlanSummary = { goal: { dailyQuestionTarget: number; dailyMinuteTarget: number }; today: string; todayQuestions: number; todayMinutes: number; todayQuizAttempts: number; questionGoalMet: boolean; minuteGoalMet: boolean; dailyGoalMet: boolean; currentStreak: number; longestStreak: number; activeDaysThisWeek: number; activeDaysLast30: number; recentActivity: StudyPlanActivityDay[] }

export type LearningRecommendation = { topicId: number; topicTitle: string; technologyName: string; questionCount: number; masteredQuestions: number; dueReviewQuestions: number; attemptedQuestions: number; accuracyPercent: number | null; focus: 'REVIEW_DUE' | 'NEEDS_PRACTICE' | 'BUILD_CONFIDENCE' | 'CONTINUE_LEARNING' | 'START_TOPIC'; headline: string; reason: string; actionLabel: string }
