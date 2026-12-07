import { useEffect, useMemo, useState } from 'react'
import { Search, SlidersHorizontal, X } from 'lucide-react'
import { useSearchParams } from 'react-router-dom'
import { get } from '../lib/api'
import type { Page, Question, Technology, Topic } from '../lib/api'
import { EmptyState, ErrorBanner, LoadingState, PageHeading, QuestionCard } from '../components/Ui'

function safeId(value: string | null) {
  return value && /^[1-9]\d*$/.test(value) ? value : ''
}

function safeDifficulty(value: string | null) {
  return ['BEGINNER', 'INTERMEDIATE', 'ADVANCED', 'EXPERT'].includes(value ?? '') ? value ?? '' : ''
}

function safePage(value: string | null) {
  if (value == null || !/^\d+$/.test(value)) return 0
  const parsed = Number(value)
  return Number.isSafeInteger(parsed) && parsed >= 0 ? parsed : 0
}

export default function QuestionsPage() {
  const [params, setParams] = useSearchParams()
  const search = params.get('search') ?? ''
  const technologyId = safeId(params.get('technologyId'))
  const topicId = safeId(params.get('topicId'))
  const difficulty = safeDifficulty(params.get('difficulty'))
  const page = safePage(params.get('page'))

  const [technologies, setTechnologies] = useState<Technology[]>([])
  const [topics, setTopics] = useState<Topic[]>([])
  const [catalogError, setCatalogError] = useState('')
  const [pageData, setPageData] = useState<Page<Question> | null>(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')

  useEffect(() => {
    let active = true
    Promise.all([
      get<Technology[]>('/catalog/technologies'),
      get<Topic[]>('/catalog/topics'),
    ])
      .then(([technologyItems, topicItems]) => {
        if (!active) return
        setTechnologies(technologyItems)
        setTopics(topicItems)
      })
      .catch((reason: unknown) => {
        if (active) setCatalogError(reason instanceof Error ? reason.message : 'Could not load the question filters.')
      })
    return () => { active = false }
  }, [])

  const requestQuery = useMemo(() => {
    const query = new URLSearchParams()
    if (search.trim()) query.set('search', search.trim().slice(0, 120))
    if (technologyId) query.set('technologyId', technologyId)
    if (topicId) query.set('topicId', topicId)
    if (difficulty) query.set('difficulty', difficulty)
    query.set('page', String(page))
    query.set('size', '12')
    return query.toString()
  }, [search, technologyId, topicId, difficulty, page])

  useEffect(() => {
    let active = true
    setLoading(true)
    setError('')
    setPageData(null)
    const timer = window.setTimeout(() => {
      get<Page<Question>>(`/questions?${requestQuery}`)
        .then((data) => { if (active) setPageData(data) })
        .catch((reason: unknown) => {
          if (active) setError(reason instanceof Error ? reason.message : 'Could not load questions.')
        })
        .finally(() => { if (active) setLoading(false) })
    }, 180)
    return () => {
      active = false
      window.clearTimeout(timer)
    }
  }, [requestQuery])

  const updateFilter = (key: string, value: string) => {
    const next = new URLSearchParams(params)
    if (value) next.set(key, value)
    else next.delete(key)
    next.delete('page')
    if (key === 'technologyId') next.delete('topicId')
    setParams(next, { replace: true })
  }

  const clearFilters = () => setParams(new URLSearchParams(), { replace: true })

  const updatePage = (nextPage: number) => {
    const next = new URLSearchParams(params)
    if (nextPage > 0) next.set('page', String(nextPage))
    else next.delete('page')
    setParams(next, { replace: true })
  }

  const visibleTopics = topics.filter((topic) => !technologyId || String(topic.technologyId) === technologyId)

  return (
    <div className="page-stack">
      <PageHeading
        eyebrow="THE INTERVIEW QUESTION BANK"
        title="Questions worth understanding"
        description="Search practical interview prompts across Java, Spring, distributed systems, databases and the tools used to ship reliable software."
        actions={<div className="library-count"><SlidersHorizontal size={15} />{pageData?.totalElements ?? '—'} questions</div>}
      />
      {catalogError && <ErrorBanner message={catalogError} />}
      {error && <ErrorBanner message={error} />}

      <section className="question-filters panel" aria-label="Question filters">
        <label className="question-search">
          <Search size={18} />
          <input
            aria-label="Search interview questions"
            placeholder="Search a concept, keyword or question..."
            value={search}
            maxLength={120}
            onChange={(event) => updateFilter('search', event.target.value)}
          />
          {search && <button type="button" className="clear-search" aria-label="Clear search" onClick={() => updateFilter('search', '')}><X size={15} /></button>}
        </label>
        <div className="filter-selects">
          <label className="sr-only" htmlFor="technology-filter">Technology</label>
          <select id="technology-filter" value={technologyId} onChange={(event) => updateFilter('technologyId', event.target.value)}>
            <option value="">All technologies</option>
            {technologies.map((technology) => <option key={technology.id} value={technology.id}>{technology.name}</option>)}
          </select>
          <label className="sr-only" htmlFor="topic-filter">Topic</label>
          <select id="topic-filter" value={topicId} onChange={(event) => updateFilter('topicId', event.target.value)}>
            <option value="">All topics</option>
            {visibleTopics.map((topic) => <option key={topic.id} value={topic.id}>{topic.title}</option>)}
          </select>
          <label className="sr-only" htmlFor="difficulty-filter">Difficulty</label>
          <select id="difficulty-filter" value={difficulty} onChange={(event) => updateFilter('difficulty', event.target.value)}>
            <option value="">All levels</option>
            <option value="BEGINNER">Beginner</option>
            <option value="INTERMEDIATE">Intermediate</option>
            <option value="ADVANCED">Advanced</option>
            <option value="EXPERT">Expert</option>
          </select>
          <button className="button button-secondary filter-submit" type="button" onClick={clearFilters}>Clear filters</button>
        </div>
      </section>

      {loading ? <LoadingState label="Finding relevant questions…" /> : error ? null : pageData?.content.length ? (
        <>
          <div className="results-heading"><span>Showing <b>{pageData.content.length}</b> of <b>{pageData.totalElements}</b> questions</span><span>Sorted by newest</span></div>
          <div className="question-grid question-results">{pageData.content.map((question) => <QuestionCard question={question} key={question.id} />)}</div>
          <div className="pagination">
            <button disabled={pageData.number === 0} onClick={() => updatePage(Math.max(0, pageData.number - 1))}>Previous</button>
            <span>Page {pageData.number + 1} of {Math.max(1, pageData.totalPages)}</span>
            <button disabled={pageData.number + 1 >= pageData.totalPages} onClick={() => updatePage(pageData.number + 1)}>Next</button>
          </div>
        </>
      ) : (
        <EmptyState title="No questions found" description="Try a broader keyword or remove one of the filters." />
      )}
    </div>
  )
}
