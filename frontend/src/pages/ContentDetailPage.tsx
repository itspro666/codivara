import { useEffect, useMemo, useState } from 'react'
import { ArrowLeft, BookOpen, ExternalLink, FileQuestion, GraduationCap, Link2, ShieldCheck } from 'lucide-react'
import { Link, useParams } from 'react-router-dom'
import { get } from '../lib/api'
import { ErrorBanner, LoadingState } from '../components/Ui'
import MarkdownView from './MarkdownView'
import './learning-workspace.css'

type ContentKind = 'reference' | 'tutorials' | 'interviews'
type RelatedContent = { id: number; contentType: 'REFERENCE' | 'TUTORIAL' | 'INTERVIEW'; title: string; languageSlug: string; topicSlug?: string | null }
type Topic = { id: number; title: string; slug: string; learningLevel: string; sortOrder: number }
type Detail = {
  id: number; title: string; summary?: string | null; languageName: string; languageSlug: string
  topicTitle?: string | null; topicSlug?: string | null; difficulty?: string | null; estimatedMinutes?: number | null
  questionText?: string | null; shortAnswer?: string | null; detailedAnswer?: string | null; contentMarkdown?: string | null
  codeLanguage?: string | null; languageVersion?: string | null; codeExample?: string | null; expectedOutput?: string | null
  walkthrough?: string | null; explanation?: string | null; commonMistakes?: string | null; bestPractices?: string | null
  projectExercise?: string | null; followUpQuestions?: string | null; interviewerIntent?: string | null
  officialSourceUrl?: string | null; sourceSection?: string | null; sourceVersion?: string | null; relatedContent?: RelatedContent[]
}
const detailPath = (type: RelatedContent['contentType']) => type === 'REFERENCE' ? 'reference' : type === 'TUTORIAL' ? 'tutorials' : 'interviews'

