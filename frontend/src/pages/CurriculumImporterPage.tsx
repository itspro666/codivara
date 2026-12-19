import { useEffect, useMemo, useRef, useState } from 'react'
import { CheckCircle2, FileUp, History, RefreshCw, ShieldCheck, Upload, XCircle } from 'lucide-react'
import { api, get, post } from '../lib/api'
import type { Language, Technology } from '../lib/api'
import { ErrorBanner, LoadingState, PageHeading } from '../components/Ui'

type ImportItem = {
  id: number
  parentItemId?: number | null
  itemType: 'CHAPTER' | 'SUBTOPIC'
  title: string
  slug: string
  summary?: string
  contentMarkdown?: string
  codeExamples?: string
  expectedOutput?: string
  sourcePageStart: number
  sourcePageEnd: number
  duplicateStatus: 'NEW' | 'EXISTING' | 'CONFLICT' | 'IMPORTED'
  targetTopicId?: number | null
  targetContentId?: number | null
}

type ImportJob = {
  id: number
  languageId: number
  languageName: string
  languageSlug: string
  technologyId?: number | null
  technologyName?: string | null
  sourceTitle: string
  sourceEdition?: string | null
  contentCategory: string
  languageVersion?: string | null
  originalFilename: string
  documentSha256: string
  fileSizeBytes: number
  pageCount: number
  extractedCharacters: number
  status: string
  errorCode?: string | null
  errorMessage?: string | null
  itemCount?: number
  chapterCount?: number
  subtopicCount?: number
  duplicate?: boolean
  items?: ImportItem[]
}

const categoryLabels: Record<string, string> = {
  LANGUAGE_REFERENCE: 'Language reference',
  TUTORIAL: 'Tutorials',
  INTERVIEW: 'Interview preparation',
}

