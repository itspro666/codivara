import { useCallback, useEffect, useState } from 'react'
import { CheckCircle2, ChevronDown, FlaskConical, Save, ShieldCheck, Upload } from 'lucide-react'
import { get, post, put } from '../lib/api'
import { hasUnsavedTestCaseChanges } from '../lib/dsaJudgeReview'

type JudgeConfig = {
  inputContract: string; outputContract: string; supportedLanguages: string[] | string
  timeLimitMs: number; memoryLimitMb: number; status: string; reviewNotes?: string
}
type TestCase = { id: number; title: string; stdin: string; expectedStdout: string; hidden: boolean; sortOrder: number; status: string; reviewNotes?: string }
type AdminJudge = { exercise: { id: number; slug: string; title: string; status: string }; config: JudgeConfig | null; testCases: TestCase[]; supportedLanguages: string[] }
type DraftCase = { title: string; stdin: string; expectedStdout: string; hidden: boolean; sortOrder: number }

const EMPTY_CASE: DraftCase = { title: '', stdin: '', expectedStdout: '', hidden: false, sortOrder: 1 }
function parseLanguages(value: JudgeConfig['supportedLanguages'] | undefined, fallback: string[]) {
  if (Array.isArray(value)) return value
  if (typeof value === 'string') { try { const parsed: unknown = JSON.parse(value); return Array.isArray(parsed) ? parsed.map(String) : fallback } catch { return fallback } }
  return fallback
}

