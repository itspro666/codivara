import { useEffect, useMemo, useRef, useState } from 'react'
import { Activity, CalendarDays, Check, Clock3, Flame, Save, Target, Trophy } from 'lucide-react'
import { Link } from 'react-router-dom'
import { get, put } from '../lib/api'
import { ErrorBanner, LoadingState, PageHeading } from '../components/Ui'

type ActivityDay = { date: string; questionsCompleted: number; minutesPracticed: number; quizAttempts: number; goalMet: boolean }
type StudyPlan = {
  goal: { dailyQuestionTarget: number; dailyMinuteTarget: number }
  today: string
  todayQuestions: number
  todayMinutes: number
  todayQuizAttempts: number
  questionGoalMet: boolean
  minuteGoalMet: boolean
  dailyGoalMet: boolean
  currentStreak: number
  longestStreak: number
  activeDaysThisWeek: number
  activeDaysLast30: number
  recentActivity: ActivityDay[]
}

function intensity(day: ActivityDay) {
  if (!day.quizAttempts) return 'activity-cell level-0'
  if (day.goalMet) return 'activity-cell level-4'
  if (day.questionsCompleted >= 10 || day.minutesPracticed >= 20) return 'activity-cell level-3'
  if (day.questionsCompleted >= 5 || day.minutesPracticed >= 10) return 'activity-cell level-2'
  return 'activity-cell level-1'
}