export default function CurriculumImporterPage() {
  const mounted = useRef(false)
  const [languages, setLanguages] = useState<Language[]>([])
  const [technologies, setTechnologies] = useState<Technology[]>([])
  const [jobs, setJobs] = useState<ImportJob[]>([])
  const [selectedJob, setSelectedJob] = useState<ImportJob | null>(null)
  const [languageId, setLanguageId] = useState('')
  const [technologyId, setTechnologyId] = useState('')
  const [sourceTitle, setSourceTitle] = useState('')
  const [sourceEdition, setSourceEdition] = useState('')
  const [languageVersion, setLanguageVersion] = useState('')
  const [contentCategory, setContentCategory] = useState('LANGUAGE_REFERENCE')
  const [file, setFile] = useState<File | null>(null)
  const [busy, setBusy] = useState(false)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')
  const [success, setSuccess] = useState('')

  const refreshJobs = async () => {
    const query = languageId ? `?languageId=${encodeURIComponent(languageId)}` : ''
    const data = await get<ImportJob[]>(`/admin/curriculum-imports${query}`)
    if (mounted.current) setJobs(data)
  }

  useEffect(() => {
    mounted.current = true
    Promise.all([get<Language[]>('/catalog/languages'), get<ImportJob[]>('/admin/curriculum-imports')])
      .then(([languageData, jobData]) => {
        if (!mounted.current) return
        setLanguages(languageData)
        setJobs(jobData)
        if (languageData[0]) setLanguageId(String(languageData[0].id))
      })
      .catch(e => { if (mounted.current) setError((e as Error).message) })
      .finally(() => { if (mounted.current) setLoading(false) })
    return () => { mounted.current = false }
  }, [])

  useEffect(() => {
    if (!languageId) { setTechnologies([]); setTechnologyId(''); return }
    get<Technology[]>(`/catalog/technologies?languageId=${encodeURIComponent(languageId)}`)
      .then(items => { if (mounted.current) { setTechnologies(items); setTechnologyId('') } })
      .catch(e => { if (mounted.current) setError((e as Error).message) })
  }, [languageId])

  useEffect(() => {
    if (!loading) refreshJobs().catch(e => { if (mounted.current) setError((e as Error).message) })
  }, [languageId])

  const chapterItems = useMemo(() => (selectedJob?.items || []).filter(item => item.itemType === 'CHAPTER'), [selectedJob])
  const subtopicsFor = (chapter: ImportItem) => (selectedJob?.items || []).filter(item => item.itemType === 'SUBTOPIC' && item.parentItemId === chapter.id)

  const selectJob = async (id: number) => {
    setBusy(true); setError(''); setSuccess('')
    try { setSelectedJob(await get<ImportJob>(`/admin/curriculum-imports/${id}/preview`)) }
    catch (e) { setError((e as Error).message) }
    finally { setBusy(false) }
  }

  const upload = async (event: React.FormEvent) => {
    event.preventDefault(); setBusy(true); setError(''); setSuccess('')
    try {
      if (!languageId) throw new Error('Select a target programming language.')
      if (!file) throw new Error('Choose a PDF file first.')
      const form = new FormData()
      form.append('languageId', languageId)
      if (technologyId) form.append('technologyId', technologyId)
      form.append('sourceTitle', sourceTitle)
      form.append('sourceEdition', sourceEdition)
      form.append('languageVersion', languageVersion)
      form.append('contentCategory', contentCategory)
      form.append('file', file)
      const job = await api<ImportJob>('/admin/curriculum-imports', { method: 'POST', body: form })
      if (!mounted.current) return
      setSelectedJob(job)
      setSuccess(job.duplicate ? 'This PDF already has an import job for the selected language and category.' : `Extracted ${job.chapterCount || 0} chapters and ${job.subtopicCount || 0} subtopics.`)
      setFile(null); setSourceTitle(''); setSourceEdition(''); setLanguageVersion('')
      await refreshJobs()
    } catch (e) { if (mounted.current) setError((e as Error).message) }
    finally { if (mounted.current) setBusy(false) }
  }

  const validate = async () => {
    if (!selectedJob || busy) return
    setBusy(true); setError(''); setSuccess('')
    try {
      const job = await post<ImportJob>(`/admin/curriculum-imports/${selectedJob.id}/validate`)
      setSelectedJob(job); setSuccess('Import validated. Review NEW, EXISTING and CONFLICT items before confirming.')
      await refreshJobs()
    } catch (e) { setError((e as Error).message) }
    finally { setBusy(false) }
  }

  const confirmImport = async () => {
    if (!selectedJob || busy || selectedJob.status === 'CONFIRMED') return
    if (!window.confirm(`Confirm importing ${selectedJob.sourceTitle}? New learning records remain DRAFT and existing records will not be overwritten.`)) return
    setBusy(true); setError(''); setSuccess('')
    try {
      const job = await post<ImportJob>(`/admin/curriculum-imports/${selectedJob.id}/confirm`)
      setSelectedJob(job); setSuccess('Import confirmed. New curriculum records were created as drafts; review them in the learning content studio.')
      await refreshJobs()
    } catch (e) { setError((e as Error).message) }
    finally { setBusy(false) }
  }

  const cancelImport = async () => {
    if (!selectedJob || busy || selectedJob.status === 'CONFIRMED') return
    if (!window.confirm(`Cancel the unfinished import “${selectedJob.sourceTitle}”?`)) return
    setBusy(true); setError(''); setSuccess('')
    try {
      const job = await post<ImportJob>(`/admin/curriculum-imports/${selectedJob.id}/cancel`)
      setSelectedJob(job); setSuccess('Import cancelled.')
      await refreshJobs()
    } catch (e) { setError((e as Error).message) }
    finally { setBusy(false) }
  }

  if (loading) return <LoadingState label="Loading universal curriculum importer…" />

  return <div className="page-stack">
    <PageHeading eyebrow="ADMIN CONTENT STUDIO" title="Universal curriculum importer"
      description="Upload a text-based PDF for any catalogued programming language. Codivara extracts a reusable chapter/subtopic preview, keeps provenance, and creates only draft content after confirmation."
      actions={<span className="library-count"><ShieldCheck size={15} /> ADMIN ONLY</span>} />
    {error && <ErrorBanner message={error} />}
    {success && <div className="success-banner"><CheckCircle2 size={16} />{success}</div>}

    <section className="panel admin-import-intro">
      <ShieldCheck size={20} />
      <div><b>One pipeline for every language</b><p>Language-specific behavior lives in catalog data and source content. The importer never edits SQL per chapter or overwrites manual/published learning records.</p></div>
    </section>

    <div className="admin-studio-grid">
      <form className="panel admin-form" onSubmit={upload}>
        <div className="admin-form-head"><div><div className="section-eyebrow">NEW IMPORT JOB</div><h3>Upload curriculum PDF</h3><p>Text-based PDFs are supported first. Scanned or encrypted PDFs are rejected with a clear reason.</p></div><div className="form-type-icon"><FileUp size={20} /></div></div>
        <label className="field"><span>Target programming language *</span><select value={languageId} onChange={e => setLanguageId(e.target.value)} required><option value="">Select a language</option>{languages.map(language => <option key={language.id} value={language.id}>{language.name}</option>)}</select></label>
        <label className="field"><span>Technology / curriculum (optional)</span><select value={technologyId} onChange={e => setTechnologyId(e.target.value)}><option value="">Language-wide curriculum</option>{technologies.map(technology => <option key={technology.id} value={technology.id}>{technology.name}</option>)}</select></label>
        <div className="form-two"><label className="field"><span>Source title *</span><input value={sourceTitle} onChange={e => setSourceTitle(e.target.value)} placeholder="e.g. The Java Language Specification" required /></label><label className="field"><span>Edition / source version</span><input value={sourceEdition} onChange={e => setSourceEdition(e.target.value)} placeholder="e.g. SE 21" /></label></div>
        <div className="form-two"><label className="field"><span>Runtime / language version</span><input value={languageVersion} onChange={e => setLanguageVersion(e.target.value)} placeholder="e.g. Java 21" /></label><label className="field"><span>Content category</span><select value={contentCategory} onChange={e => setContentCategory(e.target.value)}>{Object.entries(categoryLabels).map(([value, label]) => <option key={value} value={value}>{label}</option>)}</select></label></div>
        <label className="field"><span>PDF file * (maximum 25 MB)</span><input type="file" accept="application/pdf,.pdf" onChange={e => setFile(e.target.files?.[0] || null)} required /></label>
        <div className="admin-form-actions"><span>{file ? `${file.name} · ${(file.size / 1024 / 1024).toFixed(2)} MB` : 'The original file is stored outside the web root.'}</span><button className="button button-primary" disabled={busy}><Upload size={15} />{busy ? 'Processing…' : 'Extract PDF'}</button></div>
      </form>

      <section className="panel curriculum-history-panel">
        <div className="panel-heading"><div><span className="section-eyebrow">IMPORT HISTORY</span><h3><History size={16} /> Previous jobs</h3></div><button type="button" className="button button-secondary" onClick={() => refreshJobs().catch(e => setError(e.message))}><RefreshCw size={14} /> Refresh</button></div>
        <div className="curriculum-import-history">{jobs.length === 0 && <p className="empty-state">No curriculum imports yet.</p>}{jobs.map(job => <button type="button" className={`curriculum-import-history-row ${selectedJob?.id === job.id ? 'active' : ''}`} key={job.id} onClick={() => selectJob(job.id)}><span><b>{job.sourceTitle}</b><small>{job.languageName} · {categoryLabels[job.contentCategory] || job.contentCategory}</small></span><strong>{job.status}</strong><em>{job.chapterCount || 0} chapters · {job.subtopicCount || 0} subtopics</em></button>)}</div>
      </section>
    </div>

    {selectedJob && <section className="panel curriculum-import-preview">
      <div className="panel-heading"><div><span className="section-eyebrow">IMPORT PREVIEW · JOB {selectedJob.id}</span><h3>{selectedJob.sourceTitle}</h3><p>{selectedJob.languageName}{selectedJob.technologyName ? ` · ${selectedJob.technologyName}` : ''} · {selectedJob.originalFilename} · {selectedJob.pageCount} pages · {selectedJob.extractedCharacters} extracted characters</p></div><div className="curriculum-import-actions"><button type="button" className="button button-secondary" disabled={busy || selectedJob.status === 'CONFIRMED' || selectedJob.status === 'CANCELLED'} onClick={validate}><CheckCircle2 size={14} /> Validate</button><button type="button" className="button button-primary" disabled={busy || selectedJob.status === 'CONFIRMED' || selectedJob.status === 'CANCELLED'} onClick={confirmImport}><Upload size={14} /> Confirm import</button><button type="button" className="button button-secondary" disabled={busy || selectedJob.status === 'CONFIRMED' || selectedJob.status === 'CANCELLED'} onClick={cancelImport}><XCircle size={14} /> Cancel</button></div></div>
      <div className="curriculum-import-status"><span className={`import-status-${selectedJob.status.toLowerCase()}`}>{selectedJob.status}</span><span>{selectedJob.items?.filter(item => item.duplicateStatus === 'NEW').length || 0} new</span><span>{selectedJob.items?.filter(item => item.duplicateStatus === 'EXISTING').length || 0} existing</span><span>{selectedJob.items?.filter(item => item.duplicateStatus === 'CONFLICT').length || 0} conflicts</span><span>SHA-256 {selectedJob.documentSha256}</span></div>
      {selectedJob.errorMessage && <ErrorBanner message={`${selectedJob.errorCode || 'IMPORT_ERROR'}: ${selectedJob.errorMessage}`} />}
      <div className="curriculum-import-tree">{chapterItems.map(chapter => <details open key={chapter.id}><summary><span>{chapter.title}</span><small>pages {chapter.sourcePageStart}-{chapter.sourcePageEnd} · {chapter.duplicateStatus}</small></summary><div className="curriculum-import-subtopics">{subtopicsFor(chapter).map(item => <article key={item.id}><div><b>{item.title}</b><small>pages {item.sourcePageStart}-{item.sourcePageEnd} · {item.duplicateStatus}</small></div>{item.contentMarkdown && <p>{item.contentMarkdown.slice(0, 260)}{item.contentMarkdown.length > 260 ? '…' : ''}</p>}</article>)}</div></details>)}</div>
      <p className="curriculum-import-note">Confirmation creates missing language chapters, subtopics and reference records through the existing generic tables. Existing matching records are shown but never overwritten. All newly created content remains DRAFT until source review, editorial review and any required code verification are complete.</p>
    </section>}
  </div>
}
