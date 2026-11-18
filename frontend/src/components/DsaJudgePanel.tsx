import { useEffect, useMemo, useState, type KeyboardEvent } from 'react'
import { AlertCircle, CheckCircle2, Clock3, Code2, Cpu, LoaderCircle, Play, RotateCcw, ShieldCheck, XCircle } from 'lucide-react'
import { useAuth } from '../context/AuthContext'
import { get, post } from '../lib/api'
import { fitUtf8Source, utf8ByteLength } from '../lib/utf8Source'

type SampleCase = { title: string; stdin: string; expectedStdout: string }
type JudgeConfig = {
  exerciseId: number; enabled: boolean; runnerConfigured: boolean; message: string
  inputContract?: string; outputContract?: string; supportedLanguages: string[]
  timeLimitMs?: number; memoryLimitMb?: number; sampleCases: SampleCase[]
}
type VisibleResult = {
  title: string; verdict: string; executionTimeMs?: number; memoryMb?: number
  actualStdout?: string; failureMessage?: string
}
type Submission = {
  submissionId: string; language: string; verdict: string; visibleTestCases: number
  visiblePassedTestCases: number; hasHiddenTests: boolean; executionTimeMs?: number; peakMemoryMb?: number
  compilerMessage?: string; visibleResults?: VisibleResult[]; submittedAt?: string
}
type HistoryItem = Omit<Submission, 'visibleResults' | 'compilerMessage' | 'hasHiddenTests' | 'peakMemoryMb'>

const STARTERS: Record<string, string> = {
  python: 'import sys\n\ndef solve():\n    data = sys.stdin.read().strip().split()\n    # Parse the input format described above.\n    # Print the required result to stdout.\n    pass\n\nif __name__ == "__main__":\n    solve()\n',
  java: 'import java.io.*;\nimport java.util.*;\n\npublic class Main {\n    public static void main(String[] args) throws Exception {\n        BufferedReader in = new BufferedReader(new InputStreamReader(System.in));\n        // Parse the input format described above.\n        // Print the required result to stdout.\n    }\n}\n',
  cpp: '#include <bits/stdc++.h>\nusing namespace std;\n\nint main() {\n    ios::sync_with_stdio(false);\n    cin.tie(nullptr);\n    // Parse the input format described above.\n    // Print the required result to stdout.\n    return 0;\n}\n',
  javascript: "const fs = require('node:fs');\nconst input = fs.readFileSync(0, 'utf8').trim();\n// Parse the input format described above.\n// Print the required result to stdout.\n"
}

function verdictLabel(value: string) {
  return value.replaceAll('_', ' ').toLowerCase().replace(/\b\w/g, letter => letter.toUpperCase())
}

function VerdictIcon({ verdict }: { verdict: string }) {
  if (verdict === 'ACCEPTED') return <CheckCircle2 size={16}/>
  if (['RUNNING', 'QUEUED'].includes(verdict)) return <LoaderCircle size={16} className="dsa-judge-spin"/>
  if (['COMPILE_ERROR', 'RUNTIME_ERROR', 'RUNNER_ERROR', 'RUNNER_UNAVAILABLE', 'REJECTED'].includes(verdict)) return <XCircle size={16}/>
  return <AlertCircle size={16}/>
}

