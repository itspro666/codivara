import { ArrowRight, BookOpen, SearchX } from 'lucide-react'
import { Link } from 'react-router-dom'
import type { ReactNode } from 'react'
import type { Question } from '../lib/api'

export function PageHeading({ eyebrow, title, description, actions }: { eyebrow?: string; title: string; description?: string; actions?: ReactNode }) {
  return <div className="page-heading"><div><div className="section-eyebrow">{eyebrow || 'KNOWLEDGE WORKSPACE'}</div><h2>{title}</h2>{description && <p>{description}</p>}</div>{actions && <div className="heading-actions">{actions}</div>}</div>
}
export function StatCard({ label, value, note, icon, tone='violet' }: { label: string; value: string | number; note: string; icon: ReactNode; tone?: string }) {
  return <div className="stat-card"><div className={`stat-icon ${tone}`}>{icon}</div><div className="stat-content"><span>{label}</span><strong>{value}</strong><small>{note}</small></div></div>
}
export function QuestionCard({ question, compact=false }: { question: Question; compact?: boolean }) {
  return <Link to={`/questions/${question.id}`} className={`question-card ${compact?'compact':''}`}><div className="question-card-top"><span className={`difficulty ${question.difficulty.toLowerCase()}`}>{question.difficulty.toLowerCase()}</span><span className="question-tech">{question.technologyName}</span></div><h3>{question.title}</h3><p>{question.shortAnswer}</p><div className="question-card-foot"><span><BookOpen size={14}/>{question.topicTitle}</span><span className="read-link">Explore <ArrowRight size={14}/></span></div></Link>
}
export function EmptyState({ title, description, action }: { title: string; description: string; action?: ReactNode }) {
  return <div className="empty-state" role="status"><div className="empty-icon"><SearchX size={23}/></div><h3>{title}</h3><p>{description}</p>{action}</div>
}
export function LoadingState({ label='Loading your workspace…' }: { label?: string }) { return <div className="loading-state" role="status" aria-live="polite"><div className="spinner"/><span>{label}</span></div> }
export function ErrorBanner({ message }: { message: string }) { return <div className="error-banner" role="alert">{message}</div> }
