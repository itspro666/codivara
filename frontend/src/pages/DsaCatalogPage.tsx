import { useEffect, useMemo, useState } from 'react'
import { ArrowRight, Binary, BookOpen, CheckCircle2, Clock3, Code2, Network, Search, Target, Workflow } from 'lucide-react'
import { Link } from 'react-router-dom'
import { EmptyState, ErrorBanner, LoadingState, PageHeading, StatCard } from '../components/Ui'
import { get } from '../lib/api'

type DsaTopic = {
  id: number
  slug: string
  title: string
  level: string
  estimatedMinutes: number
  prerequisites?: string
  summary: string
  categorySlug: string
  categoryTitle: string
  lessonAvailable: boolean
  exerciseCount: number
  interviewQuestionCount: number
}
type DsaCategory = {
  id: number
  slug: string
  title: string
  description: string
  topicCount: number
  availableLessonCount: number
  topics: DsaTopic[]
}
type DsaProgress = { topicSlug: string; status: 'IN_PROGRESS' | 'COMPLETED' }

const levelOptions = ['ALL', 'BEGINNER', 'INTERMEDIATE', 'ADVANCED', 'EXPERT']
const categoryIcons = [Binary, Code2, Workflow, Target, Search, Network, Network, BookOpen]

export default function DsaCatalogPage() {
  const [categories, setCategories] = useState<DsaCategory[]>([])
  const [progress, setProgress] = useState<DsaProgress[]>([])
  const [search, setSearch] = useState('')
  const [level, setLevel] = useState('ALL')
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')

  useEffect(() => {
    let active = true
    Promise.allSettled([get<DsaCategory[]>('/dsa/categories'), get<DsaProgress[]>('/dsa/progress')])
      .then(([catalogResult, progressResult]) => {
        if (!active) return
        if (catalogResult.status === 'rejected') {
          setError(catalogResult.reason?.message || 'Could not load the DSA curriculum.')
          return
        }
        setCategories(catalogResult.value)
        if (progressResult.status === 'fulfilled') setProgress(progressResult.value)
        else setError(progressResult.reason?.message || 'The curriculum loaded, but saved progress is temporarily unavailable.')
      })
      .finally(() => { if (active) setLoading(false) })
    return () => { active = false }
  }, [])

  const progressBySlug = useMemo(() => new Map(progress.map(item => [item.topicSlug, item.status])), [progress])
  const visibleCategories = useMemo(() => {
    const term = search.trim().toLowerCase()
    return categories.map(category => ({
      ...category,
      topics: category.topics.filter(topic =>
        (level === 'ALL' || topic.level === level) &&
        (!term || `${topic.title} ${topic.summary} ${topic.prerequisites || ''}`.toLowerCase().includes(term))
      ),
    })).filter(category => category.topics.length > 0)
  }, [categories, level, search])

  const allTopics = categories.flatMap(category => category.topics)
  const releasedLessons = allTopics.filter(topic => topic.lessonAvailable).length
  const completedTopics = progress.filter(item => item.status === 'COMPLETED').length

  if (loading) return <LoadingState label="Loading the DSA learning path…" />

  return <div className="page-stack dsa-page">
    <PageHeading
      eyebrow="DATA STRUCTURES & ALGORITHMS"
      title="Build problem-solving depth."
      description="A structured path from complexity analysis to core data structures and algorithmic patterns—with interactive traces, exercises, interview reasoning, and language-aware examples."
      actions={<span className="dsa-release-pill"><Workflow size={14} /> Learning path · First release</span>}
    />
    {error && <ErrorBanner message={error} />}

    <section className="dsa-hero panel-card">
      <div className="dsa-hero-copy">
        <span className="dsa-kicker">THINK IN STEPS, NOT JUST SYNTAX</span>
        <h2>Understand the idea.<br /><em>Trace the algorithm.</em><br />Explain the trade-off.</h2>
        <p>Learn what a structure stores, why an algorithm works, where its complexity comes from, and which assumptions make the approach correct.</p>
        <div className="dsa-hero-points"><span><CheckCircle2 size={14}/> Visual learning</span><span><CheckCircle2 size={14}/> Complexity at a glance</span><span><CheckCircle2 size={14}/> Interview practice</span></div>
      </div>
      <div className="dsa-hero-art" aria-hidden="true">
        <div className="dsa-art-node node-a">O(1)</div><div className="dsa-art-node node-b">O(log n)</div><div className="dsa-art-node node-c">O(n)</div><div className="dsa-art-node node-d">O(n log n)</div>
        <div className="dsa-art-orbit orbit-one"/><div className="dsa-art-orbit orbit-two"/><div className="dsa-art-core"><Binary size={38}/></div>
      </div>
    </section>

    <div className="dsa-stats-grid">
      <StatCard label="Curriculum topics" value={allTopics.length} note="Across 8 learning areas" icon={<Network size={19}/>} />
      <StatCard label="Lessons published" value={releasedLessons} note="Only reviewed lessons are counted" icon={<BookOpen size={19}/>} tone="cyan" />
      <StatCard label="Topics completed" value={completedTopics} note="Your saved progress" icon={<CheckCircle2 size={19}/>} tone="green" />
      <StatCard label="Languages" value="4" note="Java · Python · C++ · JavaScript" icon={<Code2 size={19}/>} tone="orange" />
    </div>

    <section className="dsa-catalog-toolbar panel-card">
      <label className="dsa-search"><Search size={17}/><input value={search} onChange={event => setSearch(event.target.value)} placeholder="Search arrays, graphs, recursion…" aria-label="Search DSA topics" /></label>
      <div className="dsa-level-filters" role="group" aria-label="Filter by difficulty">
        {levelOptions.map(option => <button key={option} type="button" className={level === option ? 'active' : ''} onClick={() => setLevel(option)}>{option === 'ALL' ? 'All levels' : option.toLowerCase()}</button>)}
      </div>
    </section>

    {visibleCategories.length === 0 ? <EmptyState title="No topics match that filter" description="Try a broader search or select another difficulty level." /> : visibleCategories.map((category, index) => {
      const Icon = categoryIcons[index % categoryIcons.length]
      return <section className="dsa-category-section" key={category.slug}>
        <div className="dsa-category-heading"><div className="dsa-category-icon"><Icon size={19}/></div><div><span className="section-eyebrow">LEARNING AREA {String(index + 1).padStart(2, '0')}</span><h3>{category.title}</h3><p>{category.description}</p></div><span className="dsa-category-count">{category.topics.length} topics</span></div>
        <div className="dsa-topic-grid">
          {category.topics.map(topic => {
            const status = progressBySlug.get(topic.slug)
            return <Link className={`dsa-topic-card ${topic.lessonAvailable ? '' : 'outline-only'}`} to={`/dsa/${topic.slug}`} key={topic.slug}>
              <div className="dsa-topic-card-top"><span className={`dsa-level ${topic.level.toLowerCase()}`}>{topic.level.toLowerCase()}</span>{status === 'COMPLETED' ? <span className="dsa-completed"><CheckCircle2 size={13}/> Completed</span> : topic.lessonAvailable ? <span className="dsa-released">Lesson ready</span> : <span className="dsa-upcoming">Curriculum</span>}</div>
              <h4>{topic.title}</h4><p>{topic.summary}</p>
              <div className="dsa-topic-meta"><span><Clock3 size={13}/>{topic.estimatedMinutes} min</span><span><Target size={13}/>{topic.exerciseCount} exercises</span><span><BookOpen size={13}/>{topic.interviewQuestionCount} interview</span></div>
              <div className="dsa-topic-footer"><span>{topic.lessonAvailable ? 'Open lesson' : 'View topic outline'}</span><ArrowRight size={15}/></div>
            </Link>
          })}
        </div>
      </section>
    })}

    <div className="dsa-integrity-note"><div><CheckCircle2 size={18}/></div><p><strong>Learning integrity:</strong> unpublished language implementations remain hidden until trusted-runner evidence is attached. Learner code submissions use a separate isolated judge service and are enabled only for exercises with administrator-reviewed contracts and hidden tests.</p></div>
  </div>
}
