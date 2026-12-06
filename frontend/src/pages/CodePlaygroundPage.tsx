import { useEffect, useMemo, useRef, useState } from 'react'
import { AlertCircle, CheckCircle2, Clock, Download, Gauge, LoaderCircle, Play, RotateCcw, Terminal } from 'lucide-react'
import { PageHeading } from '../components/Ui'
import { get, post } from '../lib/api'

type Language = 'python' | 'java' | 'cpp' | 'javascript'
type PlaygroundStatus = { available: boolean; message: string }
type RunResponse = {
  status: 'SUCCESS' | 'COMPILE_ERROR' | 'RUNTIME_ERROR' | 'TIME_LIMIT_EXCEEDED' | 'MEMORY_LIMIT_EXCEEDED' | 'OUTPUT_LIMIT_EXCEEDED'
  message: string
  stdout: string
  stderr: string
  exitCode?: number | null
  executionTimeMs: number
  memoryMb: number
}

const languageInfo: Record<Language, { label: string; version: string; filename: string; template: string }> = {
  python: {
    label: 'Python', version: 'Python 3.12', filename: 'main.py',
    template: [
      'try:',
      '    name = input().strip()',
      'except EOFError:',
      '    name = ""',
      'print(f"Hello, {name or \'Codivara\'}!")',
      '',
    ].join("\n"),
  },
  java: {
    label: 'Java', version: 'Java 21', filename: 'Main.java',
    template: [
      'import java.util.Scanner;',
      '',
      'public class Main {',
      '    public static void main(String[] args) {',
      '        Scanner scanner = new Scanner(System.in);',
      '        String name = scanner.hasNextLine() ? scanner.nextLine() : "Codivara";',
      '        System.out.println("Hello, " + name + "!");',
      '    }',
      '}',
      '',
    ].join("\n"),
  },
  cpp: {
    label: 'C++', version: 'C++20', filename: 'main.cpp',
    template: [
      '#include <iostream>',
      '#include <string>',
      'using namespace std;',
      '',
      'int main() {',
      '    string name;',
      '    if (!(cin >> name)) name = "Codivara";',
      '    cout << "Hello, " << name << "!\\n";',
      '    return 0;',
      '}',
      '',
    ].join("\n"),
  },
  javascript: {
    label: 'JavaScript', version: 'Node.js 22', filename: 'main.js',
    template: [
      'const fs = require("node:fs");',
      'const name = fs.readFileSync(0, "utf8").trim() || "Codivara";',
      'console.log("Hello, " + name + "!");',
      '',
    ].join("\n"),
  },
}

const initialCode = Object.fromEntries(Object.entries(languageInfo).map(([key, value]) => [key, value.template])) as Record<Language, string>