export default function StudyPlanPage() {
  const [plan, setPlan] = useState<StudyPlan | null>(null)
  const [questions, setQuestions] = useState(10)
  const [minutes, setMinutes] = useState(20)
  const [loading, setLoading] = useState(true)
  const [saving, setSaving] = useState(false)
  const [error, setError] = useState('')
  const [notice, setNotice] = useState('')
  const mounted = useRef(false)

  const load = () => get<StudyPlan>('/learning/study-plan').then(data => {
    if (!mounted.current) return
    setPlan(data)
    setQuestions(data.goal.dailyQuestionTarget)
    setMinutes(data.goal.dailyMinuteTarget)
  })

  useEffect(() => {
    mounted.current = true
    load().catch(e => { if (mounted.current) setError(e instanceof Error ? e.message : 'Could not load your study plan.') }).finally(() => {
      if (mounted.current) setLoading(false)
    })
    return () => { mounted.current = false }
  }, [])

  const week = useMemo(() => plan?.recentActivity.slice(-7) ?? [], [plan])
  async function saveGoal() {
    if (saving) return
    setSaving(true); setError(''); setNotice('')
    try {
      await put('/learning/study-plan/goal', { dailyQuestionTarget: questions, dailyMinuteTarget: minutes })
      await load()
      if (mounted.current) setNotice('Your daily study goals have been updated.')
    } catch (e) {
      if (mounted.current) setError(e instanceof Error ? e.message : 'Could not save your goals.')
    } finally {
      if (mounted.current) setSaving(false)
    }
  }

  if (loading) return <LoadingState label="Preparing your study plan…" />
  if (!plan) return <div className="page-stack">{error && <ErrorBanner message={error} />}</div>

  const questionPercent = Math.min(100, Math.round(plan.todayQuestions / Math.max(1, plan.goal.dailyQuestionTarget) * 100))
  const minutePercent = Math.min(100, Math.round(plan.todayMinutes / Math.max(1, plan.goal.dailyMinuteTarget) * 100))
  return <div className="page-stack">
    <PageHeading eyebrow="PERSONAL LEARNING ROUTINE" title="Your study plan" description="Set a realistic daily target, build a learning streak and see your practice consistency over the last 30 days." actions={<Link to="/practice" className="button button-primary">Start a practice round</Link>} />
    {error && <ErrorBanner message={error} />}
    {notice && <div className="study-notice" role="status"><Check size={15}/>{notice}</div>}

    <section className="study-stats-grid">
      <article className="study-stat-card streak"><span className="study-stat-icon"><Flame size={19}/></span><div><small>CURRENT STREAK</small><strong>{plan.currentStreak} <em>days</em></strong><p>{plan.currentStreak ? 'Keep the momentum going.' : 'Complete a practice round to begin.'}</p></div></article>
      <article className="study-stat-card"><span className="study-stat-icon"><Trophy size={19}/></span><div><small>LONGEST STREAK</small><strong>{plan.longestStreak} <em>days</em></strong><p>Your personal consistency record.</p></div></article>
      <article className="study-stat-card"><span className="study-stat-icon"><CalendarDays size={19}/></span><div><small>ACTIVE THIS WEEK</small><strong>{plan.activeDaysThisWeek}<em>/7 days</em></strong><p>{plan.activeDaysLast30} active days in the last 30.</p></div></article>
    </section>

    <div className="study-plan-grid">
      <section className="panel study-today-panel">
        <div className="study-panel-head"><div><div className="section-eyebrow">TODAY'S PROGRESS</div><h3>{plan.dailyGoalMet ? 'Daily goal completed!' : 'Small steps add up.'}</h3><p>Practice activity is counted when you submit a quiz.</p></div><div className={`study-goal-badge ${plan.dailyGoalMet ? 'complete' : ''}`}><Target size={18}/></div></div>
        <div className="study-progress-block"><div className="study-progress-label"><span><Activity size={14}/> Questions practiced</span><b>{plan.todayQuestions} / {plan.goal.dailyQuestionTarget}</b></div><div className="study-progress-track"><span style={{ width: `${questionPercent}%` }}/></div></div>
        <div className="study-progress-block"><div className="study-progress-label"><span><Clock3 size={14}/> Practice time</span><b>{plan.todayMinutes} / {plan.goal.dailyMinuteTarget} min</b></div><div className="study-progress-track time"><span style={{ width: `${minutePercent}%` }}/></div></div>
        <div className="study-today-foot"><span>{plan.todayQuizAttempts} practice {plan.todayQuizAttempts === 1 ? 'session' : 'sessions'} today</span><span>{plan.dailyGoalMet ? 'Both targets reached' : `${Math.max(0, plan.goal.dailyQuestionTarget - plan.todayQuestions)} questions · ${Math.max(0, plan.goal.dailyMinuteTarget - plan.todayMinutes)} min to go`}</span></div>
        <Link to="/practice" className="button button-primary button-wide">Continue learning</Link>
      </section>

      <section className="panel study-goal-panel">
        <div className="section-eyebrow">PERSONALIZE YOUR ROUTINE</div><h3>Daily targets</h3><p>Choose goals that fit your schedule. You can change them whenever you need.</p>
        <label className="field"><span>Questions per day</span><input type="number" min={1} max={100} value={questions} disabled={saving} onChange={e=>setQuestions(Math.max(1,Math.min(100,Number(e.target.value)||1)))}/><small>Between 1 and 100 questions</small></label>
        <label className="field"><span>Practice minutes per day</span><input type="number" min={5} max={360} step={5} value={minutes} disabled={saving} onChange={e=>setMinutes(Math.max(5,Math.min(360,Number(e.target.value)||5)))}/><small>Between 5 and 360 minutes</small></label>
        <button type="button" className="button button-primary button-wide" onClick={saveGoal} disabled={saving}><Save size={15}/>{saving ? 'Saving…' : 'Save daily goals'}</button>
      </section>
    </div>

    <section className="panel study-activity-panel">
      <div className="study-panel-head"><div><div className="section-eyebrow">CONSISTENCY TRACKER</div><h3>Last 30 days</h3><p>Each square represents a day with at least one completed practice session.</p></div><div className="activity-legend"><span>Less</span>{[0,1,2,3,4].map(level=><i key={level} className={`activity-cell level-${level}`}/>)}<span>More</span></div></div>
      <div className="activity-grid" role="list" aria-label="Practice activity over the last 30 days">
        {plan.recentActivity.map(day=><div key={day.date} role="listitem" className={intensity(day)} title={`${day.date}: ${day.questionsCompleted} questions, ${day.minutesPracticed} minutes, ${day.quizAttempts} sessions`} aria-label={`${day.date}: ${day.quizAttempts ? `${day.questionsCompleted} questions practiced` : 'No practice recorded'}`}/>) }
      </div>
      <div className="activity-week-row">{week.map(day=><span key={day.date}>{new Intl.DateTimeFormat(undefined,{weekday:'short'}).format(new Date(`${day.date}T12:00:00`))}</span>)}</div>
    </section>
  </div>
}
