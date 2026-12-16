import { useEffect, useRef, useState } from 'react'
import { allowsTypingPaste, applyTypingModeInput, calculateTypingWpm, evaluateTypingLine } from '../utils/typingPractice'
import type { CSSProperties } from 'react'
import { ArrowRight, BookOpen, Check, Clock3, Keyboard, Palette, RotateCcw, Sparkles, X, Zap } from 'lucide-react'
import '../styles/TypingPracticePage.css'

type Mode = 'Normal' | 'Pro' | 'Phone'
type Theme = { id: string; name: string; bg: string; panel: string; panelAlt: string; accent: string; accentSoft: string; text: string; muted: string; correct: string; error: string; border: string; header: string; input: string }

const THEMES: Theme[] = [
  { id: 'lagoon', name: 'Lagoon Glass', bg: '#dff1f4', panel: '#f2fbfc', panelAlt: '#e9f6f8', accent: '#12a9bd', accentSoft: '#d7f2f5', text: '#334c57', muted: '#8ca6ad', correct: '#0b9eae', error: '#d65f72', border: '#a8d9df', header: '#096579', input: '#f8fdfd' },
  { id: 'serika', name: 'Golden Hour', bg: '#e8e2d2', panel: '#f5f1e8', panelAlt: '#ebe4d4', accent: '#d6a42e', accentSoft: '#f8edc9', text: '#504735', muted: '#9a9079', correct: '#b38b26', error: '#c55e58', border: '#d9cba8', header: '#6c5731', input: '#fbf8f0' },
  { id: 'nord', name: 'Nordic Fjord', bg: '#dce5ed', panel: '#edf2f7', panelAlt: '#e3ebf3', accent: '#5d91b5', accentSoft: '#d9e9f5', text: '#34465a', muted: '#8999aa', correct: '#4f9b88', error: '#c56d76', border: '#c1d0df', header: '#344b63', input: '#f7f9fc' },
  { id: 'rose', name: 'Rose Quartz', bg: '#f0e1e7', panel: '#fff5f7', panelAlt: '#f8e9ef', accent: '#c46b91', accentSoft: '#f8dce8', text: '#624556', muted: '#a58b9b', correct: '#5c9c83', error: '#c84f68', border: '#e6c3d1', header: '#74435e', input: '#fffafb' },
  { id: 'midnight', name: 'Midnight Amethyst', bg: '#171b2d', panel: '#222840', panelAlt: '#29314d', accent: '#a78bfa', accentSoft: '#37345e', text: '#e7e7f3', muted: '#9ba3c1', correct: '#70d6b0', error: '#ff8294', border: '#414968', header: '#171c32', input: '#1b2238' },
  { id: 'emerald', name: 'Emerald Atelier', bg: '#dcebe2', panel: '#eff8f1', panelAlt: '#e4f1e8', accent: '#328d70', accentSoft: '#d7eee3', text: '#304d43', muted: '#829c90', correct: '#278b68', error: '#c85f68', border: '#b9d9c8', header: '#235e4c', input: '#f8fcf8' },
  { id: 'lavender', name: 'Lavender Mist', bg: '#e9e4f5', panel: '#f8f5ff', panelAlt: '#eee9fa', accent: '#8872d6', accentSoft: '#e7e0fa', text: '#49435f', muted: '#9690ad', correct: '#4c9c8b', error: '#cf667b', border: '#d4c9ef', header: '#55477f', input: '#fcfaff' },
  { id: 'obsidian', name: 'Obsidian Mint', bg: '#171d1d', panel: '#202b2a', panelAlt: '#293735', accent: '#a3d6c0', accentSoft: '#30483f', text: '#e2eee8', muted: '#94aaa1', correct: '#a3d6a2', error: '#f08a91', border: '#435b53', header: '#172522', input: '#1a2422' },
  { id: 'copper', name: 'Copper Dusk', bg: '#eadfd5', panel: '#f8eee5', panelAlt: '#f0e3d8', accent: '#bc7654', accentSoft: '#f5dfd1', text: '#59473e', muted: '#a18b7e', correct: '#548d78', error: '#c65b52', border: '#dfc3b1', header: '#754a39', input: '#fff9f3' },
  { id: 'arctic', name: 'Arctic Aurora', bg: '#dcecf0', panel: '#f0f9fb', panelAlt: '#e4f2f5', accent: '#458fa5', accentSoft: '#d5edf2', text: '#304b58', muted: '#839ca7', correct: '#3a9b87', error: '#d36c78', border: '#b7d7df', header: '#275b6c', input: '#f8fdfe' },
]
const PASSAGES = [
  'We know sharks are dangerous but do you know that there is a more dangerous animal we can find on a farm? While sharks kill an average of five people a year, cows kill an average of thirty three people every year.',
  'Great things are not done by impulse, but by a series of small things brought together. Every day gives us another chance to learn something new and improve the skills we use.',
  'The secret of getting ahead is getting started. A clear mind, a steady rhythm, and a little patience can turn a difficult task into a habit that feels natural.',
  'Technology moves quickly, but careful thinking remains valuable. Build a strong foundation, practise with purpose, and let curiosity guide the next step.',
]
const THEME_KEY = 'codivara.typing.theme.v2'
const HISTORY_KEY = 'codivara.typing.test-history.v1'
type Result = { wpm: number; accuracy: number; errors: number; duration: number; date: string }
const randomPassage = () => PASSAGES[Math.floor(Math.random() * PASSAGES.length)]
const formatTime = (seconds: number) => `${Math.floor(seconds / 60)}:${String(seconds % 60).padStart(2, '0')}`

