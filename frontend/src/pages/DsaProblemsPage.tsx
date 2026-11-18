import { useEffect, useMemo, useState } from 'react'
import { ArrowLeft, ArrowUpRight, CheckCircle2, Circle, Code2, Search, Target } from 'lucide-react'
import { Link } from 'react-router-dom'
import { EmptyState, ErrorBanner, LoadingState, PageHeading } from '../components/Ui'
import { get } from '../lib/api'

type Problem = {
  id: number; slug: string; title: string; difficulty: 'EASY' | 'MEDIUM' | 'HARD'
  summary: string; topicSlug: string; topicTitle: string; categorySlug: string; categoryTitle: string
  attemptCount: number; solved: boolean
}
type Category = { slug: string; title: string }

const difficulties = ['ALL', 'EASY', 'MEDIUM', 'HARD'] as const
const states = ['ALL', 'UNSOLVED', 'ATTEMPTED', 'SOLVED'] as const

export default function DsaProblemsPage() {
  const [problems, setProblems] = useState<Problem[]>([])
  const [categories, setCategories] = useState<Category[]>([])
  const [query, setQuery] = useState('')
  const [difficulty, setDifficulty] = useState<(typeof difficulties)[number]>('ALL')
  const [state, setState] = useState<(typeof states)[number]>('ALL')
  const [category, setCategory] = useState('ALL')
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')

  useEffect(() => {
    let active = true
    Promise.all([get<Problem[]>('/dsa/exercises'), get<Category[]>('/dsa/categories')])
      .then(([items, groups]) => { if (active) { setProblems(items); setCategories(groups) } })
      .catch(reason => { if (active) setError(reason instanceof Error ? reason.message : 'Could not load the problem set.') })
      .finally(() => { if (active) setLoading(false) })
    return () => { active = false }
  }, [])

  const visible = useMemo(() => {
    const term = query.trim().toLowerCase()
    return problems.filter(problem =>
      (difficulty === 'ALL' || problem.difficulty === difficulty) &&
      (category === 'ALL' || problem.categorySlug === category) &&
      (state === 'ALL' || (state === 'SOLVED' && problem.solved) ||
        (state === 'ATTEMPTED' && !problem.solved && problem.attemptCount > 0) ||
        (state === 'UNSOLVED' && !problem.solved && problem.attemptCount === 0)) &&
      (!term || `${problem.title} ${problem.topicTitle} ${problem.categoryTitle} ${problem.summary}`.toLowerCase().includes(term))
    )
  }, [problems, query, difficulty, state, category])

  const solved = problems.filter(problem => problem.solved).length
  const attempted = problems.filter(problem => !problem.solved && problem.attemptCount > 0).length

  if (loading) return <LoadingState label="Loading coding problems…" />

  return <div className="page-stack dsa-problems-page">
    <Link to="/dsa" className="text-link"><ArrowLeft size={15}/> Back to DSA learning path</Link>
    <PageHeading eyebrow="CODING PRACTICE · PROBLEM SET" title="Sharpen your problem-solving." description="A focused problem explorer inspired by coding interview platforms. Filter by difficulty, topic and your own practice status." actions={<span className="dsa-release-pill"><Code2 size={14}/> Coding workspace</span>} />
    {error && <ErrorBanner message={error}/>}
    <section className="dsa-problem-overview">
      <div><span>Published problems</span><b>{problems.length}</b></div>
      <div><span>Solved</span><b>{solved}</b></div>
      <div><span>Attempted</span><b>{attempted}</b></div>
      <div><span>Topics</span><b>{new Set(problems.map(problem => problem.topicSlug)).size}</b></div>
    </section>
    <section className="dsa-problem-toolbar panel-card">
      <label className="dsa-problem-search"><Search size={17}/><input value={query} onChange={event => setQuery(event.target.value)} placeholder="Search problems, topics or concepts…" aria-label="Search coding problems"/></label>
      <label className="dsa-problem-select">Topic area<select value={category} onChange={event => setCategory(event.target.value)}><option value="ALL">All topics</option>{categories.map(item => <option value={item.slug} key={item.slug}>{item.title}</option>)}</select></label>
      <div className="dsa-problem-filter-row" role="group" aria-label="Filter by difficulty">{difficulties.map(item => <button type="button" key={item} className={difficulty === item ? 'active' : ''} onClick={() => setDifficulty(item)}>{item === 'ALL' ? 'All levels' : item.toLowerCase()}</button>)}</div>
      <div className="dsa-problem-filter-row status" role="group" aria-label="Filter by practice status">{states.map(item => <button type="button" key={item} className={state === item ? 'active' : ''} onClick={() => setState(item)}>{item === 'ALL' ? 'All status' : item.toLowerCase()}</button>)}</div>
    </section>
    <section className="dsa-problem-table panel-card" aria-label="Coding problems">
      <div className="dsa-problem-table-head"><span>Problem</span><span>Topic</span><span>Difficulty</span><span>Status</span><span/></div>
      {visible.length === 0 ? <EmptyState title="No problems found" description="Try changing the search term or filters."/> : visible.map((problem, index) => <article className="dsa-problem-row" key={problem.id}>
        <div className="dsa-problem-name"><span className="dsa-problem-index">{String(index + 1).padStart(2, '0')}</span><div><Link to={`/dsa/${problem.topicSlug}#exercise-${problem.id}`}>{problem.title}<ArrowUpRight size={13}/></Link><small>{problem.categoryTitle}</small></div></div>
        <span className="dsa-problem-topic"><Target size={13}/>{problem.topicTitle}</span>
        <span className={`dsa-level ${problem.difficulty.toLowerCase()}`}>{problem.difficulty.toLowerCase()}</span>
        <span className={`dsa-problem-status ${problem.solved ? 'solved' : problem.attemptCount ? 'attempted' : ''}`}>{problem.solved ? <><CheckCircle2 size={14}/> Solved</> : problem.attemptCount ? <><Code2 size={14}/> Attempted</> : <><Circle size={13}/> Not started</>}</span>
        <Link className="dsa-problem-open" to={`/dsa/${problem.topicSlug}#exercise-${problem.id}`} aria-label={`Open ${problem.title}`}>Solve <ArrowUpRight size={14}/></Link>
      </article>)}
      <div className="dsa-problem-table-foot">Showing {visible.length} of {problems.length} published problems · execution remains governed by each exercise’s secure runner configuration</div>
    </section>
  </div>
}
