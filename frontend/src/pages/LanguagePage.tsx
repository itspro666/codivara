import { useEffect, useMemo, useState } from 'react'
import { ArrowLeft, ArrowRight, BookOpen, CheckCircle2, ChevronDown, Code2, ExternalLink, FileQuestion, GraduationCap, Layers3, Search, Sparkles } from 'lucide-react'
import { Link, useParams, useSearchParams } from 'react-router-dom'
import { get } from '../lib/api'
import { ErrorBanner, LoadingState } from '../components/Ui'

type Topic = {
  id: number
  title: string
  slug: string
  description: string
  learningLevel: string
  sortOrder: number
  referenceCount: number
  tutorialCount: number
  interviewCount: number
}
type Language = {
  id: number
  name: string
  slug: string
  description: string
  versionLabel: string
  overview: string
  audience: string
  officialDocsUrl: string
}
type LearningResource = {
  id: number
  title: string
  slug: string
  summary?: string
  difficulty?: string
  estimatedMinutes?: number
  questionText?: string
  languageName: string
  languageSlug: string
  topicTitle?: string
  topicSlug?: string
}
type ResourceKind = 'reference' | 'tutorials' | 'interviews'

const levels = [
  { key: 'BEGINNER', label: 'Beginner' },
  { key: 'INTERMEDIATE', label: 'Intermediate' },
  { key: 'ADVANCED', label: 'Advanced' },
  { key: 'EXPERT', label: 'Expert' },
]
const resourceKinds: { key: ResourceKind; label: string; icon: typeof BookOpen; description: string }[] = [
  { key: 'reference', label: 'Reference', icon: BookOpen, description: 'Concept explanations and language behavior' },
  { key: 'tutorials', label: 'Tutorials', icon: GraduationCap, description: 'Guided lessons and practical walkthroughs' },
  { key: 'interviews', label: 'Interview prep', icon: FileQuestion, description: 'Questions and deeper technical answers' },
]