export default function DsaJudgePanel({ exerciseId }: { exerciseId: number }) {
  const { user } = useAuth()
  const [config, setConfig] = useState<JudgeConfig | null>(null)
  const [language, setLanguage] = useState('python')
  const [source, setSource] = useState(STARTERS.python)
  const [sourceByLanguage, setSourceByLanguage] = useState<Record<string, string>>({ python: STARTERS.python })
  const [result, setResult] = useState<Submission | null>(null)
  const [history, setHistory] = useState<HistoryItem[]>([])
  const [loading, setLoading] = useState(true)
  const [running, setRunning] = useState(false)
  const [error, setError] = useState('')

  useEffect(() => {
    let active = true
    setLoading(true); setError(''); setConfig(null); setResult(null)
    get<JudgeConfig>(`/dsa/exercises/${exerciseId}/judge-config`)
      .then(value => {
        if (!active) return
        setConfig(value)
        const first = value.supportedLanguages?.[0] || 'python'
        const starter = STARTERS[first] || STARTERS.python
        setLanguage(first); setSource(starter); setSourceByLanguage({ [first]: starter })
      })
      .catch(reason => { if (active) setError(reason instanceof Error ? reason.message : 'Judge information could not be loaded.') })
      .finally(() => { if (active) setLoading(false) })
    return () => { active = false }
  }, [exerciseId])

  useEffect(() => {
    let active = true
    setHistory([])
    if (!user) return () => { active = false }
    get<HistoryItem[]>(`/dsa/exercises/${exerciseId}/submissions`)
      .then(value => { if (active) setHistory(value) })
      .catch(() => { if (active) setHistory([]) })
    return () => { active = false }
  }, [exerciseId, user])

  const languageNames = useMemo(() => ({ python: 'Python', java: 'Java', cpp: 'C++', javascript: 'JavaScript' } as Record<string, string>), [])
  const sourceBytes = useMemo(() => utf8ByteLength(source), [source])
  const lineCount = useMemo(() => source.split('\n').length, [source])

  const changeLanguage = (value: string) => {
    const nextSource = sourceByLanguage[value] ?? STARTERS[value] ?? ''
    setLanguage(value)
    setSource(nextSource)
    setSourceByLanguage(current => current[value] === undefined ? { ...current, [value]: nextSource } : current)
  }

  const resetEditor = () => {
    const starter = STARTERS[language] || ''
    setSource(starter)
    setSourceByLanguage(current => ({ ...current, [language]: starter }))
    setError('')
  }

  const handleEditorKeyDown = (event: KeyboardEvent<HTMLTextAreaElement>) => {
    if (event.key === 'Tab') {
      event.preventDefault()
      const target = event.currentTarget
      const start = target.selectionStart
      const end = target.selectionEnd
      const next = fitUtf8Source(`${source.slice(0, start)}    ${source.slice(end)}`, 32768)
      setSource(next)
      setSourceByLanguage(current => ({ ...current, [language]: next }))
      requestAnimationFrame(() => { target.selectionStart = target.selectionEnd = start + 4 })
    } else if (event.key === 'Enter' && (event.ctrlKey || event.metaKey)) {
      event.preventDefault()
      if (!running) void run()
    }
  }

  const run = async () => {
    if (!user) { setError('Sign in to submit code and save your submission history.'); return }
    if (!config?.enabled) return
    if (!source.trim()) { setError('Enter your solution before submitting.'); return }
    setRunning(true); setError(''); setResult(null)
    try {
      const submitted = await post<Submission>(`/dsa/exercises/${exerciseId}/submissions`, { language, sourceCode: source })
      setResult(submitted)
      const latest = await get<HistoryItem[]>(`/dsa/exercises/${exerciseId}/submissions`)
      setHistory(latest)
    } catch (reason) {
      setError(reason instanceof Error ? reason.message : 'The submission could not be completed.')
    } finally { setRunning(false) }
  }

  if (loading) return <div className="dsa-judge-shell"><div className="dsa-judge-muted">Checking secure judge availability…</div></div>
  if (error && !config) return <div className="dsa-judge-shell"><div className="dsa-judge-error">{error}</div></div>
  if (!config || !config.enabled) return <div className="dsa-judge-shell dsa-judge-unavailable"><div className="dsa-judge-title"><span><Code2 size={17}/> ONLINE CODE JUDGE</span><span className="dsa-judge-status pending">Not available yet</span></div><p>{config?.message || 'The judge configuration for this exercise is not ready.'}</p></div>

  return <section className="dsa-judge-shell" aria-label="Online code judge">
    <div className="dsa-judge-title"><div><span className="section-eyebrow">PRACTICE WORKSPACE</span><h5><Code2 size={17}/> Run your solution</h5></div><span className={`dsa-judge-status ${config.runnerConfigured ? 'ready' : 'pending'}`}>{config.runnerConfigured ? <><ShieldCheck size={13}/> Secure runner connected</> : <><AlertCircle size={13}/> Runner configuration pending</>}</span></div>
    <div className="dsa-judge-contract"><div><b>Input format</b><p>{config.inputContract}</p></div><div><b>Output format</b><p>{config.outputContract}</p></div></div>
    <p className="dsa-judge-comparison-note">Output matching normalizes line endings and trailing whitespace. Leading whitespace and internal spacing remain significant.</p>
    {config.sampleCases.length > 0 && <details className="dsa-judge-samples"><summary>View sample tests ({config.sampleCases.length})</summary>{config.sampleCases.map((item, index) => <div className="dsa-judge-sample" key={`${item.title}-${index}`}><b>{item.title}</b><div><small>Input</small><pre>{item.stdin}</pre></div><div><small>Expected output</small><pre>{item.expectedStdout}</pre></div></div>)}</details>}
    <div className="dsa-judge-toolbar"><label>Language<select value={language} onChange={event => changeLanguage(event.target.value)}>{config.supportedLanguages.map(item => <option value={item} key={item}>{languageNames[item] || item}</option>)}</select></label><span><Clock3 size={13}/> {config.timeLimitMs} ms</span><span><Cpu size={13}/> {config.memoryLimitMb} MB</span><span id={`dsa-code-size-${exerciseId}`} role="status" aria-live="polite">{lineCount} lines · {sourceBytes.toLocaleString()} / 32,768 bytes</span></div>
    <label className="dsa-judge-editor-label" htmlFor={`dsa-code-${exerciseId}`}>Solution source</label>
    <textarea id={`dsa-code-${exerciseId}`} className="dsa-judge-editor" value={source} onChange={event => { const next = fitUtf8Source(event.target.value, 32768); setSource(next); setSourceByLanguage(current => ({ ...current, [language]: next })) }} spellCheck={false} autoCapitalize="off" autoCorrect="off" onKeyDown={handleEditorKeyDown} aria-label="Source code editor" aria-describedby={`dsa-code-size-${exerciseId}`} />
    <div className="dsa-judge-actions"><span>Tab inserts 4 spaces · Ctrl/⌘ + Enter submits · source is not retained in submission history.</span><div className="dsa-judge-editor-buttons"><button className="button button-secondary" type="button" onClick={resetEditor} disabled={running}><RotateCcw size={13}/> Reset starter</button><button className="button button-primary" type="button" onClick={run} disabled={running || !user || source.trim().length === 0 || sourceBytes > 32768}><Play size={15}/>{running ? 'Running tests…' : 'Run & submit'}</button></div></div>
    {!user && <p className="dsa-judge-muted">Sign in to use the judge. Submission history is private to your account.</p>}
    {error && <div className="dsa-judge-error" role="alert">{error}</div>}
    {result && <div className={`dsa-judge-result ${result.verdict.toLowerCase()}`}><div className="dsa-judge-result-head"><strong><VerdictIcon verdict={result.verdict}/> {verdictLabel(result.verdict)}</strong><span>{result.visiblePassedTestCases}/{result.visibleTestCases} public samples passed</span></div><div className="dsa-judge-result-metrics"><span><Clock3 size={13}/> {result.executionTimeMs ?? 0} ms</span><span><Cpu size={13}/> {result.peakMemoryMb ?? 0} MB</span><span>{result.language.toUpperCase()}</span></div>{result.compilerMessage && <pre className="dsa-judge-message">{result.compilerMessage}</pre>}{result.visibleResults?.map((item, index) => <div className="dsa-judge-test-result" key={`${item.title}-${index}`}><span><VerdictIcon verdict={item.verdict}/> {item.title}</span><small>{verdictLabel(item.verdict)} · {item.executionTimeMs ?? 0} ms</small>{item.failureMessage && <p>{item.failureMessage}</p>}{item.actualStdout !== undefined && <pre>{item.actualStdout || '(no output)'}</pre>}</div>)}{result.hasHiddenTests && <p className="dsa-judge-hidden-note">Hidden tests are included in the final verdict; their count, inputs, expected outputs and individual outcomes are not exposed.</p>}</div>}
    {history.length > 0 && <div className="dsa-judge-history"><h6>Recent submissions</h6>{history.slice(0, 8).map(item => <button type="button" key={item.submissionId} className="dsa-judge-history-item" onClick={async () => { try { setResult(await get<Submission>(`/dsa/submissions/${item.submissionId}`)) } catch (reason) { setError(reason instanceof Error ? reason.message : 'Submission details unavailable.') } }}><span><VerdictIcon verdict={item.verdict}/> {verdictLabel(item.verdict)}</span><small>{item.language} · {item.visiblePassedTestCases}/{item.visibleTestCases} public samples · {item.executionTimeMs ?? 0} ms</small></button>)}</div>}
  </section>
}
