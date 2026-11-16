import { useEffect, useMemo, useState } from 'react'
import type { CSSProperties, ReactNode } from 'react'
import { Activity, ArrowRight, Award, BrainCircuit, CalendarCheck, CheckCircle2, Code2, Flame, Gauge } from 'lucide-react'
import { Link } from 'react-router-dom'
import { get } from '../lib/api'
import type { DashboardSummary, LearningRecommendation, ProgressSummary, QuizAttempt } from '../lib/api'
import { EmptyState, ErrorBanner, LoadingState, PageHeading, StatCard } from '../components/Ui'

type InterviewSummary = { totalSessions: number; plannedSessions: number; completedSessions: number; cancelledSessions: number; averageConfidence: number | null; nextInterview: string | null; recentSessions?: unknown[] }
type DsaProgress = { status: 'IN_PROGRESS' | 'COMPLETED'; topicSlug: string; topicTitle: string; categoryTitle: string }
type ReadinessMetric = { label: string; score: number | null; detail: string; href: string; icon: ReactNode }

function percentage(value: number) { return Math.max(0, Math.min(100, Math.round(value))) }
function dateLabel(value: string | null) {
  if (!value) return 'No interview scheduled'
  const date = new Date(value)
  return Number.isNaN(date.getTime()) ? 'Upcoming interview scheduled' : date.toLocaleString(undefined, { dateStyle: 'medium', timeStyle: 'short' })
}

