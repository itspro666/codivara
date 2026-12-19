import { useEffect, useMemo, useState } from 'react'
import { Activity, Award, BrainCircuit, CalendarClock, CheckCircle2, Clock3, Flame, Target, TrendingUp } from 'lucide-react'
import { Link } from 'react-router-dom'
import { get } from '../lib/api'
import type { DashboardSummary, ProgressSummary, QuizAttempt } from '../lib/api'
import { EmptyState, ErrorBanner, LoadingState, PageHeading, StatCard } from '../components/Ui'

function formatDuration(seconds: number) {
  const safe = Math.max(0, seconds || 0)
  const minutes = Math.floor(safe / 60)
  const remainder = safe % 60
  return minutes ? `${minutes}m ${remainder}s` : `${remainder}s`
}

function formatDate(value: string) {
  const date = new Date(value)
  if (Number.isNaN(date.getTime())) return value
  return new Intl.DateTimeFormat(undefined, { day: 'numeric', month: 'short', year: 'numeric' }).format(date)
}

export default function AnalyticsPage() {
  const [summary, setSummary] = useState<DashboardSummary | null>(null)
  const [progress, setProgress] = useState<ProgressSummary | null>(null)
  const [attempts, setAttempts] = useState<QuizAttempt[]>([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')

  useEffect(() => {
    let active = true
    Promise.allSettled([
      get<DashboardSummary>('/learning/dashboard'),
      get<ProgressSummary>('/learning/progress/summary'),
      get<QuizAttempt[]>('/learning/quiz-history'),
    ]).then(results => {
      if (!active) return
      const failures: string[] = []
      const read = <T,>(index: number, label: string): T | null => {
        const result = results[index]
        if (result.status === 'fulfilled') return result.value as T
        failures.push(label)
        return null
      }
      const dashboard = read<DashboardSummary>(0, 'learning summary')
      const progressSummary = read<ProgressSummary>(1, 'concept mastery')
      const history = read<QuizAttempt[]>(2, 'quiz history')
      if (dashboard) setSummary(dashboard)
      if (progressSummary) setProgress(progressSummary)
      if (history) setAttempts(history)
      if (failures.length) setError(`Some analytics data could not be loaded: ${failures.join(', ')}. Available sections are still shown.`)
    }).finally(() => { if (active) setLoading(false) })
    return () => { active = false }
  }, [])

  const averageRecent = useMemo(() => {
    if (!attempts.length) return 0
    return Math.round(attempts.reduce((total, attempt) => total + attempt.scorePercent, 0) / attempts.length)
  }, [attempts])

  if (loading) return <LoadingState label="Calculating your learning performance…" />

  const mastered = progress?.gotIt ?? 0
  const learning = progress?.learning ?? 0
  const review = progress?.review ?? 0
  const totalTracked = mastered + learning + review
  const maxScore = Math.max(100, ...attempts.map(attempt => attempt.scorePercent))

  return (
    <div className="page-stack">
      <PageHeading
        eyebrow="LEARNING INTELLIGENCE"
        title="Your preparation, in perspective"
        description="Track what you have mastered, see how your quiz performance is changing, and identify the concepts that deserve another pass."
        actions={<div className="analytics-period"><CalendarClock size={15} /> Recent 12 attempts</div>}
      />
      {error && <ErrorBanner message={error} />}

      <div className="stats-grid analytics-stats">
        <StatCard label="Quiz attempts" value={summary?.quizAttempts ?? 0} note="All recorded practice sessions" icon={<BrainCircuit size={19} />} tone="violet" />
        <StatCard label="Lifetime average" value={`${Math.round(summary?.averageQuizScore ?? 0)}%`} note="Across all your quiz attempts" icon={<Award size={19} />} tone="green" />
        <StatCard label="Recent average" value={`${averageRecent}%`} note="Based on your recent sessions" icon={<TrendingUp size={19} />} tone="blue" />
        <StatCard label="Due today" value={progress?.dueToday ?? 0} note="Concepts ready for revision" icon={<Clock3 size={19} />} tone="amber" />
      </div>

      <div className="analytics-grid">
        <section className="panel analytics-chart-panel">
          <div className="analytics-panel-heading">
            <div><div className="section-eyebrow">PRACTICE PERFORMANCE</div><h3>Recent quiz scores</h3><p>Your latest attempts, with higher bars indicating stronger recall.</p></div>
            <div className="analytics-heading-icon"><Activity size={19} /></div>
          </div>
          {attempts.length ? (
            <div className="score-chart" role="img" aria-label="Recent quiz scores shown as vertical bars">
              {attempts.slice(0, 8).reverse().map((attempt, index) => (
                <div className="score-chart-column" key={attempt.id} title={`${Math.round(attempt.scorePercent)}% on ${formatDate(attempt.createdAt)}`}>
                  <span className="score-chart-value">{Math.round(attempt.scorePercent)}%</span>
                  <div className="score-chart-track"><span style={{ height: `${Math.max(5, Math.min(100, attempt.scorePercent / maxScore * 100))}%` }} /></div>
                  <small>{`#${index + 1}`}</small>
                </div>
              ))}
            </div>
          ) : (
            <EmptyState title="Your first score is waiting" description="Complete a practice round and your performance history will appear here." />
          )}
        </section>

        <section className="panel mastery-panel">
          <div className="section-eyebrow">CONCEPT MASTERY</div>
          <h3>Keep the learning loop moving.</h3>
          <p>Mark each question as learning, needing revision, or understood. Your knowledge map updates as you go.</p>
          <div className="mastery-total"><strong>{totalTracked}</strong><span>tracked concepts</span></div>
          <div className="mastery-bar" aria-label={`${mastered} mastered, ${review} to review, ${learning} still learning`}>
            <span className="mastery-segment mastered" style={{ width: `${totalTracked ? mastered / totalTracked * 100 : 0}%` }} />
            <span className="mastery-segment review" style={{ width: `${totalTracked ? review / totalTracked * 100 : 0}%` }} />
            <span className="mastery-segment learning" style={{ width: `${totalTracked ? learning / totalTracked * 100 : 0}%` }} />
          </div>
          <div className="mastery-legend"><span><i className="mastered-dot" /> Mastered <b>{mastered}</b></span><span><i className="review-dot" /> Review <b>{review}</b></span><span><i className="learning-dot" /> Learning <b>{learning}</b></span></div>
          <Link className="analytics-revision-link" to="/revision"><Target size={15} /> Open revision queue</Link>
        </section>
      </div>

      <section className="panel history-panel">
        <div className="analytics-panel-heading">
          <div><div className="section-eyebrow">YOUR PRACTICE HISTORY</div><h3>Recent sessions</h3><p>Review your score, session type and time spent.</p></div>
          <div className="analytics-heading-icon"><Flame size={19} /></div>
        </div>
        {attempts.length ? (
          <div className="history-table-wrap">
            <table className="history-table">
              <thead><tr><th>Session</th><th>Completed</th><th>Score</th><th>Correct</th><th>Duration</th></tr></thead>
              <tbody>{attempts.map(attempt => (
                <tr key={attempt.id}>
                  <td><span className="history-session-icon"><CheckCircle2 size={15} /></span><span className="history-session-name">{attempt.mode.replaceAll('_', ' ').toLowerCase().replace(/^./, c => c.toUpperCase())}<small>Attempt #{attempt.id}</small></span></td>
                  <td>{formatDate(attempt.createdAt)}</td>
                  <td><span className={`history-score ${attempt.scorePercent >= 80 ? 'strong' : attempt.scorePercent >= 60 ? 'steady' : 'building'}`}>{Math.round(attempt.scorePercent)}%</span></td>
                  <td>{attempt.correctAnswers} / {attempt.totalQuestions}</td>
                  <td>{formatDuration(attempt.durationSeconds)}</td>
                </tr>
              ))}</tbody>
            </table>
          </div>
        ) : (
          <EmptyState title="No sessions recorded yet" description="Start a quiz or timed interview drill to build your practice history." />
        )}
      </section>
    </div>
  )
}