export default function CodePlaygroundPage() {
  const [language, setLanguage] = useState<Language>('python')
  const [codeByLanguage, setCodeByLanguage] = useState<Record<Language, string>>(initialCode)
  const [stdin, setStdin] = useState('Developer')
  const [result, setResult] = useState<RunResponse | null>(null)
  const [busy, setBusy] = useState(false)
  const [error, setError] = useState('')
  const [runnerStatus, setRunnerStatus] = useState<PlaygroundStatus | null>(null)
  const code = codeByLanguage[language]
  const info = languageInfo[language]
  const sourceByteCount = new TextEncoder().encode(code).length
  const stdinByteCount = new TextEncoder().encode(stdin).length
  const sourceInvalid = !code.trim() || sourceByteCount > 32_768 || code.includes('\0')
  const stdinInvalid = stdinByteCount > 16_384 || stdin.includes('\0')
  const isSuccess = result?.status === 'SUCCESS'
  const mounted = useRef(false)
  useEffect(() => {
    mounted.current = true
    let active = true
    get<PlaygroundStatus>('/playground/status')
      .then(status => { if (active) setRunnerStatus(status) })
      .catch(() => { if (active) setRunnerStatus({ available: false, message: 'The runner status could not be loaded. Check the backend and secure runner connection.' }) })
    return () => { active = false; mounted.current = false }
  }, [])
  const statusLabel = useMemo(() => {
    if (!result) return 'Waiting for execution'
    return result.status.replaceAll('_', ' ').toLowerCase().replace(/\b\w/g, value => value.toUpperCase())
  }, [result])

  const updateCode = (value: string) => setCodeByLanguage(current => ({ ...current, [language]: value }))

  const runCode = async () => {
    if (busy || runnerStatus?.available !== true || sourceInvalid || stdinInvalid) return
    setBusy(true)
    setError('')
    setResult(null)
    try {
      const response = await post<RunResponse>('/playground/run', { language, sourceCode: code, stdin })
      if (mounted.current) setResult(response)
    } catch (cause) {
      if (mounted.current) setError(cause instanceof Error ? cause.message : 'The code could not be executed. Please try again.')
    } finally {
      if (mounted.current) setBusy(false)
    }
  }

  const resetCode = () => {
    setCodeByLanguage(current => ({ ...current, [language]: languageInfo[language].template }))
    setStdin('')
    setResult(null)
    setError('')
  }

  const downloadCode = () => {
    const blob = new Blob([code], { type: 'text/plain;charset=utf-8' })
    const url = URL.createObjectURL(blob)
    const anchor = document.createElement('a')
    anchor.href = url
    anchor.download = info.filename
    document.body.appendChild(anchor)
    anchor.click()
    anchor.remove()
    URL.revokeObjectURL(url)
  }

  return <div className="code-playground-page">
    <PageHeading eyebrow="HANDS-ON CODING WORKSPACE" title="Code Playground" description="Write, compile and run small programs in an isolated environment. Experiment freely without submitting a DSA exercise." actions={<span className={`playground-safe-pill ${runnerStatus?.available ? 'ready' : 'offline'}`}><span/> {runnerStatus === null ? 'Checking runner' : runnerStatus.available ? 'Isolated runner ready' : 'Runner not connected'}</span>} />

    {runnerStatus && !runnerStatus.available && <section className="playground-runner-warning" role="status"><AlertCircle size={16}/><div><strong>Code execution is currently unavailable</strong><p>{runnerStatus?.message || 'Checking the secure runner connection…'} The playground interface is ready, but execution requires the separately deployed and configured isolated runner.</p></div></section>}

    <section className="playground-notice" aria-label="Execution limits">
      <div className="playground-notice-icon"><Terminal size={17}/></div>
      <div><strong>Standalone practice · Not a DSA submission</strong><p>Your source and custom input pass through the Codivara backend to the isolated runner for execution. They are not saved as a submission. Runs have strict time, memory and output limits.</p></div>
    </section>

    <section className="playground-workspace" aria-label="Code editor workspace">
      <div className="playground-toolbar">
        <div className="playground-file-tab"><span className="playground-file-dot"/><span>{info.filename}</span></div>
        <label className="playground-language-select">Language
          <select disabled={busy} value={language} onChange={event => { setLanguage(event.target.value as Language); setResult(null); setError('') }} aria-label="Programming language">
            {Object.entries(languageInfo).map(([key, value]) => <option key={key} value={key}>{value.label} · {value.version}</option>)}
          </select>
        </label>
        <div className="playground-toolbar-actions">
          <button className="playground-tool-button" type="button" onClick={downloadCode} title="Download source code"><Download size={15}/><span>Download</span></button>
          <button className="playground-tool-button" type="button" disabled={busy} onClick={resetCode} title="Reset current language"><RotateCcw size={15}/><span>Reset</span></button>
          <button className="button button-primary playground-run-button" type="button" onClick={runCode} disabled={busy || sourceInvalid || stdinInvalid || runnerStatus?.available !== true}><>{busy ? <LoaderCircle size={15} className="playground-spin"/> : <Play size={15} fill="currentColor"/>}{busy ? 'Running…' : 'Run code'}</></button>
        </div>
      </div>

      <div className="playground-editor-wrap">
        <div className="playground-editor-gutter" aria-hidden="true">{code.split('\n').map((_, index) => <span key={index}>{index + 1}</span>)}</div>
        <textarea className="playground-editor" disabled={busy} value={code} onChange={event => updateCode(event.target.value)} spellCheck={false} autoCapitalize="off" autoCorrect="off" aria-label="Source code editor" wrap="off" placeholder="Write your program here…" onKeyDown={event => {
          if (event.key === 'Tab' && !event.shiftKey) {
            event.preventDefault()
            const editor = event.currentTarget
            const position = editor.selectionStart
            const next = code.slice(0, position) + '    ' + code.slice(editor.selectionEnd)
            updateCode(next)
            requestAnimationFrame(() => editor.setSelectionRange(position + 4, position + 4))
          } else if ((event.ctrlKey || event.metaKey) && event.key === 'Enter') {
            event.preventDefault()
            void runCode()
          }
        }} />
      </div>
      <div className="playground-editor-footer"><span>{info.version}</span><span>UTF-8 · {sourceByteCount.toLocaleString()} / 32,768 bytes{sourceInvalid ? ' · Check source size/content' : ''}</span><span>Tab indents · Ctrl + Enter to run</span></div>
    </section>

    <div className="playground-bottom-grid">
      <section className="playground-panel">
        <div className="playground-panel-heading"><div><span className="playground-panel-icon input"><Terminal size={15}/></span><div><h3>Standard input</h3><p>Provide the input your program reads from stdin.</p></div></div><button type="button" className="playground-clear-button" onClick={() => setStdin('')}>Clear</button></div>
        <textarea className="playground-stdin" disabled={busy} value={stdin} onChange={event => setStdin(event.target.value)} spellCheck={false} aria-label="Standard input" placeholder="Enter input here…" />
        <small className="playground-field-hint">UTF-8 · {stdinByteCount.toLocaleString()} / 16,384 bytes. Leave empty when your program does not need input.{stdinInvalid ? ' Remove NUL characters or reduce the input size.' : ''}</small>
      </section>

      <section className="playground-panel playground-console" aria-live="polite">
        <div className="playground-panel-heading"><div><span className="playground-panel-icon output"><Terminal size={15}/></span><div><h3>Execution console</h3><p>Program output and execution diagnostics.</p></div></div>{result && <span className={`playground-status ${isSuccess ? 'success' : 'failure'}`}>{isSuccess ? <CheckCircle2 size={12}/> : <AlertCircle size={12}/>} {statusLabel}</span>}</div>
        {error ? <div className="playground-request-error"><AlertCircle size={15}/><span>{error}</span></div> : result ? <>
          <div className="playground-metrics"><span><Clock size={12}/> {result.executionTimeMs} ms</span><span><Gauge size={12}/> {result.memoryMb} MB</span>{result.exitCode !== undefined && result.exitCode !== null && <span>Exit code {result.exitCode}</span>}</div>
          <div className="playground-output-block"><div className="playground-output-label">STDOUT</div><pre>{result.stdout || (isSuccess ? 'Program completed with no output.' : 'No standard output.')}</pre></div>
          {(result.stderr || result.status === 'COMPILE_ERROR') && <div className="playground-output-block error"><div className="playground-output-label">STDERR / DIAGNOSTICS</div><pre>{result.stderr || result.message}</pre></div>}
          <p className={`playground-result-message ${isSuccess ? 'success' : 'failure'}`}>{result.message}</p>
        </> : <div className="playground-console-empty"><Terminal size={24}/><strong>Output will appear here</strong><span>Choose a language, write code and press Run code.</span></div>}
      </section>
    </div>

    <div className="playground-footer-note"><AlertCircle size={14}/><span>Security note: programs run in disposable sandboxes with network access disabled, bounded resources and automatic cleanup. Do not use this playground for secrets or sensitive data.</span></div>
  </div>
}
