import { useEffect, useMemo, useRef, useState } from 'react'
import { ArrowLeft, BookOpen, CheckCircle2, ChevronDown, Clock3, Code2, ExternalLink, FileQuestion, Flag, LockKeyhole, PlayCircle, ShieldCheck, Target } from 'lucide-react'
import { Link, useParams } from 'react-router-dom'
import { useAuth } from '../context/AuthContext'
import { get, post, put } from '../lib/api'
import { ErrorBanner, LoadingState } from '../components/Ui'
import DsaVisualizer from '../components/DsaVisualizer'
import DsaJudgePanel from '../components/DsaJudgePanel'
import DsaJudgeAdminPanel from '../components/DsaJudgeAdminPanel'
import MarkdownView from './MarkdownView'

type Lesson = {
  id: number; title: string; summary: string; contentMarkdown: string
  bestCaseComplexity?: string; averageCaseComplexity?: string; worstCaseComplexity?: string
  auxiliarySpaceComplexity?: string; complexityNotes?: string; visualizationKind?: string
  visualizationData?: unknown; editorialStatus?: string; sourceReviewStatus?: string
  editorialReviewNotes?: string; status?: string
}
type Exercise = {
  id: number; slug: string; title: string; difficulty: string; problemStatement: string
  constraintsText?: string; sampleOutputDescription?: string; hints: string[] | string
  solutionMarkdown?: string; editorialStatus?: string; editorialReviewNotes?: string; status?: string
}
type Interview = {
  id: number; questionText: string; shortAnswer: string; detailedAnswer: string
  followUpQuestions?: string; difficulty: string; editorialStatus?: string
  editorialReviewNotes?: string; status?: string
}
type Source = { id: number; sourceTitle: string; sourceUrl: string; sourceSection: string; sourceReviewStatus: string; reviewedOn?: string; reviewedBy?: number; notes?: string }
type Implementation = { id: number; languageSlug: string; languageName: string; languageVersion: string; filename: string; code: string; codeSha256?: string; verificationStatus?: string; verificationMethod?: string; verificationCommand?: string; verifiedOutput?: string; status?: string }
type Topic = { id: number; slug: string; title: string; level: string; estimatedMinutes: number; prerequisites?: string; summary: string; categorySlug: string; categoryTitle: string; lesson: Lesson | null; implementations: Implementation[]; exercises: Exercise[]; interviewQuestions: Interview[]; sources: Source[] }
type AdminReview = { topic: { id: number; slug: string; title: string }; lesson: Lesson | null; exercises: Exercise[]; interviewQuestions: Interview[]; sources: Source[]; implementations: Implementation[] }
type Progress = { topicSlug: string; status: 'IN_PROGRESS' | 'COMPLETED' }
type Attempt = { exerciseId: number; attemptCount: number; attemptStatus: string; lastAttemptAt?: string; judgeSubmissionCount?: number; acceptedSubmissionCount?: number; latestJudgeVerdict?: string; latestJudgeAt?: string }
type Solution = { id: number; title: string; solutionMarkdown: string }
type ReviewForm = { exactSection: string; reviewNotes: string }

function parseHints(value: Exercise['hints']): string[] {
  if (Array.isArray(value)) return value.map(String)
  if (typeof value === 'string') { try { const parsed: unknown = JSON.parse(value); return Array.isArray(parsed) ? parsed.map(String) : [] } catch { return [] } }
  return []
}

