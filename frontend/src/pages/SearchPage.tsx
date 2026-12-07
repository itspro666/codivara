import { useEffect, useMemo, useState } from 'react'
import { ArrowUpRight, BookOpen, Code2, FileQuestion, GraduationCap, Search, Sparkles } from 'lucide-react'
import { Link, useLocation, useNavigate } from 'react-router-dom'
import { get } from '../lib/api'
import { EmptyState, ErrorBanner, LoadingState, PageHeading } from '../components/Ui'

type SearchItem = {
  type: 'LANGUAGE' | 'TOPIC' | 'DSA_TOPIC' | 'REFERENCE' | 'TUTORIAL' | 'INTERVIEW' | 'QUESTION'
  title: string
  description: string
  slug?: string
  url: string
  languageName?: string
  topicTitle?: string
  meta?: string
  matchedIn?: string
  score: number
}
type SearchResponse = { query: string; normalizedQuery: string; intent: string; total: number; results: SearchItem[] }

const filters = [
  { value: 'ALL', label: 'All results' }, { value: 'LANGUAGES', label: 'Languages' },
  { value: 'TOPICS', label: 'Topics' }, { value: 'DSA', label: 'DSA' }, { value: 'REFERENCE', label: 'Reference' },
  { value: 'TUTORIALS', label: 'Tutorials' }, { value: 'INTERVIEWS', label: 'Interviews' },
  { value: 'QUESTIONS', label: 'Question bank' },
]
const typeLabel: Record<SearchItem['type'], string> = {
  LANGUAGE: 'Language overview', TOPIC: 'Curriculum topic', DSA_TOPIC: 'DSA topic', REFERENCE: 'Language reference',
  TUTORIAL: 'Practical tutorial', INTERVIEW: 'Interview preparation', QUESTION: 'Question bank',
}
const typeIcon = (type: SearchItem['type']) => {
  if (type === 'LANGUAGE' || type === 'TOPIC' || type === 'DSA_TOPIC') return <Code2 size={16}/>
  if (type === 'TUTORIAL') return <GraduationCap size={16}/>
  if (type === 'INTERVIEW' || type === 'QUESTION') return <FileQuestion size={16}/>
  return <BookOpen size={16}/>
}

export default function SearchPage() {
  const location = useLocation()
  const navigate = useNavigate()
  const params = useMemo(() => new URLSearchParams(location.search), [location.search])
  const query = params.get('q') || ''
  const filter = params.get('type') || 'ALL'
  const [response, setResponse] = useState<SearchResponse | null>(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')

  useEffect(() => {
    if (!query.trim()) { setResponse(null); setError(''); setLoading(false); return }
    let active = true
    setLoading(true); setError(''); setResponse(null)
    const qs = new URLSearchParams({ q: query, limit: '50' })
    if (filter !== 'ALL') qs.set('type', filter)
    get<SearchResponse>(`/search?${qs.toString()}`)
      .then(data => { if (active) setResponse(data) })
      .catch(err => { if (active) setError(err.message || 'Search failed. Please try again.') })
      .finally(() => { if (active) setLoading(false) })
    return () => { active = false }
  }, [query, filter])

  const setFilter = (value: string) => {
    const next = new URLSearchParams(location.search)
    next.set('type', value)
    navigate(`/search?${next.toString()}`)
  }

  const grouped = useMemo(() => {
    const groups = new Map<string, SearchItem[]>()
    for (const item of response?.results || []) {
      const key = item.type
      groups.set(key, [...(groups.get(key) || []), item])
    }
    return [...groups.entries()]
  }, [response])

  return <div className="page-stack search-page">
    <PageHeading eyebrow="UNIVERSAL CODE & KNOWLEDGE SEARCH" title="Search Codivara" description="Find programming languages, DSA topics, reference articles, tutorials and interview questions from one place." />
    <div className="search-page-query"><Search size={19}/><div><b>{query || 'Explore the knowledge library'}</b><small>{query ? 'Showing matches across Codivara learning content' : 'Search for a language, DSA pattern, concept or question'}</small></div></div>
    {!query && <div className="search-welcome panel-card"><div className="search-welcome-icon"><Sparkles size={20}/></div><h3>What would you like to learn?</h3><p>Try a broad question such as “What is Java?” or a focused concept such as “Python list comprehension”.</p><div className="search-examples">{['What is Java?', 'Python', 'Java inheritance', 'C vs C++', 'SQL joins', 'HashMap interview questions'].map(term => <button key={term} onClick={() => navigate(`/search?q=${encodeURIComponent(term)}`)}>{term}<ArrowUpRight size={13}/></button>)}</div></div>}
    {query && <>
      <div className="search-filter-row" role="tablist" aria-label="Filter search results">
        {filters.map(item => <button key={item.value} role="tab" aria-selected={filter === item.value} className={filter === item.value ? 'active' : ''} onClick={() => setFilter(item.value)}>{item.label}</button>)}
      </div>
      {error && <ErrorBanner message={error}/>}
      {loading ? <LoadingState label="Searching languages, DSA topics and learning content…"/> : response && <>
        <div className="search-result-summary"><b>{response.total}</b> {response.total === 1 ? 'result' : 'results'} for <strong>“{query}”</strong>{response.intent === 'LANGUAGE_OVERVIEW' && <span className="search-intent"><Code2 size={13}/> Language overview detected</span>}</div>
        {response.results.length === 0 ? <EmptyState title="No matching content found" description="Try a broader phrase, a language name, or a shorter topic keyword. Only published learning content appears in search."/> : <div className="search-results-groups">
          {grouped.map(([group, items]) => <section className="search-result-group" key={group}>
            <div className="search-group-heading"><span>{typeIcon(items[0].type)}</span><h3>{typeLabel[items[0].type]}</h3><small>{items.length}</small></div>
            <div className="search-result-list">{items.map((item, index) => <Link className="search-result-card" to={item.url} key={`${item.type}-${item.url}-${index}`}>
              <div className="search-result-card-main"><div className="search-result-kicker">{item.languageName || 'Codivara'}{item.topicTitle ? ` · ${item.topicTitle}` : ''}</div><h4>{item.title}</h4><p>{item.description || `Open this ${typeLabel[item.type].toLowerCase()} resource.`}</p><div className="search-result-meta">{item.meta && <span>{item.meta}</span>}<span>{typeLabel[item.type]}</span></div></div>
              <ArrowUpRight size={17}/>
            </Link>)}</div>
          </section>)}
        </div>}
      </>}
    </>}
  </div>
}