export default function TypingPracticePage() {
  const [themeIndex, setThemeIndex] = useState(() => {
    const saved = localStorage.getItem(THEME_KEY)
    const found = THEMES.findIndex(theme => theme.id === saved)
    return found >= 0 ? found : 0
  })
  const [mode, setMode] = useState<Mode>('Normal')
  const [testStarted, setTestStarted] = useState(false)
  const [testLength, setTestLength] = useState(60)
  const [textLength, setTextLength] = useState('Medium Text')
  const [duration, setDuration] = useState(60)
  const [passage, setPassage] = useState(randomPassage)
  const [typed, setTyped] = useState('')
  const [elapsed, setElapsed] = useState(0)
  const [started, setStarted] = useState(false)
  const [finished, setFinished] = useState(false)
  const [panelOpen, setPanelOpen] = useState(true)
  const [finalResult, setFinalResult] = useState<Result | null>(null)
  const [history, setHistory] = useState<Result[]>(() => {
    try { return JSON.parse(localStorage.getItem(HISTORY_KEY) || '[]') as Result[] } catch { return [] }
  })
  const inputRef = useRef<HTMLTextAreaElement>(null)
  const completionRef = useRef(false)
  const theme = THEMES[themeIndex]
  const evaluation = evaluateTypingLine(passage, typed)
  const correct = evaluation.correctCharacters
  const errors = evaluation.errors
  const accuracy = evaluation.accuracy
  const wpm = calculateTypingWpm(correct, elapsed)
  const remaining = Math.max(0, duration - elapsed)
  const currentIndex = typed.length

  useEffect(() => { localStorage.setItem(THEME_KEY, theme.id) }, [theme])
  useEffect(() => {
    if (!started || finished) return
    const timer = window.setInterval(() => setElapsed(value => value + 1), 1000)
    return () => window.clearInterval(timer)
  }, [started, finished])
  useEffect(() => {
    if (started && elapsed >= duration && !finished) completeTest()
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [elapsed, duration, started, finished])

  function changeTheme() {
    setThemeIndex(current => (current + 1 + Math.floor(Math.random() * (THEMES.length - 1))) % THEMES.length)
  }
  function completeTest(finalTyped = typed) {
    if (completionRef.current) return
    completionRef.current = true
    setFinished(true)
    setStarted(false)
    const finalElapsed = Math.max(1, Math.min(elapsed, duration))
    const finalEvaluation = evaluateTypingLine(passage, finalTyped)
    const result: Result = { wpm: calculateTypingWpm(finalEvaluation.correctCharacters, finalElapsed), accuracy: finalEvaluation.accuracy, errors: finalEvaluation.errors, duration: finalElapsed, date: new Date().toISOString() }
    setFinalResult(result)
    setHistory(current => {
      const next = [result, ...current].slice(0, 25)
      localStorage.setItem(HISTORY_KEY, JSON.stringify(next))
      return next
    })
  }
  function handleInput(value: string) {
    if (finished) return
    const next = applyTypingModeInput(typed, value, passage.length, mode)
    if (next.length > 0 && !started) setStarted(true)
    setTyped(next)
    if (next.length >= passage.length) window.setTimeout(() => completeTest(next), 0)
  }
  function restart(nextPassage = false) {
    completionRef.current = false
    setTyped(''); setElapsed(0); setStarted(false); setFinished(false); setFinalResult(null)
    if (nextPassage) setPassage(randomPassage())
    window.setTimeout(() => inputRef.current?.focus(), 30)
  }
  function closePractice() { restart(); setPanelOpen(true); setTestStarted(false) }
  function beginTest() {
    const source = randomPassage()
    const selected = textLength === 'Short Text' ? source.slice(0, 150).replace(/\s+\S*$/, '') : textLength === 'Long Text' ? source + ' ' + randomPassage() : source
    completionRef.current = false
    setDuration(testLength)
    setPassage(selected)
    setTyped(''); setElapsed(0); setStarted(false); setFinished(false); setFinalResult(null)
    setPanelOpen(true); setTestStarted(true)
    window.setTimeout(() => inputRef.current?.focus(), 80)
  }

  const style = {
    '--tp-bg': theme.bg, '--tp-panel': theme.panel, '--tp-panel-alt': theme.panelAlt, '--tp-accent': theme.accent,
    '--tp-accent-soft': theme.accentSoft, '--tp-text': theme.text, '--tp-muted': theme.muted, '--tp-correct': theme.correct,
    '--tp-error': theme.error, '--tp-border': theme.border, '--tp-header': theme.header, '--tp-input': theme.input,
  } as CSSProperties

  return (
    <div className="typing-app-shell">
      <aside className="typing-side-nav">
        <div className="typing-side-brand"><span><Keyboard size={22}/></span><b>Typing<span>Studio</span></b></div>
        <div className="typing-side-caption">YOUR PRACTICE SPACE</div>
        <button className="typing-side-link active"><Keyboard size={17}/> Typing Test</button>
        <button className="typing-side-link" onClick={() => { setTestStarted(true); setPanelOpen(true); restart() }}><Zap size={17}/> Typing Practice</button>
        <div className="typing-side-caption secondary">LEARN & IMPROVE</div>
        <button className="typing-side-link soon" disabled><BookOpen size={17}/> Typing Lessons <small>SOON</small></button>
        <button className="typing-side-link soon" disabled><Keyboard size={17}/> Tricky Keys <small>SOON</small></button>
        <button className="typing-side-link soon" disabled><Check size={17}/> Typing Benchmark <small>SOON</small></button>
        <button className="typing-side-link soon" disabled><Sparkles size={17}/> Typing Certification <small>SOON</small></button>
        <button className="typing-side-link soon" disabled><Zap size={17}/> Bigram Blitz <small>SOON</small></button>
        <div className="typing-side-bottom"><span>CODIVARA TYPING</span><small>Practice a little. Improve a lot.</small></div>
      </aside>
      <div className="typing-practice-page" style={style}>
      {testStarted && <div className="typing-practice-topline">
        <div className="typing-practice-brand"><span className="typing-brand-mark"><Keyboard size={18}/></span><span>CODIVARA <b>TYPE</b></span><small>FOCUS · FLOW · FLUENCY</small></div>
        <div className="typing-practice-actions"><button className="typing-theme-button" onClick={changeTheme} title="Switch to a different premium theme"><Palette size={15}/><span>Change theme</span><b>{theme.name}</b><Sparkles size={13}/></button></div>
      </div>}
      {!testStarted ? (
        <section className="typing-home-stage">
          <div className="typing-home-hero">
            <div className="typing-home-copy"><div className="typing-home-kicker"><span/> CODIVARA TYPING STUDIO</div><h1>Check your typing skills<br/><em>one keystroke at a time.</em></h1><p>Build speed, accuracy and confidence with focused typing tests designed around your progress.</p><div className="typing-home-trust"><span><Check size={14}/> Live accuracy tracking</span><span><Clock3 size={14}/> Timed practice</span><span><Palette size={14}/> Premium themes</span></div></div>
            <div className="typing-home-illustration" aria-hidden="true"><div className="typing-illustration-orbit"/><div className="typing-illustration-person person-left"><div className="person-head"/><div className="person-body"/><div className="person-laptop"><Keyboard size={38}/></div></div><div className="typing-illustration-person person-right"><div className="person-head"/><div className="person-body"/><div className="person-laptop"><Keyboard size={38}/></div></div><div className="typing-float-chip chip-one">TYPE</div><div className="typing-float-chip chip-two">FOCUS</div></div>
          </div>
          <div className="typing-home-config"><div className="typing-config-heading"><span>SELECT YOUR TEST</span><h2>Ready to find your rhythm?</h2><p>Choose a time and passage length to begin.</p></div><div className="typing-config-controls"><label><span>TEST DURATION</span><select value={testLength} onChange={event => setTestLength(Number(event.target.value))}><option value={30}>30 Second Test</option><option value={60}>1 Minute Test</option><option value={120}>2 Minute Test</option><option value={300}>5 Minute Test</option><option value={600}>10 Minute Test</option></select></label><label><span>PASSAGE LENGTH</span><select value={textLength} onChange={event => setTextLength(event.target.value)}><option>Short Text</option><option>Medium Text</option><option>Long Text</option></select></label></div><button className="typing-start-button" onClick={beginTest}>START TEST <ArrowRight size={17}/></button><div className="typing-home-theme"><span>Make it yours</span><button onClick={changeTheme}><Palette size={15}/> Change theme <b>{theme.name}</b><Sparkles size={13}/></button><small>{THEMES.length} curated premium palettes · a new colour every click</small></div></div>
          <div className="typing-home-features"><div><Keyboard size={19}/><b>Real-time feedback</b><span>See every correct and missed character.</span></div><div><Zap size={19}/><b>Three typing modes</b><span>Normal, Pro and Phone layouts.</span></div><div><Check size={19}/><b>Personal progress</b><span>Keep your recent results on this device.</span></div></div>
        </section>
      ) : <section className="typing-practice-stage">
        <div className="typing-stage-heading"><div className="typing-stage-kicker"><span/> CODIVARA TYPING STUDIO</div><h2>Typing Practice</h2><p>Find your rhythm. Build your speed. Make every keystroke count.</p></div>
        {panelOpen ? <div className={`typing-test-window mode-${mode.toLowerCase()}`}>
          <div className="typing-test-controls">
            <div className="typing-countdown"><Clock3 size={15}/><strong>{formatTime(remaining)}</strong></div>
            <div className="typing-mode-control"><span>MODE</span><div className="typing-mode-switch">{(['Normal', 'Pro', 'Phone'] as Mode[]).map(item => <button key={item} className={mode === item ? 'active' : ''} onClick={() => setMode(item)}>{item}</button>)}</div></div>
            <button className="typing-close" onClick={closePractice}>CLOSE <X size={17}/></button>
          </div>
          <div className="typing-passage-display" onClick={() => inputRef.current?.focus()} role="button" tabIndex={0} onKeyDown={event => { if (event.key === 'Enter' || event.key === ' ') inputRef.current?.focus() }} aria-label="Typing passage, click to focus typing input">
            {passage.split('').map((char, index) => {
              const state = index < typed.length ? (typed[index] === char ? 'typed-correct' : 'typed-error') : index === currentIndex ? 'current' : 'upcoming'
              return <span key={index} className={`typing-passage-char ${state}`}>{char === ' ' ? '\u00a0' : char}</span>
            })}
          </div>
          <div className="typing-input-divider"/>
          {finished ? (
            <div className="typing-finish-panel"><div className="typing-finish-icon"><Check size={22}/></div><span className="typing-finish-label">TEST COMPLETE</span><h3>Nice work. Keep your momentum.</h3>
              <div className="typing-finish-stats"><div><b>{finalResult?.wpm ?? wpm}</b><span>WPM</span></div><div><b>{finalResult?.accuracy ?? accuracy}%</b><span>ACCURACY</span></div><div><b>{finalResult?.errors ?? errors}</b><span>ERRORS</span></div></div>
              <div className="typing-finish-actions"><button onClick={() => restart(true)}><Zap size={14}/> New passage</button><button className="primary" onClick={() => restart()}><RotateCcw size={14}/> Try again</button></div>
            </div>
          ) : (
            <div className="typing-input-area"><label htmlFor="typing-practice-input">START TYPING HERE <span>{typed.length} / {passage.length}</span></label>
              <textarea ref={inputRef} id="typing-practice-input" value={typed} onChange={event => handleInput(event.target.value)} onPaste={event => { event.preventDefault(); if (allowsTypingPaste(mode)) handleInput(event.clipboardData.getData('text')) }} placeholder={mode === 'Pro' ? 'Pro mode: type every character; deletion and paste are disabled.' : 'Start typing the text above...'} spellCheck={false} autoCorrect="off" autoCapitalize="off" inputMode="text" enterKeyHint={mode === 'Phone' ? 'done' : 'enter'} autoFocus/>
              <div className="typing-input-foot"><span>{mode === 'Pro' ? 'Pro mode: no backspace or paste. Every keystroke counts.' : mode === 'Phone' ? 'Phone mode: use your device keyboard for touch-friendly typing.' : started ? 'Stay focused — your timer is running.' : 'The timer starts with your first keystroke.'}</span><button onClick={() => restart()}><RotateCcw size={13}/> Restart</button></div>
            </div>
          )}
        </div> : <button className="typing-reopen-button" onClick={() => { setPanelOpen(true); restart() }}>OPEN TYPING PRACTICE <ArrowRight size={15}/></button>}
        <div className="typing-live-metrics">
          <div><span>YOUR SPEED</span><b>{started || finished ? wpm : '—'} <small>WPM</small></b></div>
          <div><span>ACCURACY</span><b className="metric-correct">{started || finished ? accuracy : '—'}<small>{started || finished ? '%' : ''}</small></b></div>
          <div><span>ERRORS</span><b className="metric-error">{errors}</b></div>
          <div className="typing-duration-control"><span>TEST TIME</span><div>{[30, 60, 120, 300, 600].map(value => <button key={value} className={duration === value ? 'active' : ''} disabled={started || finished} onClick={() => setDuration(value)}>{value < 60 ? `${value}s` : `${value / 60}m`}</button>)}</div></div>
        </div>
        <div className="typing-theme-caption"><span className="typing-theme-swatch" style={{ background: theme.accent }}/><span>Current palette: <b>{theme.name}</b></span><span>{themeIndex + 1} / {THEMES.length} premium themes</span><button onClick={changeTheme}>Surprise me <ArrowRight size={13}/></button></div>
      </section>}
      {testStarted && <section className="typing-history-strip"><div><div className="typing-stage-kicker"><span/> YOUR PRACTICE</div><h3>Recent sessions</h3></div>{history.length ? <div className="typing-history-items">{history.slice(0, 4).map((item, index) => <div key={`${item.date}-${index}`}><b>{item.wpm} <small>WPM</small></b><span>{item.accuracy}% accuracy</span></div>)}</div> : <p>Your completed test results will appear here, saved on this device.</p>}</section>}
      {testStarted && <div className="typing-practice-footer"><span>Codivara Typing Studio</span><span>Practice a little. Improve a lot. <Sparkles size={13}/></span></div>}
      </div>
    </div>
  )
}