export default function ContentDetailPage({ kind }: { kind: ContentKind }) {
  const { id = '' } = useParams()
  const [item, setItem] = useState<Detail | null>(null)
  const [topics, setTopics] = useState<Topic[]>([])
  const [error, setError] = useState('')
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    let active = true
    setLoading(true); setError(''); setItem(null); setTopics([])
    get<Detail>(`/learning-content/${kind}/${id}`)
      .then(async result => {
        if (!active) return
        setItem(result)
        try {
          const list = await get<Topic[]>(`/learning-content/languages/${result.languageSlug}/topics`)
          if (active) setTopics(list)
        } catch { /* Topic navigation is supplementary; keep the lesson readable. */ }
      })
      .catch((reason: unknown) => { if (active) setError(reason instanceof Error ? reason.message : 'Unable to load this learning resource.') })
      .finally(() => { if (active) setLoading(false) })
    return () => { active = false }
  }, [kind, id])

  const sections = useMemo(() => {
    if (!item) return []
    const values: Array<{ id: string; title: string; body: string | null | undefined; format?: 'markdown' | 'text' | 'code' }> = [
      { id: 'overview', title: kind === 'interviews' ? 'Interview question' : 'Lesson overview', body: item.questionText || item.summary, format: 'text' },
      { id: 'short-answer', title: 'Short answer', body: item.shortAnswer, format: 'text' },
      { id: 'content', title: kind === 'reference' ? 'Technical reference' : 'Lesson content', body: item.contentMarkdown, format: 'markdown' },
      { id: 'detailed-answer', title: 'Detailed explanation', body: item.detailedAnswer, format: 'markdown' },
      { id: 'walkthrough', title: 'Step-by-step walkthrough', body: item.walkthrough, format: 'markdown' },
      { id: 'explanation', title: 'Why this works', body: item.explanation, format: 'markdown' },
      { id: 'code-example', title: 'Code example', body: item.codeExample, format: 'code' },
      { id: 'expected-output', title: 'Expected output', body: item.expectedOutput, format: 'code' },
      { id: 'common-mistakes', title: 'Common mistakes', body: item.commonMistakes, format: 'markdown' },
      { id: 'best-practices', title: 'Best practices', body: item.bestPractices, format: 'markdown' },
      { id: 'project-exercise', title: 'Practice exercise', body: item.projectExercise, format: 'markdown' },
      { id: 'follow-up', title: 'Follow-up questions', body: item.followUpQuestions, format: 'markdown' },
      { id: 'interviewer-intent', title: 'What the interviewer is assessing', body: item.interviewerIntent, format: 'markdown' },
      { id: 'sources', title: 'Research source', body: item.officialSourceUrl, format: 'text' },
    ]
    return values.filter(section => Boolean(section.body))
  }, [item, kind])

  if (loading) return <LoadingState label="Loading learning resource…" />
  if (!item) return <div className="page-stack">{error && <ErrorBanner message={error} />}<Link to={`/${kind}`} className="text-link"><ArrowLeft size={15} /> Back to {kind}</Link></div>

  const typeLabel = kind === 'reference' ? 'Programming language reference' : kind === 'tutorials' ? 'Practical tutorial' : 'Interview preparation'
  const back = `${kind === 'reference' ? '/reference' : `/${kind}`}${item.languageSlug ? `?language=${encodeURIComponent(item.languageSlug)}` : ''}`

  return <div className="page-stack">
    <div className="learning-workspace">
      <nav className="learning-rail" aria-label={`${item.languageName} chapters`}>
        <h3 className="learning-rail-title">{item.languageName} · Chapters</h3>
        <Link to={`/languages/${item.languageSlug}`} className="learning-rail-link"><BookOpen size={14} /> Course overview</Link>
        {['BEGINNER', 'INTERMEDIATE', 'ADVANCED', 'EXPERT'].map(level => {
          const group = topics.filter(topic => topic.learningLevel === level)
          return group.length ? <div key={level}>
            <span className="learning-rail-subtitle">{level.toLowerCase()}</span>
            {group.map(topic => <Link key={topic.id} to={`/${kind}?language=${item.languageSlug}&topic=${topic.slug}`} className={topic.slug === item.topicSlug ? 'learning-rail-link active' : 'learning-rail-link'}>{topic.title}</Link>)}
          </div> : null
        })}
        <span className="learning-rail-subtitle">More learning</span>
        <Link to={`/reference?language=${item.languageSlug}`} className="learning-rail-link"><BookOpen size={14} /> Reference</Link>
        <Link to={`/tutorials?language=${item.languageSlug}`} className="learning-rail-link"><GraduationCap size={14} /> Tutorials</Link>
        <Link to={`/interviews?language=${item.languageSlug}`} className="learning-rail-link"><FileQuestion size={14} /> Interview prep</Link>
      </nav>

      <main className="learning-main">
        <Link to={back} className="text-link"><ArrowLeft size={14} /> Back to {kind}</Link>
        <div className="detail-badges" style={{ marginTop: 18 }}>
          <span className="subtle-badge">{item.languageName}</span>
          {item.topicTitle && <span className="subtle-badge">{item.topicTitle}</span>}
          {item.difficulty && <span className={`difficulty ${item.difficulty.toLowerCase()}`}>{item.difficulty}</span>}
          {item.estimatedMinutes && <span className="subtle-badge">{item.estimatedMinutes} min</span>}
        </div>
        <div className="learning-kicker">{typeLabel} · CODIVARA LEARNING</div>
        <h1 className="learning-title">{item.title}</h1>
        {item.summary && <p className="learning-lead">{item.summary}</p>}
        {sections.map(section => <section className="answer-section" id={section.id} key={section.id}>
          <h3>{section.title}</h3>
          {section.id === 'sources' ? <>
            <a className="text-link" href={item.officialSourceUrl!} target="_blank" rel="noopener noreferrer"><ExternalLink size={14} /> Open primary documentation</a>
            {(item.sourceSection || item.sourceVersion) && <p className="source-detail">{item.sourceSection && <span>Section checked: {item.sourceSection}</span>}{item.sourceVersion && <span>Source version: {item.sourceVersion}</span>}</p>}
            <ShieldCheck size={16} />
          </> : section.format === 'code' ? <pre className="code-window content-code"><code>{section.body}</code></pre> : section.format === 'markdown' ? <MarkdownView source={section.body!} /> : <p>{section.body}</p>}
          {section.id === 'code-example' && <small>{item.codeLanguage || item.languageName} {item.languageVersion || ''}</small>}
        </section>)}
        {item.relatedContent?.length ? <section className="answer-section" id="related-learning">
          <h3><Link2 size={16} /> Related learning</h3>
          <div className="related-learning-list">{item.relatedContent.map(related => <Link className="related-learning-item" key={`${related.contentType}-${related.id}`} to={`/${detailPath(related.contentType)}/${related.id}?language=${encodeURIComponent(related.languageSlug || item.languageSlug)}`}><span>{related.contentType}</span><strong>{related.title}</strong></Link>)}</div>
        </section> : null}
        <div className="learning-detail-nav"><Link to={back}><ArrowLeft size={14} /> All {kind}</Link><Link to={`/languages/${item.languageSlug}`}>Explore {item.languageName} curriculum <BookOpen size={14} /></Link></div>
      </main>

      <aside className="learning-toc" aria-label="On this lesson">
        <h3 className="learning-toc-title">On this lesson</h3>
        {sections.map(section => <a href={`#${section.id}`} key={section.id}>{section.title}</a>)}
        {item.relatedContent?.length ? <a href="#related-learning">Related learning</a> : null}
        <div className="learning-side-card" style={{ marginTop: 14 }}>
          <h3>Keep learning</h3>
          <p>Continue through the {item.languageName} curriculum or explore another content format.</p>
          <Link to={`/languages/${item.languageSlug}`}>Open language path</Link>
        </div>
      </aside>
    </div>
  </div>
}
