import { useEffect, useState } from 'react'
import { ArrowRight, BookOpen, CheckCircle2, Clock3, Flame, Lightbulb, RotateCcw, Sparkles, Target, TrendingUp } from 'lucide-react'
import { Link } from 'react-router-dom'
import { get } from '../lib/api'
import type { LearningRecommendation } from '../lib/api'
import { EmptyState, ErrorBanner, LoadingState, PageHeading } from '../components/Ui'

function destination(item: LearningRecommendation) {
  if (item.focus === 'REVIEW_DUE') return `/revision?topicId=${item.topicId}`
  if (item.focus === 'NEEDS_PRACTICE' || item.focus === 'BUILD_CONFIDENCE') return `/practice?topicId=${item.topicId}`
  return `/questions?topicId=${item.topicId}`
}

function iconFor(focus: string) {
  if (focus === 'REVIEW_DUE') return <Clock3 size={18}/>
  if (focus === 'NEEDS_PRACTICE' || focus === 'BUILD_CONFIDENCE') return <Target size={18}/>
  if (focus === 'CONTINUE_LEARNING') return <TrendingUp size={18}/>
  return <Lightbulb size={18}/>
}

function labelFor(focus: string) {
  if (focus === 'REVIEW_DUE') return 'REVISION PRIORITY'
  if (focus === 'NEEDS_PRACTICE') return 'SKILL TO STRENGTHEN'
  if (focus === 'BUILD_CONFIDENCE') return 'CONFIDENCE BUILDER'
  if (focus === 'CONTINUE_LEARNING') return 'IN PROGRESS'
  return 'NEXT TOPIC'
}

export default function RecommendationsPage() {
  const [items, setItems] = useState<LearningRecommendation[]>([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')

  useEffect(() => {
    let active = true
    get<LearningRecommendation[]>('/learning/recommendations?limit=12')
      .then(data => { if (active) setItems(data) })
      .catch(reason => { if (active) setError(reason instanceof Error ? reason.message : 'Could not load recommendations.') })
      .finally(() => { if (active) setLoading(false) })
    return () => { active = false }
  }, [])

  if (loading) return <LoadingState label="Finding your next best learning steps…"/>

  return <div className="page-stack">
    <PageHeading eyebrow="PERSONALISED LEARNING" title="Your next best steps" description="A practical shortlist built from your mastery marks, revision schedule and topic quiz results. Your recommendations update as you learn." actions={<Link to="/study-plan" className="text-link">View study plan <ArrowRight size={15}/></Link>}/>
    {error && <ErrorBanner message={error}/>}
    <section className="recommendation-intro panel">
      <div className="recommendation-intro-icon"><Sparkles size={22}/></div>
      <div><div className="section-eyebrow">HOW YOUR LIST IS PRIORITISED</div><h3>Focus on the work that moves you forward.</h3><p>Overdue revision comes first, then topics where repeated quiz results show a gap, followed by unfinished and unexplored learning. Each suggestion includes the signal behind it.</p></div>
    </section>
    {error ? null : !items.length ? <EmptyState title="Your learning path is ready" description="Start a topic, mark questions as understood, or complete a focused quiz. Your next steps will appear here as your learning history grows."/> : <div className="recommendation-list">{items.map((item,index)=><article className="recommendation-card panel" key={item.topicId}>
      <div className="recommendation-card-top"><span className={`recommendation-icon focus-${item.focus.toLowerCase()}`}>{iconFor(item.focus)}</span><span className="recommendation-rank">NEXT STEP {String(index+1).padStart(2,'0')}</span><span className="recommendation-focus">{labelFor(item.focus)}</span></div>
      <div className="recommendation-body"><div className="recommendation-copy"><span className="recommendation-tech">{item.technologyName}</span><h3>{item.topicTitle}</h3><h4>{item.headline}</h4><p>{item.reason}</p></div><div className="recommendation-metrics">
        <div><BookOpen size={14}/><span><b>{item.questionCount}</b><small>questions</small></span></div>
        <div><CheckCircle2 size={14}/><span><b>{item.masteredQuestions}</b><small>mastered</small></span></div>
        <div><RotateCcw size={14}/><span><b>{item.dueReviewQuestions}</b><small>due reviews</small></span></div>
        <div><Flame size={14}/><span><b>{item.accuracyPercent == null ? '—' : `${Math.round(item.accuracyPercent)}%`}</b><small>quiz accuracy</small></span></div>
      </div></div>
      <div className="recommendation-card-footer"><span>{item.attemptedQuestions ? `${item.attemptedQuestions} quiz questions attempted` : 'No topic quiz attempts yet'}</span><Link className="button button-primary" to={destination(item)}>{item.actionLabel} <ArrowRight size={15}/></Link></div>
    </article>)}</div>}
  </div>
}