export default function InterviewReadinessPage() {
  const [dashboard, setDashboard] = useState<DashboardSummary | null>(null)
  const [progress, setProgress] = useState<ProgressSummary | null>(null)
  const [recommendations, setRecommendations] = useState<LearningRecommendation[]>([])
  const [interviews, setInterviews] = useState<InterviewSummary | null>(null)
  const [dsa, setDsa] = useState<DsaProgress[]>([])
  const [attempts, setAttempts] = useState<QuizAttempt[]>([])
  const [loading, setLoading] = useState(true)
  const [errors, setErrors] = useState<string[]>([])

  useEffect(() => {
    let active = true
    const requests = [
      get<DashboardSummary>('/learning/dashboard'),
      get<ProgressSummary>('/learning/progress/summary'),
      get<LearningRecommendation[]>('/learning/recommendations?limit=5'),
      get<InterviewSummary>('/learning/interview-journal/summary'),
      get<DsaProgress[]>('/dsa/progress'),
      get<QuizAttempt[]>('/learning/quiz-history'),
    ] as const
    Promise.allSettled(requests).then(results => {
      if (!active) return
      const failures: string[] = []
      const read = <T,>(index: number, label: string): T | null => {
        const result = results[index]
        if (result.status === 'fulfilled') return result.value as T
        failures.push(`${label}: ${result.reason instanceof Error ? result.reason.message : 'unavailable'}`)
        return null
      }
      setDashboard(read<DashboardSummary>(0, 'Learning summary'))
      setProgress(read<ProgressSummary>(1, 'Concept mastery'))
      setRecommendations(read<LearningRecommendation[]>(2, 'Recommended topics') ?? [])
      setInterviews(read<InterviewSummary>(3, 'Interview journal'))
      setDsa(read<DsaProgress[]>(4, 'DSA progress') ?? [])
      setAttempts(read<QuizAttempt[]>(5, 'Quiz history') ?? [])
      setErrors(failures)
    }).finally(() => { if (active) setLoading(false) })
    return () => { active = false }
  }, [])

  const metrics = useMemo<ReadinessMetric[]>(() => {
    const tracked = (progress?.gotIt ?? 0) + (progress?.learning ?? 0) + (progress?.review ?? 0)
    const mastery = tracked ? percentage((progress?.gotIt ?? 0) / tracked * 100) : null
    const quiz = dashboard && dashboard.quizAttempts > 0 ? percentage(dashboard.averageQuizScore) : null
    const dsaDone = dsa.length ? dsa.filter(item => item.status === 'COMPLETED').length : 0
    const dsaScore = dsa.length ? percentage(dsaDone / dsa.length * 100) : null
    const confidence = interviews?.averageConfidence != null ? percentage(interviews.averageConfidence / 5 * 100) : null
    return [
      { label: 'Concept mastery', score: mastery, detail: tracked ? `${progress?.gotIt ?? 0} of ${tracked} tracked concepts mastered` : 'Mark concepts as learning, review or mastered', href: '/analytics', icon: <BrainCircuit size={17}/> },
      { label: 'Quiz performance', score: quiz, detail: dashboard?.quizAttempts ? `${dashboard.quizAttempts} recorded quiz attempts` : 'Complete a quiz to establish your baseline', href: '/analytics', icon: <Award size={17}/> },
      { label: 'DSA follow-through', score: dsaScore, detail: dsa.length ? `${dsaDone} of ${dsa.length} topics you've started are completed` : 'Start tracking your DSA topic progress', href: '/dsa', icon: <Code2 size={17}/> },
      { label: 'Interview confidence', score: confidence, detail: interviews?.completedSessions ? `Average self-rating from ${interviews.completedSessions} completed sessions` : 'Record completed interviews and rate your confidence', href: '/interview-journal', icon: <Activity size={17}/> },
    ]
  }, [progress, dashboard, dsa, interviews])

  const availableScores = metrics.map(metric => metric.score).filter((score): score is number => score !== null)
  const readiness = availableScores.length ? percentage(availableScores.reduce((sum, score) => sum + score, 0) / availableScores.length) : null
  const nextInterview = interviews?.nextInterview ?? null

  if (loading) return <LoadingState label="Building your interview readiness overview…"/>

  return <div className="page-stack">
    <PageHeading eyebrow="INTERVIEW PREPARATION" title="Interview readiness" description="A practical snapshot of your learning, problem-solving practice and interview experience. Use it to decide what to strengthen next." actions={<Link className="text-link" to="/interview-journal">Open interview journal <ArrowRight size={15}/></Link>}/>
    {errors.length > 0 && <ErrorBanner message={`Some readiness data could not be loaded. Available sections are still shown. ${errors.join(' · ')}`}/>}
    <section className="readiness-hero panel">
      <div className="readiness-gauge-wrap">
        <div className="readiness-gauge" style={{ '--readiness': `${readiness ?? 0}%` } as CSSProperties}>
          <div><strong>{readiness === null ? '—' : `${readiness}%`}</strong><small>readiness pulse</small></div>
        </div>
      </div>
      <div className="readiness-hero-copy">
        <div className="section-eyebrow">YOUR CURRENT PREPARATION PULSE</div>
        <h3>{readiness === null ? 'Your baseline starts with one practice round.' : readiness >= 80 ? 'You have built a strong preparation base.' : readiness >= 60 ? 'Good progress. Focus on your remaining gaps.' : 'Build your foundation one focused session at a time.'}</h3>
        <p>This is an indicative learning dashboard, not a hiring prediction or an assessment of your real-world interview performance. It averages only the dimensions where you have recorded data.</p>
        <div className="readiness-actions"><Link to="/recommendations" className="button button-primary">See recommended next steps <ArrowRight size={15}/></Link><Link to="/practice" className="button button-secondary">Start practice</Link></div>
      </div>
    </section>

    <div className="stats-grid">
      <StatCard label="Quiz average" value={dashboard?.quizAttempts ? `${Math.round(dashboard.averageQuizScore)}%` : '—'} note={`${dashboard?.quizAttempts ?? 0} attempts recorded`} icon={<Award size={19}/>} tone="violet"/>
      <StatCard label="Concepts mastered" value={progress?.gotIt ?? 0} note={`${progress?.review ?? 0} currently need review`} icon={<CheckCircle2 size={19}/>} tone="green"/>
      <StatCard label="DSA topics completed" value={dsa.filter(item => item.status === 'COMPLETED').length} note={`${dsa.length} topics tracked`} icon={<Code2 size={19}/>} tone="blue"/>
      <StatCard label="Interviews completed" value={interviews?.completedSessions ?? 0} note={`${interviews?.plannedSessions ?? 0} planned`} icon={<CalendarCheck size={19}/>} tone="amber"/>
    </div>

    <section className="panel readiness-metrics-panel">
      <div className="analytics-panel-heading"><div><div className="section-eyebrow">READINESS DIMENSIONS</div><h3>Where your preparation stands</h3><p>Each dimension uses a different signal from your Codivara activity.</p></div><div className="analytics-heading-icon"><Gauge size={19}/></div></div>
      <div className="readiness-metric-grid">{metrics.map(metric => <article className="readiness-metric" key={metric.label}>
        <div className="readiness-metric-top"><span className="readiness-metric-icon">{metric.icon}</span><b>{metric.score === null ? 'Not enough data' : `${metric.score}%`}</b></div>
        <h4>{metric.label}</h4><div className="readiness-meter"><span style={{ width: `${metric.score ?? 0}%` }}/></div><p>{metric.detail}</p><Link to={metric.href}>Improve this area <ArrowRight size={13}/></Link>
      </article>)}</div>
    </section>

    <div className="readiness-lower-grid">
      <section className="panel readiness-next-panel">
        <div className="section-eyebrow">NEXT BEST ACTIONS</div><h3>Turn gaps into a plan.</h3>
        {recommendations.length ? <div className="readiness-next-list">{recommendations.slice(0, 4).map(item => <Link to={item.focus === 'REVIEW_DUE' ? `/revision?topicId=${item.topicId}` : item.focus === 'NEEDS_PRACTICE' || item.focus === 'BUILD_CONFIDENCE' ? `/practice?topicId=${item.topicId}` : `/questions?topicId=${item.topicId}`} key={item.topicId}><span><small>{item.technologyName}</small><b>{item.topicTitle}</b><em>{item.headline}</em></span><ArrowRight size={16}/></Link>)}</div> : <EmptyState title="No recommendations yet" description="Complete a topic or quiz to receive personalised next steps." action={<Link to="/practice" className="button button-primary">Start practicing</Link>}/>}
        <Link className="readiness-footer-link" to="/recommendations">View all recommendations <ArrowRight size={14}/></Link>
      </section>
      <section className="panel readiness-interview-panel">
        <div className="section-eyebrow">INTERVIEW MOMENTUM</div><h3>Stay close to the real thing.</h3>
        <div className="readiness-interview-date"><CalendarCheck size={19}/><span><small>Next planned interview</small><b>{dateLabel(nextInterview)}</b></span></div>
        <div className="readiness-interview-stats"><span><b>{interviews?.completedSessions ?? 0}</b><small>Completed</small></span><span><b>{interviews?.plannedSessions ?? 0}</b><small>Planned</small></span><span><b>{interviews?.averageConfidence == null ? '—' : `${interviews.averageConfidence.toFixed(1)}/5`}</b><small>Confidence</small></span></div>
        <Link to="/interview-journal" className="button button-primary button-wide">Manage interview journal <ArrowRight size={15}/></Link>
      </section>
    </div>
    {attempts.length === 0 && <div className="readiness-empty-note"><Flame size={16}/> Your readiness pulse becomes more meaningful as you complete quizzes, track DSA topics and record interview sessions.</div>}
  </div>
}
