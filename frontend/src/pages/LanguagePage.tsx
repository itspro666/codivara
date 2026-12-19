import { useEffect, useState } from 'react'
import { ArrowLeft, BookOpen, ExternalLink, FileQuestion, GraduationCap } from 'lucide-react'
import { Link, useParams } from 'react-router-dom'
import { get } from '../lib/api'
import { ErrorBanner, LoadingState } from '../components/Ui'
import './learning-workspace.css'

type Topic = { id: number; parentId: number | null; title: string; slug: string; description: string; learningLevel: string; sortOrder: number; referenceCount: number; tutorialCount: number; interviewCount: number }
type Language = { id: number; name: string; slug: string; description: string; versionLabel: string; overview: string; audience: string; officialDocsUrl: string }

export default function LanguagePage() {
  const { slug = '' } = useParams()
  const [language, setLanguage] = useState<Language | null>(null)
  const [topics, setTopics] = useState<Topic[]>([])
  const [error, setError] = useState('')
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    let active = true
    setLoading(true); setError('')
    Promise.all([get<Language>(`/learning-content/languages/${slug}`), get<Topic[]>(`/learning-content/languages/${slug}/topics`)])
      .then(([result, list]) => { if (active) { setLanguage(result); setTopics(list) } })
      .catch(reason => { if (active) setError(reason instanceof Error ? reason.message : 'Unable to load this language curriculum.') })
      .finally(() => { if (active) setLoading(false) })
    return () => { active = false }
  }, [slug])

  if (loading) return <LoadingState label="Opening language curriculum…" />
  if (!language) return <div className="page-stack">{error && <ErrorBanner message={error} />}<Link to="/languages">Back to languages</Link></div>

  const groups = ['BEGINNER', 'INTERMEDIATE', 'ADVANCED', 'EXPERT']
  return <div className="page-stack">
    {error && <ErrorBanner message={error} />}
    <div className="learning-workspace">
      <nav className="learning-rail" aria-label={`${language.name} chapters`}>
        <h3 className="learning-rail-title">{language.name} · Chapters</h3>
        <Link to="/languages" className="learning-rail-link"><ArrowLeft size={14} /> All languages</Link>
        {groups.map(level => {
          const group = topics.filter(topic => topic.learningLevel === level && topic.parentId == null)
          return group.length ? <div key={level}>
            <span className="learning-rail-subtitle">{level.toLowerCase()}</span>
            {group.map(topic => <a className="learning-rail-link" key={topic.id} href={`#topic-${topic.slug}`}>{topic.title}</a>)}
          </div> : null
        })}
      </nav>

      <main className="learning-main">
        <div className="learning-kicker">CODIVARA LEARNING PATH · {language.versionLabel}</div>
        <h1 className="learning-title">{language.name} Tutorial</h1>
        <p className="learning-lead">{language.overview || language.description}</p>
        <section className="learning-language-hero">
          <div className="learning-kicker">STRUCTURED CURRICULUM</div>
          <h2>Learn {language.name}, step by step.</h2>
          <p>{language.audience || 'Build strong foundations, practice important concepts and progress toward advanced engineering topics.'}</p>
        </section>
        <div className="page-heading" style={{ marginTop: 26 }}>
          <div><h2>{language.name} chapters</h2><p>Choose a chapter, then open its reference, practical tutorial or interview preparation resources.</p></div>
        </div>
        {groups.map(level => {
          const group = topics.filter(topic => topic.learningLevel === level && topic.parentId == null)
          return group.length ? <section className="answer-section" key={level}>
            <h3>{level[0] + level.slice(1).toLowerCase()} chapters <small>· {group.length} topics</small></h3>
            {group.map((topic, index) => { const children = topics.filter(child => child.parentId === topic.id).sort((a,b) => a.sortOrder-b.sortOrder); return <article className="learning-topic-card" id={`topic-${topic.slug}`} key={topic.id}>
              <div className="learning-topic-number">{String(index + 1).padStart(2, '0')}</div>
              <div>
                <h3>{topic.title}</h3>
                <p>{topic.description}</p>
                {children.length > 0 && <ol className="learning-subtopic-list">{children.map((child, childIndex) => <li key={child.id}><span>{String(childIndex + 1).padStart(2, '0')}</span><div><strong>{child.title}</strong><small>{child.description}</small><div className="learning-topic-actions"><Link to={`/reference?language=${language.slug}&topic=${child.slug}`}><BookOpen size={13} /> Reference · {child.referenceCount}</Link><Link to={`/tutorials?language=${language.slug}&topic=${child.slug}`}><GraduationCap size={13} /> Tutorials · {child.tutorialCount}</Link><Link to={`/interviews?language=${language.slug}&topic=${child.slug}`}><FileQuestion size={13} /> Interview · {child.interviewCount}</Link></div></div></li>)}</ol>}
                <div className="learning-topic-actions">
                  <Link to={`/reference?language=${language.slug}&topic=${topic.slug}`}><BookOpen size={13} /> Reference · {topic.referenceCount}</Link>
                  <Link to={`/tutorials?language=${language.slug}&topic=${topic.slug}`}><GraduationCap size={13} /> Tutorials · {topic.tutorialCount}</Link>
                  <Link to={`/interviews?language=${language.slug}&topic=${topic.slug}`}><FileQuestion size={13} /> Interview · {topic.interviewCount}</Link>
                </div>
              </div>
            </article>})}
          </section> : null
        })}
      </main>

      <aside className="learning-toc">
        <h3 className="learning-toc-title">Learning resources</h3>
        <div className="learning-side-card"><h3>Language reference</h3><p>Detailed explanations of syntax, language behavior and APIs.</p><Link to={`/reference?language=${language.slug}`}>Browse reference</Link></div>
        <div className="learning-side-card"><h3>Practical tutorials</h3><p>Follow guided lessons and work through practical examples.</p><Link to={`/tutorials?language=${language.slug}`}>Browse tutorials</Link></div>
        <div className="learning-side-card"><h3>Interview preparation</h3><p>Review topic-wise questions and prepare clear explanations.</p><Link to={`/interviews?language=${language.slug}`}>Practice interviews</Link></div>
        <div className="learning-side-card"><h3>Official documentation</h3><p>Open the primary language documentation in a new tab.</p><a href={language.officialDocsUrl} target="_blank" rel="noreferrer">Open official docs <ExternalLink size={12} /></a></div>
      </aside>
    </div>
  </div>
}
