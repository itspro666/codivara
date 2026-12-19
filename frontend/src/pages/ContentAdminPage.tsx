import { useCallback, useEffect, useRef, useState } from 'react'
import type { FormEvent } from 'react'
import { BookOpen, CheckCircle2, ClipboardList, FileText, RefreshCw, Save, ShieldCheck, Upload } from 'lucide-react'
import { get, post } from '../lib/api'
import { ErrorBanner, LoadingState, PageHeading } from '../components/Ui'

type Lang = { id: number; name: string; slug: string }
type Topic = { id: number; title: string; slug: string; learningLevel: string }
type Kind = 'reference' | 'tutorials' | 'interviews'
type ContentType = 'REFERENCE' | 'TUTORIAL' | 'INTERVIEW'
type Draft = {
  id: number; contentType: ContentType; languageName: string; topicTitle?: string
  title: string; slug: string; status: string; reviewStatus: string
  codeVerificationStatus: string; sourceReviewStatus: string; sourceUrl?: string; updatedAt: string
}

export default function ContentAdminPage() {
  const mounted = useRef(false)
  const [kind, setKind] = useState<Kind>('reference')
  const [languages, setLanguages] = useState<Lang[]>([])
  const [topics, setTopics] = useState<Topic[]>([])
  const [drafts, setDrafts] = useState<Draft[]>([])
  const [languageId, setLanguageId] = useState('')
  const [topicId, setTopicId] = useState('')
  const [title, setTitle] = useState('')
  const [slug, setSlug] = useState('')
  const [summary, setSummary] = useState('')
  const [content, setContent] = useState('')
  const [code, setCode] = useState('')
  const [output, setOutput] = useState('')
  const [languageVersion, setLanguageVersion] = useState('')
  const [sourceUrl, setSourceUrl] = useState('')
  const [sourceSectionHint, setSourceSectionHint] = useState('')
  const [sourceVersion, setSourceVersion] = useState('')
  const [licenceNotes, setLicenceNotes] = useState('')
  const [shortAnswer, setShortAnswer] = useState('')
  const [difficulty, setDifficulty] = useState('BEGINNER')
  const [busy, setBusy] = useState(false)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')
  const [success, setSuccess] = useState('')

  const refreshDrafts = useCallback(async () => {
    const records = await get<Draft[]>('/admin/learning-content/drafts?limit=1000')
    if (mounted.current) setDrafts(records)
  }, [])

  useEffect(() => {
    mounted.current = true
    let active = true
    Promise.all([
      get<Lang[]>('/catalog/languages'),
      refreshDrafts(),
    ]).then(([items]) => {
      if (!active) return
      setLanguages(items)
      if (items[0]) setLanguageId(String(items[0].id))
    }).catch(e => { if (active) setError((e as Error).message) }).finally(() => { if (active) setLoading(false) })
    return () => { active = false; mounted.current = false }
  }, [refreshDrafts])

  const selected = languages.find(l => String(l.id) === languageId)
  useEffect(() => {
    let active = true
    if (!selected) { setTopics([]); return }
    get<Topic[]>(`/learning-content/languages/${selected.slug}/topics`)
      .then(items => { if (active) { setTopics(items); setTopicId(items[0] ? String(items[0].id) : '') } })
      .catch(e => { if (active) setError((e as Error).message) })
    return () => { active = false }
  }, [selected?.slug])

  const makeSlug = (value: string) => value.toLowerCase().trim().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '')

  const submit = async (event: FormEvent) => {
    event.preventDefault(); setBusy(true); setError(''); setSuccess('')
    try {
      if (!languageId) throw new Error('Select a language first.')
      const common = {
        languageId: Number(languageId), topicId: topicId ? Number(topicId) : null,
        title, slug: slug || makeSlug(title), status: 'DRAFT', reviewStatus: 'DRAFT',
        codeVerificationStatus: code.trim() ? 'PENDING' : 'NOT_APPLICABLE',
        officialSourceUrl: sourceUrl, sourceKind: 'OFFICIAL_DOCUMENTATION',
        sourceSectionHint, sourceVersion, licenceNotes,
      }
      let payload: Record<string, unknown>
      if (kind === 'reference') payload = {
        ...common, topicId: Number(topicId), summary, contentMarkdown: content,
        codeLanguage: selected?.name, languageVersion, codeExample: code, expectedOutput: output,
      }
      else if (kind === 'tutorials') payload = {
        ...common, summary, difficulty, contentMarkdown: content,
        codeLanguage: selected?.name, languageVersion, codeExample: code,
        expectedOutput: output, estimatedMinutes: 30, walkthrough: content,
      }
      else payload = {
        ...common, difficulty, questionText: summary, shortAnswer,
        detailedAnswer: content, codeLanguage: selected?.name, languageVersion,
        codeExample: code, expectedOutput: output, experienceLevel: 'FRESHER',
      }
      const result = await post<{ id: number; contentType: string; status: string }>(`/admin/learning-content/${kind}`, payload)
      if (!mounted.current) return
      setSuccess(`${result.contentType} saved as ${result.status.toLowerCase()} · ID ${result.id}.`)
      setTitle(''); setSlug(''); setSummary(''); setContent(''); setCode(''); setOutput('')
      setLanguageVersion(''); setShortAnswer(''); setSourceUrl(''); setSourceSectionHint('')
      setSourceVersion(''); setLicenceNotes(''); await refreshDrafts()
    } catch (e) { if (mounted.current) setError((e as Error).message) } finally { if (mounted.current) setBusy(false) }
  }

  const verifySource = async (record: Draft) => {
    const sourceUrl = window.prompt('Paste the exact official documentation page URL you opened and checked:', record.sourceUrl || '')
    if (!sourceUrl) return
    const exactSection = window.prompt('Enter the exact heading, section, specification clause or API entry you checked:')
    if (!exactSection) return
    const sourceVersion = window.prompt('Enter the exact language/runtime/specification/manual version checked:')
    if (!sourceVersion) return
    const reviewNotes = window.prompt('Record a short note explaining which claims this source supports:')
    if (!reviewNotes) return
    setError(''); setSuccess('')
    try {
      await post('/admin/learning-content/source-review', {
        contentType: record.contentType, contentId: record.id, sourceRecordUrl: record.sourceUrl, sourceUrl, exactSection,
        sourceVersion, reviewNotes,
      })
      if (!mounted.current) return
      setSuccess(`Exact source reviewed for ${record.title}.`); await refreshDrafts()
    } catch (e) { if (mounted.current) setError((e as Error).message) }
  }

  const markReviewed = async (record: Draft) => {
    if (!window.confirm(`Confirm that you have checked the ${record.contentType.toLowerCase()} against its cited source and reviewed the explanation?`)) return
    setError(''); setSuccess('')
    try {
      await post('/admin/learning-content/review', {
        contentType: record.contentType, contentId: record.id,
        reviewStatus: 'VERIFIED',
        reviewNotes: 'Editorial review confirmed by an administrator in the Codivara review queue.',
      })
      if (!mounted.current) return
      setSuccess(`Editorial review recorded for ${record.title}.`); await refreshDrafts()
    } catch (e) { if (mounted.current) setError((e as Error).message) }
  }

  const publish = async (record: Draft) => {
    if (!window.confirm(`Publish “${record.title}”? This makes it visible to learners.`)) return
    setError(''); setSuccess('')
    try {
      await post('/admin/learning-content/publish', { contentType: record.contentType, contentId: record.id })
      if (!mounted.current) return
      setSuccess(`Published: ${record.title}`); await refreshDrafts()
    } catch (e) { if (mounted.current) setError((e as Error).message) }
  }

  if (loading) return <LoadingState label="Loading content studio…" />

  return <div className="page-stack">
    <PageHeading eyebrow="EDITORIAL WORKSPACE" title="Learning content studio"
      description="Create independent reference, tutorial and interview records, then review and publish them through the source and verification workflow."
      actions={<span className="library-count"><ShieldCheck size={15} /> ADMIN ONLY</span>} />
    {error && <ErrorBanner message={error} />}
    {success && <div className="success-banner">{success}</div>}

    <section className="panel content-draft-queue">
      <div className="content-queue-heading">
        <div><span className="section-kicker">EDITORIAL QUEUE</span><h2><ClipboardList size={18} /> Content drafts</h2>
          <p>{drafts.length} records loaded · content remains private until approved and published.</p></div>
        <button type="button" className="button button-secondary" onClick={() => refreshDrafts().catch(e => setError(e.message))}><RefreshCw size={15} /> Refresh</button>
      </div>
      <div className="content-draft-list">
        {drafts.length === 0 && <p className="empty-state">No learning content records have been created yet.</p>}
        {drafts.map(record => <article className="content-draft-row" key={`${record.contentType}-${record.id}`}>
          <div className="content-draft-main">
            <div className="content-draft-meta"><span>{record.contentType.replace('_', ' ')}</span><span>{record.languageName}</span>{record.topicTitle && <span>{record.topicTitle}</span>}</div>
            <strong>{record.title}</strong><small>{record.status} · Source: {record.sourceReviewStatus || 'PENDING'} · Review: {record.reviewStatus} · Code: {record.codeVerificationStatus}</small>
          </div>
          <div className="content-draft-actions">
            {record.sourceReviewStatus !== 'VERIFIED' && <button type="button" className="button button-secondary" onClick={() => verifySource(record)}><ShieldCheck size={14} /> Verify exact source</button>}
            {record.sourceReviewStatus === 'VERIFIED' && record.reviewStatus !== 'VERIFIED' && <button type="button" className="button button-secondary" onClick={() => markReviewed(record)}><CheckCircle2 size={14} /> Mark reviewed</button>}
            {record.status !== 'PUBLISHED' && record.reviewStatus === 'VERIFIED' && <button type="button" className="button button-primary" onClick={() => publish(record)}><Upload size={14} /> Publish</button>}
          </div>
        </article>)}
      </div>
    </section>

    <div className="admin-tabs content-type-tabs">{([
      { id: 'reference', label: 'Language reference', icon: BookOpen },
      { id: 'tutorials', label: 'Practical tutorial', icon: FileText },
      { id: 'interviews', label: 'Interview question', icon: ClipboardList },
    ] as const).map(item => <button type="button" key={item.id} className={kind === item.id ? 'active' : ''} onClick={() => setKind(item.id)}><item.icon size={15} />{item.label}</button>)}</div>

    <form className="panel content-editor-form" onSubmit={submit}>
      <div className="form-two">
        <label className="field"><span>Language *</span><select value={languageId} onChange={e => setLanguageId(e.target.value)}>{languages.map(l => <option key={l.id} value={l.id}>{l.name}</option>)}</select></label>
        <label className="field"><span>Topic</span><select value={topicId} onChange={e => setTopicId(e.target.value)} required={kind === 'reference'}><option value="">General / no topic</option>{topics.map(t => <option key={t.id} value={t.id}>{t.title} · {t.learningLevel}</option>)}</select></label>
      </div>
      <div className="form-two">
        <label className="field"><span>Title *</span><input value={title} onChange={e => setTitle(e.target.value)} required /></label>
        <label className="field"><span>Slug</span><input value={slug} onChange={e => setSlug(e.target.value)} placeholder={makeSlug(title)} /></label>
      </div>
      <label className="field"><span>{kind === 'interviews' ? 'Interview question statement *' : 'Summary'}</span><textarea value={summary} onChange={e => setSummary(e.target.value)} rows={3} required={kind === 'interviews'} /></label>
      {kind === 'interviews' && <label className="field"><span>Short answer *</span><textarea value={shortAnswer} onChange={e => setShortAnswer(e.target.value)} rows={3} required /></label>}
      <label className="field"><span>{kind === 'interviews' ? 'Detailed answer / question context' : 'Detailed Markdown content'} *</span><textarea value={content} onChange={e => setContent(e.target.value)} rows={12} required /></label>
      <div className="form-two">
        <label className="field"><span>Code language</span><input value={selected?.name || ''} readOnly /></label>
        <label className="field"><span>Compiler / runtime / SQL dialect version</span><input value={languageVersion} onChange={e => setLanguageVersion(e.target.value)} placeholder="Pin the exact version used for verification" /></label>
      </div>
      <label className="field"><span>Code example</span><textarea className="code-input" value={code} onChange={e => setCode(e.target.value)} rows={9} /></label>
      <label className="field"><span>Expected output (enter only after execution and review)</span><textarea className="code-input" value={output} onChange={e => setOutput(e.target.value)} rows={4} /></label>
      <div className="form-two">
        <label className="field"><span>Primary source URL *</span><input type="url" value={sourceUrl} onChange={e => setSourceUrl(e.target.value)} placeholder="https://docs.example.org/..." required /></label>
        <label className="field"><span>Topic section / clause to verify</span><input value={sourceSectionHint} onChange={e => setSourceSectionHint(e.target.value)} placeholder="Exact chapter, section or clause" /></label>
      </div>
      <div className="form-two">
        <label className="field"><span>Source version / edition</span><input value={sourceVersion} onChange={e => setSourceVersion(e.target.value)} placeholder="Document edition or standard version" /></label>
        <label className="field"><span>Source licence / attribution notes</span><input value={licenceNotes} onChange={e => setLicenceNotes(e.target.value)} placeholder="Attribution or reuse constraints" /></label>
      </div>
      <div className="form-two">
        <label className="field"><span>Difficulty</span><select value={difficulty} onChange={e => setDifficulty(e.target.value)}><option>BEGINNER</option><option>INTERMEDIATE</option><option>ADVANCED</option><option>EXPERT</option></select></label>
        <label className="field"><span>Initial status</span><input value="DRAFT — required for all new content" readOnly /></label>
      </div>
      <div className="admin-form-actions"><span>All new records are saved as drafts. Source review and code execution evidence are separate gates before publication.</span><button className="button button-primary" disabled={busy}><Save size={15} />{busy ? 'Saving…' : 'Save content'}</button></div>
    </form>
  </div>
}