export default function LanguagePage() {
  const { slug = '' } = useParams()
  const [searchParams, setSearchParams] = useSearchParams()
  const [language, setLanguage] = useState<Language | null>(null)
  const [topics, setTopics] = useState<Topic[]>([])
  const [resources, setResources] = useState<Record<ResourceKind, LearningResource[]>>({ reference: [], tutorials: [], interviews: [] })
  const [topicQuery, setTopicQuery] = useState('')
  const [error, setError] = useState('')
  const [resourceError, setResourceError] = useState('')
  const [loading, setLoading] = useState(true)
  const [resourcesLoading, setResourcesLoading] = useState(false)

  const selectedSlug = searchParams.get('topic') || ''
  const selectedTopic = useMemo(() => topics.find(topic => topic.slug === selectedSlug) || topics[0] || null, [topics, selectedSlug])
  const selectedIndex = selectedTopic ? topics.findIndex(topic => topic.id === selectedTopic.id) : -1
  const filteredTopics = useMemo(() => {
    const query = topicQuery.trim().toLowerCase()
    return query ? topics.filter(topic => `${topic.title} ${topic.description}`.toLowerCase().includes(query)) : topics
  }, [topics, topicQuery])

  useEffect(() => {
    let active = true
    setLoading(true)
    setError('')
    Promise.all([
      get<Language>(`/learning-content/languages/${encodeURIComponent(slug)}`),
      get<Topic[]>(`/learning-content/languages/${encodeURIComponent(slug)}/topics`),
    ]).then(([nextLanguage, nextTopics]) => {
      if (!active) return
      setLanguage(nextLanguage)
      setTopics(nextTopics)
      const requested = new URLSearchParams(window.location.search).get('topic')
      if (requested && nextTopics.some(topic => topic.slug === requested)) return
      if (nextTopics[0]) setSearchParams({ topic: nextTopics[0].slug }, { replace: true })
    }).catch(reason => {
      if (active) setError(reason instanceof Error ? reason.message : 'Unable to load this language curriculum.')
    }).finally(() => { if (active) setLoading(false) })
    return () => { active = false }
  }, [slug, setSearchParams])

  useEffect(() => {
    if (!selectedTopic || !slug) return
    let active = true
    setResourcesLoading(true)
    setResourceError('')
    const query = new URLSearchParams({ language: slug, topic: selectedTopic.slug })
    Promise.all([
      get<LearningResource[]>(`/learning-content/reference?${query}`),
      get<LearningResource[]>(`/learning-content/tutorials?${query}`),
      get<LearningResource[]>(`/learning-content/interviews?${query}`),
    ]).then(([reference, tutorials, interviews]) => {
      if (active) setResources({ reference, tutorials, interviews })
    }).catch(reason => {
      if (active) setResourceError(reason instanceof Error ? reason.message : 'Published learning resources could not be loaded.')
    }).finally(() => { if (active) setResourcesLoading(false) })
    return () => { active = false }
  }, [selectedTopic, slug])

  const chooseTopic = (topic: Topic) => setSearchParams({ topic: topic.slug })
  const moveTopic = (offset: number) => {
    const next = topics[selectedIndex + offset]
    if (next) chooseTopic(next)
  }

  if (loading) return <LoadingState label="Building your learning workspace…" />
  if (!language) return <div className="page-stack">{error && <ErrorBanner message={error} />}<Link to="/languages" className="text-link"><ArrowLeft size={15} /> Back to languages</Link></div>

  const totalPublished = selectedTopic ? selectedTopic.referenceCount + selectedTopic.tutorialCount + selectedTopic.interviewCount : 0

  return (
    <div className="language-workspace">
      <aside className="learning-toc" aria-label={`${language.name} course navigation`}>
        <div className="learning-toc-head">
          <Link to="/languages" className="learning-back-link"><ArrowLeft size={14} /> All languages</Link>
          <div className="learning-language-mark"><Code2 size={19} /></div>
          <h2>{language.name}</h2>
          <p>{language.versionLabel} learning path</p>
          <div className="learning-toc-count"><Layers3 size={13} /> {topics.length} curriculum topics</div>
        </div>
        <label className="learning-topic-search">
          <Search size={14} />
          <input value={topicQuery} onChange={event => setTopicQuery(event.target.value)} placeholder="Find a topic…" aria-label="Find a curriculum topic" />
        </label>
        <nav className="learning-topic-nav">
          {levels.map(level => {
            const items = filteredTopics.filter(topic => topic.learningLevel === level.key)
            if (!items.length) return null
            const isSelectedLevel = items.some(topic => topic.slug === selectedTopic?.slug)
            return (
              <details className="learning-level-group" key={level.key} open={isSelectedLevel || Boolean(topicQuery)}>
                <summary><span>{level.label}</span><small>{items.length}</small><ChevronDown size={13} /></summary>
                <div className="learning-topic-items">
                  {items.map((topic, index) => (
                    <button key={topic.id} type="button" className={topic.slug === selectedTopic?.slug ? 'active' : ''} onClick={() => chooseTopic(topic)} aria-current={topic.slug === selectedTopic?.slug ? 'page' : undefined}>
                      <span className="learning-topic-index">{String(topic.sortOrder || index + 1).padStart(2, '0')}</span>
                      <span className="learning-topic-name">{topic.title}</span>
                      {topic.slug === selectedTopic?.slug && <span className="learning-topic-current" aria-label="Current topic"><CheckCircle2 size={13} /></span>}
                    </button>
                  ))}
                </div>
              </details>
            )
          })}
          {filteredTopics.length === 0 && <p className="learning-topic-empty">No topics match “{topicQuery}”.</p>}
        </nav>
      </aside>

      <main className="learning-lesson">
        {error && <ErrorBanner message={error} />}
        <div className="learning-crumbs"><Link to="/languages">Languages</Link><span>/</span><span>{language.name}</span><span>/</span><strong>{selectedTopic?.title || 'Curriculum'}</strong></div>
        <div className="learning-lesson-topline"><span className="learning-kicker"><Sparkles size={13} /> STRUCTURED LEARNING PATH</span><span className="learning-version">{language.versionLabel}</span></div>
        <h1>{selectedTopic?.title || `${language.name} learning path`}</h1>
        <p className="learning-lead">{selectedTopic?.description || language.overview}</p>
        <div className="learning-topic-meta">
          <span><Layers3 size={14} /> {selectedTopic?.learningLevel?.toLowerCase() || 'curriculum'} level</span>
          <span><BookOpen size={14} /> {totalPublished} published resources</span>
        </div>

        <section className="learning-intro-card">
          <div className="learning-intro-icon"><Code2 size={20} /></div>
          <div>
            <span className="learning-section-label">IN THIS TOPIC</span>
            <h2>Understand the concept. Explore the details. Put it into practice.</h2>
            <p>{selectedTopic?.description || language.overview} Use the learning resources below to move from the core idea to deeper technical understanding.</p>
          </div>
        </section>

        <div className="learning-section-heading">
          <div><span className="learning-section-label">YOUR LEARNING MATERIAL</span><h2>Explore this topic</h2></div>
          <span className="learning-published-count">{totalPublished} published</span>
        </div>
        {resourceError && <ErrorBanner message={resourceError} />}
        {resourcesLoading ? <LoadingState label="Finding published lessons and references…" /> : (
          <div className="learning-resource-grid">
            {resourceKinds.map(kind => {
              const items = resources[kind.key]
              const Icon = kind.icon
              const count = selectedTopic ? kind.key === 'reference' ? selectedTopic.referenceCount : kind.key === 'tutorials' ? selectedTopic.tutorialCount : selectedTopic.interviewCount : 0
              return (
                <section className="learning-resource-panel" key={kind.key}>
                  <div className="learning-resource-heading"><span><Icon size={17} /></span><div><h3>{kind.label}</h3><small>{kind.description}</small></div><b>{count}</b></div>
                  {items.length ? <div className="learning-resource-list">
                    {items.map(item => {
                      const path = kind.key === 'reference' ? 'reference' : kind.key
                      return <Link className="learning-resource-item" key={item.id} to={`/${path}/${item.id}`}>
                        <span><strong>{item.title}</strong><small>{item.summary || item.questionText || 'Open this published learning resource.'}</small></span>
                        <ArrowRight size={15} />
                      </Link>
                    })}
                  </div> : <div className="learning-resource-empty"><span>Content is being prepared</span><p>No reviewed {kind.label.toLowerCase()} are published for this topic yet. Draft material remains private until it passes the review process.</p></div>}
                  <Link className="learning-resource-browse" to={`/${kind.key}?language=${language.slug}&topic=${selectedTopic?.slug || ''}`}>Browse all {kind.label.toLowerCase()} <ArrowRight size={13} /></Link>
                </section>
              )
            })}
          </div>
        )}

        <div className="learning-topic-pagination">
          <button type="button" onClick={() => moveTopic(-1)} disabled={selectedIndex <= 0}><ArrowLeft size={15} /><span><small>PREVIOUS TOPIC</small><strong>{topics[selectedIndex - 1]?.title || 'Start of path'}</strong></span></button>
          <button type="button" onClick={() => moveTopic(1)} disabled={selectedIndex < 0 || selectedIndex >= topics.length - 1}><span><small>NEXT TOPIC</small><strong>{topics[selectedIndex + 1]?.title || 'End of path'}</strong></span><ArrowRight size={15} /></button>
        </div>
      </main>

      <aside className="learning-context-rail" aria-label="Language learning information">
        <section className="learning-context-card">
          <span className="learning-section-label">ABOUT THIS PATH</span>
          <h3>{language.name}, step by step.</h3>
          <p>{language.overview}</p>
          {language.audience && <div className="learning-audience"><b>Designed for</b><span>{language.audience}</span></div>}
          {language.officialDocsUrl && <a href={language.officialDocsUrl} target="_blank" rel="noopener noreferrer" className="learning-official-link">Official documentation <ExternalLink size={13} /></a>}
        </section>
        <section className="learning-context-card learning-progress-card">
          <div className="learning-progress-icon"><BookOpen size={17} /></div>
          <h3>Learn at your pace</h3>
          <p>Follow the topic order or jump directly to a concept. Use the previous and next controls to move through this curriculum.</p>
          <div className="learning-path-stat"><strong>{topics.length}</strong><span>published curriculum topics</span></div>
        </section>
        <Link to="/search" className="learning-search-cta"><Search size={16} /><span><b>Looking for something?</b><small>Search across Codivara</small></span><ArrowRight size={15} /></Link>
      </aside>
    </div>
  )
}
