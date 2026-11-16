import { useEffect, useState } from 'react'
import { ArrowLeft, BookOpen, ExternalLink, Link2, ShieldCheck } from 'lucide-react'
import { Link, useParams } from 'react-router-dom'
import { get } from '../lib/api'
import { ErrorBanner, LoadingState } from '../components/Ui'
import MarkdownView from './MarkdownView'

type ContentKind = 'reference' | 'tutorials' | 'interviews'
type RelatedContent = {
  id: number
  contentType: 'REFERENCE' | 'TUTORIAL' | 'INTERVIEW'
  title: string
  languageSlug: string
  topicSlug?: string | null
}
type Detail = {
  id: number
  title: string
  summary?: string | null
  languageName: string
  languageSlug: string
  topicTitle?: string | null
  topicSlug?: string | null
  difficulty?: string | null
  estimatedMinutes?: number | null
  questionText?: string | null
  shortAnswer?: string | null
  detailedAnswer?: string | null
  contentMarkdown?: string | null
  codeLanguage?: string | null
  languageVersion?: string | null
  codeExample?: string | null
  expectedOutput?: string | null
  walkthrough?: string | null
  explanation?: string | null
  commonMistakes?: string | null
  bestPractices?: string | null
  projectExercise?: string | null
  followUpQuestions?: string | null
  interviewerIntent?: string | null
  officialSourceUrl?: string | null
  sourceSection?: string | null
  sourceVersion?: string | null
  relatedContent?: RelatedContent[]
}

const detailPath = (type: RelatedContent['contentType']) => {
  if (type === 'REFERENCE') return 'reference'
  if (type === 'TUTORIAL') return 'tutorials'
  return 'interviews'
}

export default function ContentDetailPage({ kind }: { kind: ContentKind }) {
  const { id = '' } = useParams()
  const [item, setItem] = useState<Detail | null>(null)
  const [error, setError] = useState('')
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    let active = true
    setLoading(true)
    setError('')
    setItem(null)
    get<Detail>(`/learning-content/${kind}/${id}`)
      .then((result) => { if (active) setItem(result) })
      .catch((reason: unknown) => {
        if (active) setError(reason instanceof Error ? reason.message : 'Unable to load this learning resource.')
      })
      .finally(() => { if (active) setLoading(false) })
    return () => { active = false }
  }, [kind, id])

  if (loading) return <LoadingState label="Loading learning resource…" />
  if (!item) {
    return <div className="page-stack">
      {error && <ErrorBanner message={error} />}
      <Link to={`/${kind}`} className="text-link"><ArrowLeft size={15} /> Back to {kind}</Link>
    </div>
  }

  const back = kind === 'reference' ? '/reference' : `/${kind}`
  const typeLabel = kind === 'reference'
    ? 'Programming language reference'
    : kind === 'tutorials' ? 'Practical tutorial' : 'Interview preparation'
  const detailSections: Array<[keyof Detail, string]> = [
    ['walkthrough', 'Step-by-step walkthrough'],
    ['explanation', 'Why this works'],
    ['commonMistakes', 'Common mistakes'],
    ['bestPractices', 'Best practices'],
    ['projectExercise', 'Practice exercise'],
    ['followUpQuestions', 'Follow-up questions'],
    ['interviewerIntent', 'What the interviewer is assessing'],
  ]

  return <div className="page-stack detail-page">
    <Link to={back} className="text-link"><ArrowLeft size={15} /> Back to {kind === 'reference' ? 'reference' : kind}</Link>
    <div className="detail-layout">
      <article className="detail-main">
        <div className="detail-badges">
          <span className="subtle-badge">{item.languageName}</span>
          {item.topicTitle && <span className="subtle-badge">{item.topicTitle}</span>}
          {item.difficulty && <span className={`difficulty ${item.difficulty.toLowerCase()}`}>{item.difficulty}</span>}
          {item.estimatedMinutes && <span className="subtle-badge">{item.estimatedMinutes} min</span>}
        </div>
        <h2 className="detail-title">{item.title}</h2>
        {item.summary && <p className="detail-short-answer">{item.summary}</p>}
        {item.questionText && <section className="answer-section"><h3>Interview question</h3><p>{item.questionText}</p></section>}
        {item.shortAnswer && <section className="answer-section"><h3>Short answer</h3><p>{item.shortAnswer}</p></section>}
        {item.contentMarkdown && <section className="answer-section"><h3>{kind === 'reference' ? 'Technical reference' : 'Tutorial'}</h3><MarkdownView source={item.contentMarkdown} /></section>}
        {item.detailedAnswer && <section className="answer-section"><h3>Detailed explanation</h3><MarkdownView source={item.detailedAnswer} /></section>}
        {item.codeExample && <section className="answer-section"><h3>Code example · {item.codeLanguage || item.languageName} {item.languageVersion || ''}</h3><pre className="code-window content-code"><code>{item.codeExample}</code></pre></section>}
        {item.expectedOutput && <section className="answer-section"><h3>Expected output</h3><pre className="code-window content-code"><code>{item.expectedOutput}</code></pre></section>}
        {detailSections.filter(([key]) => item[key]).map(([key, label]) => (
          <section className="answer-section" key={key}><h3>{label}</h3><MarkdownView source={String(item[key])} /></section>
        ))}
        {item.officialSourceUrl && <section className="answer-section source-attribution">
          <h3><ShieldCheck size={16} /> Research source</h3>
          <a className="text-link" href={item.officialSourceUrl} target="_blank" rel="noopener noreferrer"><ExternalLink size={14} /> Open primary documentation</a>
          {(item.sourceSection || item.sourceVersion) && <p className="source-detail">
            {item.sourceSection && <span>Section checked: {item.sourceSection}</span>}
            {item.sourceVersion && <span>Source version: {item.sourceVersion}</span>}
          </p>}
        </section>}
      </article>
      <aside className="detail-sidebar">
        <div className="panel detail-info-panel">
          <div className="section-eyebrow">CONTENT TYPE</div>
          <h3>{typeLabel}</h3>
          <p>Reference material, tutorials and interview questions are maintained as separate learning resources and connected where useful.</p>
          <Link to={`/languages/${item.languageSlug}`} className="button button-secondary"><BookOpen size={14} /> Language curriculum</Link>
        </div>
        {item.relatedContent && item.relatedContent.length > 0 && <div className="panel detail-info-panel related-learning-panel">
          <div className="section-eyebrow"><Link2 size={13} /> RELATED LEARNING</div>
          <div className="related-learning-list">
            {item.relatedContent.map((related) => {
              const path = detailPath(related.contentType)
              const label = related.contentType === 'REFERENCE' ? 'Language reference' : related.contentType === 'TUTORIAL' ? 'Practical tutorial' : 'Interview question'
              return <Link className="related-learning-item" key={`${related.contentType}-${related.id}`} to={`/${path}/${related.id}`}>
                <span>{label}</span><strong>{related.title}</strong>
              </Link>
            })}
          </div>
        </div>}
      </aside>
    </div>
  </div>
}