export default function DsaTopicPage() {
  const requestVersion = useRef(0)
  const { slug = '' } = useParams()
  const { user } = useAuth()
  const isAdmin = user?.role === 'ADMIN'
  const [topic, setTopic] = useState<Topic | null>(null)
  const [progress, setProgress] = useState<Progress | null>(null)
  const [attempts, setAttempts] = useState<Attempt[]>([])
  const [adminReview, setAdminReview] = useState<AdminReview | null>(null)
  const [solutions, setSolutions] = useState<Record<number, Solution>>({})
  const [notes, setNotes] = useState<Record<number, string>>({})
  const [sourceForms, setSourceForms] = useState<Record<number, ReviewForm>>({})
  const [editorialNotes, setEditorialNotes] = useState<Record<string, string>>({})
  const [revealedHints, setRevealedHints] = useState<Record<number, number>>({})
  const [refreshKey, setRefreshKey] = useState(0)
  const [loading, setLoading] = useState(true)
  const [savingProgress, setSavingProgress] = useState(false)
  const [busyExercise, setBusyExercise] = useState<number | null>(null)
  const [busyReview, setBusyReview] = useState(false)
  const [error, setError] = useState('')
  const [notice, setNotice] = useState('')

  useEffect(() => {
    let active = true
    const version = ++requestVersion.current
    setLoading(true); setError(''); setTopic(null); setAdminReview(null); setSolutions({})
    const coreRequests = Promise.all([
      get<Topic>(`/dsa/topics/${encodeURIComponent(slug)}`),
      get<Progress[]>('/dsa/progress'),
      get<Attempt[]>(`/dsa/topics/${encodeURIComponent(slug)}/exercise-attempts`),
    ])
    coreRequests.then(([loadedTopic, learnerProgress, learnerAttempts]) => {
      if (!active) return
      setTopic(loadedTopic)
      setProgress(learnerProgress.find(item => item.topicSlug === slug) || null)
      setAttempts(learnerAttempts)
      setLoading(false)
      // A client-side ADMIN label may be stale after a database role downgrade.
      // Failure of the admin-only review request must never hide the public topic.
      if (isAdmin) {
        get<AdminReview>(`/admin/dsa/topics/${encodeURIComponent(slug)}/review`).then(review => {
          if (!active) return
          setAdminReview(review)
          setSourceForms(Object.fromEntries((review.sources || []).map(source => [source.id, { exactSection: source.sourceSection || '', reviewNotes: '' }])))
        }).catch(() => { if (active) setAdminReview(null) })
      }
    }).catch(reason => { if (active) setError(reason instanceof Error ? reason.message : 'Unable to load this DSA topic.') })
      .finally(() => { if (active) setLoading(false) })
    return () => { active = false; requestVersion.current++ }
  }, [slug, isAdmin, refreshKey])

  const attemptedIds = useMemo(() => new Set(attempts.filter(item => item.attemptCount > 0 || item.attemptStatus).map(item => item.exerciseId)), [attempts])
  const judgeSummary = useMemo(() => ({ submitted: attempts.filter(item => (item.judgeSubmissionCount || 0) > 0).length, accepted: attempts.filter(item => (item.acceptedSubmissionCount || 0) > 0).length }), [attempts])

  const updateProgress = async (status: 'IN_PROGRESS' | 'COMPLETED') => {
    const version = requestVersion.current
    setSavingProgress(true); setError(''); setNotice('')
    try {
      await put<void>(`/dsa/topics/${encodeURIComponent(slug)}/progress`, { status })
      if (requestVersion.current !== version) return
      setProgress({ topicSlug: slug, status }); setNotice(status === 'COMPLETED' ? 'Topic marked as completed.' : 'Progress saved as in progress.')
    } catch (reason) { if (requestVersion.current === version) setError(reason instanceof Error ? reason.message : 'Could not save progress.') }
    finally { if (requestVersion.current === version) setSavingProgress(false) }
  }

  const recordAttempt = async (exerciseId: number) => {
    const version = requestVersion.current
    setBusyExercise(exerciseId); setError(''); setNotice('')
    try {
      await post<void>(`/dsa/exercises/${exerciseId}/attempt`, { notes: notes[exerciseId] || '' })
      if (requestVersion.current !== version) return
      setAttempts(current => {
        const existing = current.find(item => item.exerciseId === exerciseId)
        const now = new Date().toISOString()
        return existing ? current.map(item => item.exerciseId === exerciseId ? { ...item, attemptCount: item.attemptCount + 1, attemptStatus: 'SELF_REPORTED_ATTEMPTED', lastAttemptAt: now } : item) : [...current, { exerciseId, attemptCount: 1, attemptStatus: 'SELF_REPORTED_ATTEMPTED', lastAttemptAt: now }]
      })
      setNotice('Your attempt was recorded. This is a self-reported practice record, not an online-judge result.')
    } catch (reason) { if (requestVersion.current === version) setError(reason instanceof Error ? reason.message : 'Could not record the attempt.') }
    finally { if (requestVersion.current === version) setBusyExercise(null) }
  }

  const revealSolution = async (exerciseId: number) => {
    const version = requestVersion.current
    setBusyExercise(exerciseId); setError('')
    try {
      const solution = await get<Solution>(`/dsa/exercises/${exerciseId}/solution`)
      if (requestVersion.current !== version) return
      setSolutions(current => ({ ...current, [exerciseId]: solution }))
    } catch (reason) { if (requestVersion.current === version) setError(reason instanceof Error ? reason.message : 'Could not load the solution.') }
    finally { if (requestVersion.current === version) setBusyExercise(null) }
  }

  const reviewSource = async (source: Source) => {
    const form = sourceForms[source.id] || { exactSection: source.sourceSection, reviewNotes: '' }
    setBusyReview(true); setError(''); setNotice('')
    try {
      await post<void>(`/admin/dsa/topics/${encodeURIComponent(slug)}/sources/${source.id}/review`, form)
      setNotice(`Source review recorded for ${source.sourceTitle}.`); setRefreshKey(value => value + 1)
    } catch (reason) { setError(reason instanceof Error ? reason.message : 'Could not record the source review.') }
    finally { setBusyReview(false) }
  }

  const reviewResource = async (type: 'LESSON' | 'EXERCISE' | 'INTERVIEW', id: number, decision: 'APPROVE' | 'REJECT') => {
    const key = `${type}:${id}`
    setBusyReview(true); setError(''); setNotice('')
    try {
      await post<void>(`/admin/dsa/topics/${encodeURIComponent(slug)}/resources/${type}/${id}/editorial-review`, {
        decision, reviewNotes: editorialNotes[key] || '',
      })
      setNotice(`${type.toLowerCase()} ${decision === 'APPROVE' ? 'approved' : 'rejected'}. Review history was recorded.`); setRefreshKey(value => value + 1)
    } catch (reason) { setError(reason instanceof Error ? reason.message : 'Could not record the editorial review.') }
    finally { setBusyReview(false) }
  }

  const publishTopic = async () => {
    setBusyReview(true); setError(''); setNotice('')
    try {
      const result = await post<{ status: string; lessonsPublished: number; exercisesPublished: number; interviewQuestionsPublished: number }>(`/admin/dsa/topics/${encodeURIComponent(slug)}/publish`)
      setNotice(`Topic published: ${result.lessonsPublished} lesson, ${result.exercisesPublished} exercises and ${result.interviewQuestionsPublished} interview questions.`)
      setRefreshKey(value => value + 1)
    } catch (reason) { setError(reason instanceof Error ? reason.message : 'Topic publication checks did not pass.') }
    finally { setBusyReview(false) }
  }

  if (loading) return <LoadingState label="Loading DSA topic and learning resources…" />
  if (!topic) return <div className="page-stack"><Link to="/dsa" className="text-link"><ArrowLeft size={15}/> Back to DSA roadmap</Link>{error && <ErrorBanner message={error}/>}</div>

  return <div className="page-stack dsa-topic-page">
    <Link to="/dsa" className="text-link"><ArrowLeft size={15}/> Back to DSA roadmap</Link>
    <header className="dsa-topic-hero panel-card">
      <div><div className="dsa-topic-breadcrumb">{topic.categoryTitle} <span>/</span> {topic.level.toLowerCase()}</div><h2>{topic.title}</h2><p>{topic.summary}</p><div className="dsa-topic-meta-large"><span><Clock3 size={14}/>{topic.estimatedMinutes} min</span><span><BookOpen size={14}/>{topic.lesson ? 'Lesson available' : 'Curriculum outline'}</span><span><Target size={14}/>{topic.exercises.length} published exercises</span><span><FileQuestion size={14}/>{topic.interviewQuestions.length} published interview prompts</span></div></div>
      <div className="dsa-progress-actions"><span className={`dsa-progress-pill ${progress?.status === 'COMPLETED' ? 'complete' : ''}`}>{progress?.status === 'COMPLETED' ? <CheckCircle2 size={14}/> : <PlayCircle size={14}/>} {progress?.status?.replace('_', ' ') || 'Not started'}</span><button type="button" className="button button-secondary" disabled={savingProgress} onClick={() => updateProgress('IN_PROGRESS')}>Mark in progress</button><button type="button" className="button button-primary" disabled={savingProgress} onClick={() => updateProgress('COMPLETED')}><CheckCircle2 size={14}/> Complete topic</button></div>
    </header>
    {error && <ErrorBanner message={error}/>} {notice && <div className="dsa-notice" role="status">{notice}</div>}

    {isAdmin && adminReview && <AdminDsaReview
      review={adminReview} busy={busyReview} sourceForms={sourceForms} editorialNotes={editorialNotes}
      setSourceForms={setSourceForms} setEditorialNotes={setEditorialNotes}
      onReviewSource={reviewSource} onReviewResource={reviewResource} onPublish={publishTopic}
    />}

    {topic.lesson ? <>
      <section className="dsa-content-section panel-card"><div className="dsa-section-heading"><span className="section-eyebrow">CONCEPT LESSON</span><h3>{topic.lesson.title}</h3><p>{topic.lesson.summary}</p></div><div className="dsa-complexity-grid">
        <Complexity label="Best case" value={topic.lesson.bestCaseComplexity}/><Complexity label="Average case" value={topic.lesson.averageCaseComplexity}/><Complexity label="Worst case" value={topic.lesson.worstCaseComplexity}/><Complexity label="Auxiliary space" value={topic.lesson.auxiliarySpaceComplexity}/>
      </div>{topic.lesson.complexityNotes && <div className="dsa-complexity-note">{topic.lesson.complexityNotes}</div>}<MarkdownView source={topic.lesson.contentMarkdown}/></section>
      {topic.lesson.visualizationKind && <DsaVisualizer kind={topic.lesson.visualizationKind} data={topic.lesson.visualizationData}/>}
    </> : <section className="dsa-outline-notice panel-card"><BookOpen size={23}/><div><h3>This topic is in the curriculum</h3><p>{isAdmin ? 'The administrator review workspace above contains the unpublished teaching content. Learners will see it after source review, editorial approval and publication.' : 'The detailed lesson and exercises are being prepared and reviewed. The topic outline remains visible while unpublished content stays private.'}</p></div></section>}

    <section className="dsa-content-section panel-card"><div className="dsa-section-heading"><span className="section-eyebrow">LANGUAGE IMPLEMENTATIONS</span><h3>Compare the same idea across languages</h3><p>Examples are shown to learners only after trusted-runner verification and publication.</p></div>
      {topic.implementations.length > 0 ? <div className="dsa-code-grid">{topic.implementations.map(item => <div className="dsa-code-card" key={item.id}><div className="dsa-code-card-head"><b>{item.languageName}</b><span>{item.languageVersion}</span></div><pre><code>{item.code}</code></pre></div>)}</div> : <div className="dsa-gated-note"><LockKeyhole size={19}/><div><b>Code examples are not published yet</b><p>Candidate snippets are locally compiled and executed in the build environment, but that evidence is not the Codivara trusted-runner result. They remain hidden from learner APIs until runner integration and publication review are complete.</p></div></div>}
    </section>

    <section className="dsa-content-section panel-card"><div className="dsa-section-heading"><span className="section-eyebrow">PRACTICAL EXERCISES</span><h3>Apply what you learned</h3><p>Try each problem in your own editor. Mark your attempt to keep a personal practice record; solutions unlock after that step.</p></div>
      {topic.exercises.length === 0 ? <p className="dsa-empty-copy">Exercises are not published for this topic yet.</p> : <><div className="dsa-judge-topic-summary" role="status"><div><b>{judgeSummary.accepted} of {topic.exercises.length}</b><span>exercises with an accepted judge result</span></div><div><b>{judgeSummary.submitted} of {topic.exercises.length}</b><span>exercises with judge submissions</span></div><small>Only completed automated judge results count here. IDE practice logs and topic completion are tracked separately.</small></div><div className="dsa-exercise-list">{topic.exercises.map((exercise, index) => {
        const attempt = attempts.find(item => item.exerciseId === exercise.id); const attempted = attemptedIds.has(exercise.id); const solution = solutions[exercise.id]; const hints = parseHints(exercise.hints); const latestVerdict = attempt?.latestJudgeVerdict
        return <article className="dsa-exercise-card" key={exercise.id}><div className="dsa-exercise-title"><span className="dsa-exercise-number">{String(index + 1).padStart(2, '0')}</span><div><span className={`dsa-level ${exercise.difficulty.toLowerCase()}`}>{exercise.difficulty.toLowerCase()}</span><h4>{exercise.title}</h4></div>{attempted && <span className="dsa-completed"><CheckCircle2 size={13}/> {attempt?.attemptCount || 1} IDE attempt{(attempt?.attemptCount || 1) === 1 ? '' : 's'}</span>}</div><p>{exercise.problemStatement}</p>{exercise.constraintsText && <div className="dsa-exercise-meta"><b>Constraints</b><span>{exercise.constraintsText}</span></div>}{exercise.sampleOutputDescription && <div className="dsa-exercise-meta"><b>Example</b><span>{exercise.sampleOutputDescription}</span></div>}
          {hints.length > 0 && <div className="dsa-progressive-hints"><div className="dsa-hint-progress"><Flag size={13}/><span>{revealedHints[exercise.id] || 0} of {hints.length} hints revealed</span></div>{(revealedHints[exercise.id] || 0) > 0 && <ol className="dsa-hints">{hints.slice(0, revealedHints[exercise.id] || 0).map((hint, hintIndex) => <li key={hintIndex}>{hint}</li>)}</ol>}<button type="button" className="dsa-hint-toggle" disabled={(revealedHints[exercise.id] || 0) >= hints.length} onClick={() => setRevealedHints(current => ({ ...current, [exercise.id]: Math.min(hints.length, (current[exercise.id] || 0) + 1) }))}><Flag size={13}/>{(revealedHints[exercise.id] || 0) >= hints.length ? 'All hints revealed' : `Reveal hint ${(revealedHints[exercise.id] || 0) + 1}`} <ChevronDown size={13}/></button></div>}
          {latestVerdict && <div className={`dsa-judge-learning-feedback ${latestVerdict === 'ACCEPTED' ? 'accepted' : 'needs-review'}`} role="status"><b>{latestVerdict === 'ACCEPTED' ? 'Latest judge result: Accepted' : `Latest judge result: ${latestVerdict.replaceAll('_', ' ').toLowerCase()}`}</b><span>{attempt?.judgeSubmissionCount || 0} completed judge submission{attempt?.judgeSubmissionCount === 1 ? '' : 's'} · {attempt?.acceptedSubmissionCount || 0} accepted submissions</span>{latestVerdict !== 'ACCEPTED' && <small>Revision focus: revisit the input constraints, boundary cases and the failing approach, then submit again. A failed submission is feedback, not a mastery mark.</small>}{latestVerdict === 'ACCEPTED' && <small>Good progress. Review the time and space complexity and try explaining why the solution handles edge cases.</small>}</div>}
          <DsaJudgePanel exerciseId={exercise.id}/>
          <label className="dsa-attempt-notes">Attempt notes (optional)<textarea rows={2} maxLength={1500} value={notes[exercise.id] || ''} onChange={event => setNotes(current => ({ ...current, [exercise.id]: event.target.value }))} placeholder="What approach did you try? Where did you get stuck?"/></label>
          <div className="dsa-exercise-actions"><button className="button button-secondary" type="button" disabled={busyExercise === exercise.id} onClick={() => recordAttempt(exercise.id)}>I attempted this in my IDE</button><button className="button button-primary" type="button" disabled={!attempted || busyExercise === exercise.id} onClick={() => revealSolution(exercise.id)}><BookOpen size={14}/> Reveal guided solution</button></div>{attempted && <div className="dsa-attempt-feedback" role="status"><CheckCircle2 size={15}/><span><b>Practice logged</b><small>{attempts.find(item => item.exerciseId === exercise.id)?.attemptStatus === 'CODE_SUBMITTED' ? 'A code submission is recorded for this exercise.' : 'This is your self-reported IDE practice record; it is not an automated judge verdict.'}</small></span></div>}
          {solution && <div className="dsa-solution-panel"><h5>{solution.title}</h5><MarkdownView source={solution.solutionMarkdown}/></div>}
        </article>
      })}</div></>}
      <div className="dsa-gated-note compact"><Target size={17}/><p>IDE attempt notes remain self-reported. Exercises with an approved judge configuration can also receive a separate, account-scoped automated verdict.</p></div>
    </section>

    <section className="dsa-content-section panel-card"><div className="dsa-section-heading"><span className="section-eyebrow">INTERVIEW PREPARATION</span><h3>Explain the trade-offs</h3><p>Practice giving concise definitions, then justify complexity and constraints.</p></div>{topic.interviewQuestions.length === 0 ? <p className="dsa-empty-copy">Interview questions are not published for this topic yet.</p> : <div className="dsa-interview-list">{topic.interviewQuestions.map((item, index) => <details key={item.id} className="dsa-interview-item"><summary><span>{String(index + 1).padStart(2, '0')}</span><b>{item.questionText}</b><span className="dsa-level intermediate">{item.difficulty.toLowerCase()}</span></summary><div className="dsa-interview-answer"><h5>Short answer</h5><p>{item.shortAnswer}</p><h5>Detailed explanation</h5><MarkdownView source={item.detailedAnswer}/>{item.followUpQuestions && <><h5>Follow-up prompts</h5><p>{item.followUpQuestions}</p></>}</div></details>)}</div>}</section>

    <section className="dsa-content-section panel-card"><div className="dsa-section-heading"><span className="section-eyebrow">SOURCE ATTRIBUTION</span><h3>Further reading</h3><p>Sources appear in learner view only after the exact section and its supporting content have been reviewed.</p></div>{topic.sources.length === 0 ? <p className="dsa-empty-copy">No approved source references have been published with this topic yet.</p> : <div className="dsa-source-list">{topic.sources.map((source, index) => <a href={source.sourceUrl} key={`${source.sourceUrl}-${index}`} target="_blank" rel="noopener noreferrer" className="dsa-source-item"><span><BookOpen size={16}/></span><div><b>{source.sourceTitle}</b><small>{source.sourceSection} · verified on {source.reviewedOn || 'recorded review'}</small></div><ExternalLink size={14}/></a>)}</div>}</section>
  </div>
}