export default function DsaJudgeAdminPanel({ exerciseId }: { exerciseId: number }) {
  const [data, setData] = useState<AdminJudge | null>(null)
  const [inputContract, setInputContract] = useState('')
  const [outputContract, setOutputContract] = useState('')
  const [languages, setLanguages] = useState<string[]>([])
  const [timeLimitMs, setTimeLimitMs] = useState(2000)
  const [memoryLimitMb, setMemoryLimitMb] = useState(128)
  const [caseDraft, setCaseDraft] = useState<DraftCase>({ ...EMPTY_CASE })
  const [bulkJson, setBulkJson] = useState('')
  const [editing, setEditing] = useState<Record<number, DraftCase>>({})
  const [reviewNotes, setReviewNotes] = useState<Record<number, string>>({})
  const [configNotes, setConfigNotes] = useState('Reviewed input/output contract and the approved public/hidden test coverage.')
  const [busy, setBusy] = useState(false)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')
  const [notice, setNotice] = useState('')

  const fetchData = useCallback(() => get<AdminJudge>(`/admin/dsa/exercises/${exerciseId}/judge`), [exerciseId])

  const applyData = useCallback((result: AdminJudge) => {
    setData(result)
    const fallback = result.supportedLanguages || []
    setInputContract(result.config?.inputContract || '')
    setOutputContract(result.config?.outputContract || '')
    setLanguages(parseLanguages(result.config?.supportedLanguages, fallback))
    setTimeLimitMs(result.config?.timeLimitMs || 2000)
    setMemoryLimitMb(result.config?.memoryLimitMb || 128)
    setEditing(Object.fromEntries(result.testCases.map(item => [item.id, {
      title: item.title, stdin: item.stdin, expectedStdout: item.expectedStdout,
      hidden: item.hidden, sortOrder: item.sortOrder
    }])))
  }, [])

  const load = useCallback(async () => {
    const result = await fetchData()
    applyData(result)
  }, [fetchData, applyData])

  useEffect(() => {
    let active = true
    setData(null)
    setError('')
    setLoading(true)
    fetchData()
      .then(result => { if (active) applyData(result) })
      .catch(reason => { if (active) setError(reason instanceof Error ? reason.message : 'Judge admin data unavailable.') })
      .finally(() => { if (active) setLoading(false) })
    return () => { active = false }
  }, [fetchData, applyData])

  const runAction = async (action: () => Promise<unknown>, success: string) => {
    setBusy(true); setError(''); setNotice('')
    try { await action(); await load(); setNotice(success) }
    catch (reason) { setError(reason instanceof Error ? reason.message : 'Could not save judge configuration.') }
    finally { setBusy(false) }
  }

  const saveConfig = () => runAction(() => put(`/admin/dsa/exercises/${exerciseId}/judge/config`, {
    inputContract, outputContract, supportedLanguages: languages,
    timeLimitMs: Number(timeLimitMs), memoryLimitMb: Number(memoryLimitMb)
  }), 'Judge configuration saved as DRAFT. Review it after approving testcases.')

  const createCase = () => runAction(() => post(`/admin/dsa/exercises/${exerciseId}/judge/test-cases`, caseDraft), 'Testcase created as DRAFT.')
  const importCases = () => {
    let parsed: unknown
    try { parsed = JSON.parse(bulkJson) } catch { setError('Bulk import must be valid JSON.'); return }
    if (!Array.isArray(parsed) || parsed.length < 1 || parsed.length > 50) {
      setError('Provide a JSON array containing between 1 and 50 testcase objects.'); return
    }
    runAction(() => post(`/admin/dsa/exercises/${exerciseId}/judge/test-cases/import`, { testCases: parsed }),
      `${parsed.length} testcase(s) imported as DRAFT. Review every case before approval.`)
  }
  const updateCase = (id: number) => runAction(() => put(`/admin/dsa/exercises/${exerciseId}/judge/test-cases/${id}`, editing[id]), 'Testcase updated and returned to DRAFT for re-review.')
  const reviewCase = (id: number, decision: 'APPROVE' | 'REJECT') => runAction(() => post(`/admin/dsa/exercises/${exerciseId}/judge/test-cases/${id}/review`, {
    decision, reviewNotes: reviewNotes[id] || (decision === 'APPROVE' ? 'Reviewed input, expected output and edge-case coverage.' : 'Requires additional review and correction.')
  }), `Testcase ${decision === 'APPROVE' ? 'approved' : 'rejected'}.`)
  const reviewConfig = (decision: 'READY' | 'PAUSED') => runAction(() => post(`/admin/dsa/exercises/${exerciseId}/judge/review`, {
    decision, reviewNotes: configNotes
  }), `Judge configuration ${decision === 'READY' ? 'activated' : 'paused'}.`)
  const approvedCases = data?.testCases.filter(item => item.status === 'APPROVED') || []
  const draftCases = data?.testCases.filter(item => item.status === 'DRAFT') || []
  const rejectedCases = data?.testCases.filter(item => item.status === 'REJECTED') || []
  const approvedVisibleCases = approvedCases.filter(item => !item.hidden)
  const approvedHiddenCases = approvedCases.filter(item => item.hidden)
  const canActivate = approvedCases.length >= 3 && approvedHiddenCases.length > 0 && approvedVisibleCases.length > 0

  if (loading) return <div className="dsa-judge-admin" aria-live="polite">Loading online judge settings…</div>
  if (!data) return <div className="dsa-judge-admin"><span className="section-eyebrow">ONLINE JUDGE SETUP</span>{error && <p className="dsa-judge-admin-error" role="alert">{error}</p>}<button className="button button-secondary" type="button" disabled={busy} onClick={() => { setLoading(true); setError(''); load().catch(reason => setError(reason instanceof Error ? reason.message : 'Judge admin data unavailable.')).finally(() => setLoading(false)) }}>Retry loading judge settings</button></div>
  return <details className="dsa-judge-admin">
    <summary><span><FlaskConical size={15}/> Configure online judge</span><span className={`dsa-judge-status ${data.config?.status === 'READY' ? 'ready' : 'pending'}`}>{data.config?.status || 'Not configured'} <ChevronDown size={12}/></span></summary>
    <div className="dsa-judge-admin-body">
      <p className="dsa-judge-admin-note">Define the exact stdin/stdout contract, create representative tests, approve visible and hidden cases, then activate the judge. Changing a testcase or contract returns the configuration to DRAFT.</p>
      <div className="dsa-judge-admin-grid">
        <label>Input contract<textarea rows={3} maxLength={3000} value={inputContract} onChange={event => setInputContract(event.target.value)} placeholder="Describe each input line, token, and constraint."/></label>
        <label>Output contract<textarea rows={3} maxLength={3000} value={outputContract} onChange={event => setOutputContract(event.target.value)} placeholder="Describe exact output format and ordering."/></label>
      </div>
      <div className="dsa-judge-admin-limits"><label>Time limit (ms)<input type="number" min={250} max={5000} value={timeLimitMs} onChange={event => setTimeLimitMs(Number(event.target.value))}/></label><label>Memory limit (MB)<input type="number" min={32} max={256} value={memoryLimitMb} onChange={event => setMemoryLimitMb(Number(event.target.value))}/></label></div>
      <div className="dsa-judge-admin-languages"><b>Allowed languages</b>{data.supportedLanguages.map(item => <label key={item}><input type="checkbox" checked={languages.includes(item)} onChange={event => setLanguages(current => event.target.checked ? [...current, item] : current.filter(value => value !== item))}/>{item}</label>)}</div>
      <button className="button button-secondary" type="button" disabled={busy || !inputContract.trim() || !outputContract.trim() || languages.length === 0} onClick={saveConfig}><Save size={13}/> Save judge contract</button>

      <div className="dsa-judge-admin-section"><h6>Testcase inventory · {data.testCases.length}</h6>
        <div className="dsa-judge-review-summary" role="status" aria-live="polite" aria-label="Testcase review progress">
          <span><b>{draftCases.length}</b> Draft</span><span><b>{approvedCases.length}</b> Approved</span><span><b>{rejectedCases.length}</b> Rejected</span>
          <span><b>{approvedVisibleCases.length}</b> Approved visible</span><span><b>{approvedHiddenCases.length}</b> Approved hidden</span>
        </div>
        {data.testCases.map(item => {
          const draft = editing[item.id] || {
            title: item.title, stdin: item.stdin, expectedStdout: item.expectedStdout,
            hidden: item.hidden, sortOrder: item.sortOrder
          }
          const hasUnsavedChanges = hasUnsavedTestCaseChanges(item, draft)
          return <details className="dsa-judge-admin-case" key={item.id}>
            <summary><b>{item.title}</b><span>{item.hidden ? 'HIDDEN' : 'VISIBLE'} · {item.status}</span></summary>
            <div className="dsa-judge-admin-grid">
              <label>Title<input value={draft.title} onChange={event => setEditing(current => ({ ...current, [item.id]: { ...draft, title: event.target.value } }))}/></label>
              <label>Sort order<input type="number" min={0} max={1000} value={draft.sortOrder} onChange={event => setEditing(current => ({ ...current, [item.id]: { ...draft, sortOrder: Number(event.target.value) } }))}/></label>
              <label>Standard input (stdin)<textarea rows={3} value={draft.stdin} onChange={event => setEditing(current => ({ ...current, [item.id]: { ...draft, stdin: event.target.value } }))}/></label>
              <label>Expected standard output<textarea rows={3} value={draft.expectedStdout} onChange={event => setEditing(current => ({ ...current, [item.id]: { ...draft, expectedStdout: event.target.value } }))}/></label>
            </div>
            <label className="dsa-judge-admin-hidden"><input type="checkbox" checked={draft.hidden} onChange={event => setEditing(current => ({ ...current, [item.id]: { ...draft, hidden: event.target.checked } }))}/> Hidden testcase (never reveal input/output to learners)</label>
            {hasUnsavedChanges && <p className="dsa-judge-admin-note" role="status">Unsaved edits: save this testcase before requesting approval. Review always applies to the saved values.</p>}
            <button className="button button-secondary" type="button" disabled={busy || !hasUnsavedChanges} onClick={() => updateCase(item.id)}>Save changes</button>
            {item.status !== 'APPROVED' && <>
              <label>Review note<input value={reviewNotes[item.id] || ''} onChange={event => setReviewNotes(current => ({ ...current, [item.id]: event.target.value }))} placeholder="At least 12 characters"/></label>
              <div className="dsa-review-actions">
                <button className="button button-secondary" type="button" disabled={busy || hasUnsavedChanges} onClick={() => reviewCase(item.id, 'REJECT')}>Reject</button>
                <button className="button button-primary" type="button" disabled={busy || hasUnsavedChanges} onClick={() => reviewCase(item.id, 'APPROVE')}><CheckCircle2 size={13}/> Approve testcase</button>
              </div>
            </>}
          </details>
        })}</div>

      <div className="dsa-judge-admin-section"><h6>Add testcase</h6><div className="dsa-judge-admin-grid"><label>Title<input value={caseDraft.title} onChange={event => setCaseDraft(current => ({ ...current, title: event.target.value }))} placeholder="Example · empty input"/></label><label>Sort order<input type="number" min={0} max={1000} value={caseDraft.sortOrder} onChange={event => setCaseDraft(current => ({ ...current, sortOrder: Number(event.target.value) }))}/></label><label>Standard input<textarea rows={3} value={caseDraft.stdin} onChange={event => setCaseDraft(current => ({ ...current, stdin: event.target.value }))}/></label><label>Expected standard output<textarea rows={3} value={caseDraft.expectedStdout} onChange={event => setCaseDraft(current => ({ ...current, expectedStdout: event.target.value }))}/></label></div><label className="dsa-judge-admin-hidden"><input type="checkbox" checked={caseDraft.hidden} onChange={event => setCaseDraft(current => ({ ...current, hidden: event.target.checked }))}/> Hidden testcase</label><button className="button button-secondary" type="button" disabled={busy || !caseDraft.title.trim()} onClick={createCase}>Add testcase as DRAFT</button></div>

      <div className="dsa-judge-admin-section"><h6>Bulk import draft testcases</h6>
        <p className="dsa-judge-admin-note">Paste a JSON array of testcase objects with title, stdin, expectedStdout, hidden and sortOrder. Imports are atomic, limited to 50 cases per exercise, and every case remains DRAFT until an administrator reviews it.</p>
        <label>Testcase JSON<textarea rows={8} value={bulkJson} onChange={event => setBulkJson(event.target.value)} spellCheck={false} placeholder={'[\n  { "title": "empty input", "stdin": "0\n", "expectedStdout": "\n", "hidden": false, "sortOrder": 10 },\n  { "title": "large case", "stdin": "...", "expectedStdout": "...", "hidden": true, "sortOrder": 20 }\n]'}/></label>
        <button className="button button-secondary" type="button" disabled={busy || !bulkJson.trim()} onClick={importCases}><Upload size={13}/> Import as DRAFT</button>
      </div>

      <div className="dsa-judge-admin-section"><h6>Activate judge</h6><p className="dsa-judge-admin-note">Activation requires at least three approved cases, including at least one visible and one hidden testcase. Every case and the input/output contract must be reviewed independently.</p><label>Administrator review notes<textarea rows={2} value={configNotes} onChange={event => setConfigNotes(event.target.value)} maxLength={2000}/></label><div className="dsa-review-actions"><button className="button button-secondary" type="button" disabled={busy || !data.config} onClick={() => reviewConfig('PAUSED')}>Pause judge</button><button className="button button-primary" type="button" disabled={busy || !data.config || !canActivate} aria-describedby={`dsa-judge-activation-requirements-${exerciseId}`} onClick={() => reviewConfig('READY')}><ShieldCheck size={13}/> Approve & activate</button></div><p id={`dsa-judge-activation-requirements-${exerciseId}`} className="dsa-judge-admin-note">{canActivate ? 'The testcase-count and visibility requirements are satisfied. Configuration approval and the external runner must still be available.' : `Not ready: ${Math.max(0, 3 - approvedCases.length)} more approved testcase(s) required; ${approvedVisibleCases.length ? 'visible sample present' : 'at least one approved visible testcase required'}; ${approvedHiddenCases.length ? 'hidden case present' : 'at least one approved hidden testcase required'}.`}</p></div>
      {notice && <p className="dsa-judge-admin-notice" role="status" aria-live="polite">{notice}</p>}{error && <p className="dsa-judge-admin-error" role="alert">{error}</p>}
    </div>
  </details>
}