function AdminDsaReview({ review, busy, sourceForms, editorialNotes, setSourceForms, setEditorialNotes, onReviewSource, onReviewResource, onPublish }: {
  review: AdminReview; busy: boolean; sourceForms: Record<number, ReviewForm>; editorialNotes: Record<string, string>
  setSourceForms: (value: (current: Record<number, ReviewForm>) => Record<number, ReviewForm>) => void
  setEditorialNotes: (value: (current: Record<string, string>) => Record<string, string>) => void
  onReviewSource: (source: Source) => void
  onReviewResource: (type: 'LESSON' | 'EXERCISE' | 'INTERVIEW', id: number, decision: 'APPROVE' | 'REJECT') => void
  onPublish: () => void
}) {
  const reviewedSources = review.sources.filter(source => source.sourceReviewStatus === 'VERIFIED' && source.reviewedBy)
  const editorialItems = [
    ...(review.lesson ? [{ type: 'LESSON' as const, id: review.lesson.id, title: review.lesson.title, status: review.lesson.editorialStatus || 'DRAFT', notes: review.lesson.editorialReviewNotes, body: review.lesson.contentMarkdown }] : []),
    ...review.exercises.map(item => ({ type: 'EXERCISE' as const, id: item.id, title: item.title, status: item.editorialStatus || 'DRAFT', notes: item.editorialReviewNotes, body: `${item.problemStatement}\n\nConstraints: ${item.constraintsText || 'Not specified'}\n\nGuided solution:\n${item.solutionMarkdown || ''}` })),
    ...review.interviewQuestions.map(item => ({ type: 'INTERVIEW' as const, id: item.id, title: item.questionText, status: item.editorialStatus || 'DRAFT', notes: item.editorialReviewNotes, body: `${item.shortAnswer}\n\n${item.detailedAnswer}\n\nFollow-up: ${item.followUpQuestions || 'None'}` })),
  ]
  const allReviewed = editorialItems.length > 0 && editorialItems.every(item => item.status === 'EDITORIALLY_REVIEWED')
  const allSourcesVerified = review.sources.length > 0 && reviewedSources.length === review.sources.length
  return <section className="dsa-admin-review panel-card">
    <div className="dsa-admin-review-head"><div><span className="section-eyebrow">ADMINISTRATOR WORKSPACE</span><h3><ShieldCheck size={17}/> DSA content review & publication</h3><p>Draft teaching content is private to administrators. Complete source checks and independent editorial review before publishing.</p></div><span className="dsa-admin-review-count">{reviewedSources.length}/{review.sources.length} sources · {editorialItems.filter(item => item.status === 'EDITORIALLY_REVIEWED').length}/{editorialItems.length} editorial approvals</span></div>

    {review.lesson?.visualizationKind && <div className="dsa-admin-review-block"><h4>Visual trace preview</h4><p>Preview the learner-facing visualization attached to this draft lesson before completing editorial review.</p><DsaVisualizer kind={review.lesson.visualizationKind} data={review.lesson.visualizationData}/></div>}

    <div className="dsa-admin-review-block"><h4>1. Exact source review</h4><p>Open each authoritative source, locate the exact supporting section and record the location you checked. A link check alone does not pass this gate.</p>{review.sources.map(source => <article className="dsa-review-source-card" key={source.id}><div className="dsa-review-source-head"><div><b>{source.sourceTitle}</b><small>{source.sourceUrl}</small></div><span className={`dsa-review-state ${source.sourceReviewStatus === 'VERIFIED' ? 'approved' : ''}`}>{source.sourceReviewStatus}</span></div><a className="text-link" href={source.sourceUrl} target="_blank" rel="noopener noreferrer"><ExternalLink size={13}/> Open primary source</a><label>Exact section reviewed<input value={sourceForms[source.id]?.exactSection ?? source.sourceSection} onChange={event => setSourceForms(current => ({ ...current, [source.id]: { ...(current[source.id] || { reviewNotes: '' }), exactSection: event.target.value } }))}/></label><label>Review note<textarea rows={2} value={sourceForms[source.id]?.reviewNotes || ''} onChange={event => setSourceForms(current => ({ ...current, [source.id]: { ...(current[source.id] || { exactSection: source.sourceSection }), reviewNotes: event.target.value } }))} placeholder="Describe what was checked and how the source supports this lesson."/></label><button className="button button-secondary" type="button" disabled={busy} onClick={() => onReviewSource(source)}>Record manual source review</button>{source.reviewedBy && <small className="dsa-review-audit">Reviewer account #{source.reviewedBy} · {source.reviewedOn || 'date recorded'}</small>}</article>)}</div>

    <div className="dsa-admin-review-block"><h4>2. Editorial review</h4><p>Review the draft for correctness, clarity, examples, constraints, complexity assumptions and learner usefulness. Approval is an explicit administrator attestation.</p>{editorialItems.map(item => { const key = `${item.type}:${item.id}`; return <article className="dsa-review-resource-card" key={key}><div className="dsa-review-resource-head"><span className="dsa-review-resource-type">{item.type}</span><b>{item.title}</b><span className={`dsa-review-state ${item.status === 'EDITORIALLY_REVIEWED' ? 'approved' : ''}`}>{item.status}</span></div><details><summary>Read full draft content</summary><div className="dsa-review-draft-body"><MarkdownView source={item.body}/></div></details><label>Editorial review notes<textarea rows={2} value={editorialNotes[key] ?? item.notes ?? ''} onChange={event => setEditorialNotes(current => ({ ...current, [key]: event.target.value }))} placeholder="Record the review result, corrections or reason for approval/rejection."/></label><div className="dsa-review-actions"><button className="button button-secondary" type="button" disabled={busy || !allSourcesVerified} onClick={() => onReviewResource(item.type, item.id, 'REJECT')}>Reject / request changes</button><button className="button button-primary" type="button" disabled={busy || !allSourcesVerified} onClick={() => onReviewResource(item.type, item.id, 'APPROVE')}><CheckCircle2 size={13}/> Approve editorial review</button></div>{item.type === 'EXERCISE' && <DsaJudgeAdminPanel exerciseId={item.id}/>}</article>})}</div>

    <div className="dsa-admin-publish-row"><div><b>{allSourcesVerified && allReviewed ? 'Review gates appear complete' : 'Publication remains locked'}</b><small>{!allSourcesVerified ? 'Verify every source first. ' : ''}{!allReviewed ? 'Approve every lesson, exercise and interview resource. ' : ''}Language code samples remain DRAFT until the trusted execution service is integrated.</small></div><button className="button button-primary" type="button" disabled={busy || !allSourcesVerified || !allReviewed} onClick={onPublish}>Publish reviewed topic</button></div>

    {review.implementations.length > 0 && <div className="dsa-admin-review-block"><h4>3. Code examples · separate trusted-runner gate</h4><p>These locally tested snippets remain DRAFT. This workflow intentionally offers no manual bypass to publish code.</p>{review.implementations.map(item => <details className="dsa-admin-implementation" key={item.id}><summary>{item.languageName} {item.languageVersion} · {item.status} · {item.verificationStatus}</summary><pre><code>{item.code}</code></pre><small>{item.verificationMethod} · {item.verificationCommand}</small></details>)}</div>}
  </section>
}

function Complexity({ label, value }: { label: string; value?: string }) { return <div className="dsa-complexity-card"><small>{label}</small><b>{value || 'Algorithm dependent'}</b></div> }
