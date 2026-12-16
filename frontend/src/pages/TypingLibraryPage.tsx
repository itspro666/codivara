import { useEffect, useMemo, useState } from 'react'
import { ArrowLeft, ArrowRight, Bookmark, BookOpen, Check, ChevronDown, ChevronLeft, ChevronRight, Clock3, Library, MoonStar, Search, Sparkles, Sun, Trophy, X, RotateCcw, Keyboard, BookMarked } from 'lucide-react'
import { calculateTypingWpm, evaluateTypingLine, splitTypingLines } from '../lib/typingPractice'
import './TypingLibraryPage.css'

type Chapter = { title: string; text: string }
type Book = { id: string; title: string; author: string; genre: string; level: 'Beginner' | 'Intermediate' | 'Advanced'; description: string; cover: string; coverAccent: string; chapters: Chapter[] }
type ProgressMap = Record<string, number>
type HistoryEntry = { bookTitle: string; chapterTitle: string; wpm: number; accuracy: number; errors: number; completedAt: string }

const BOOKS: Book[] = [
  {
    id: 'alice', title: 'Alice’s Adventures in Wonderland', author: 'Lewis Carroll', genre: 'Fantasy', level: 'Beginner',
    description: 'A curious journey down a rabbit hole and into a world of imagination.',
    cover: 'ALICE', coverAccent: 'sage',
    chapters: [
      { title: 'Down the Rabbit-Hole', text: 'Alice was beginning to get very tired of sitting by her sister on the bank, and of having nothing to do. Once or twice she had peeped into the book her sister was reading, but it had no pictures or conversations in it.' },
      { title: 'The Pool of Tears', text: 'Curiouser and curiouser! cried Alice. She was so much surprised, that for the moment she quite forgot how to speak good English. Now I’m opening out like the largest telescope that ever was!' },
    ],
  },
  {
    id: 'sherlock', title: 'The Adventures of Sherlock Holmes', author: 'Arthur Conan Doyle', genre: 'Mystery', level: 'Intermediate',
    description: 'Follow the celebrated detective through a collection of memorable cases.',
    cover: 'HOLMES', coverAccent: 'umber',
    chapters: [
      { title: 'A Scandal in Bohemia', text: 'To Sherlock Holmes she is always the woman. I have seldom heard him mention her under any other name. In his eyes she eclipses and predominates the whole of her sex.' },
      { title: 'The Red-Headed League', text: 'I had called upon my friend, Mr. Sherlock Holmes, one day in the autumn of last year, and found him in deep conversation with a very stout, florid-faced elderly gentleman.' },
    ],
  },
  {
    id: 'pride', title: 'Pride and Prejudice', author: 'Jane Austen', genre: 'Romance', level: 'Intermediate',
    description: 'A sharp and witty story of manners, family and first impressions.',
    cover: 'PRIDE', coverAccent: 'rose',
    chapters: [
      { title: 'Chapter 1', text: 'It is a truth universally acknowledged, that a single man in possession of a good fortune, must be in want of a wife. However little known the feelings or views of such a man may be on his first entering a neighbourhood.' },
      { title: 'Chapter 2', text: 'Mr. Bennet was among the earliest of those who waited on Mr. Bingley. He had always intended to visit him, though to the last always assuring his wife that he should not go.' },
    ],
  },
  {
    id: 'moby', title: 'Moby-Dick', author: 'Herman Melville', genre: 'Adventure', level: 'Advanced',
    description: 'Join a voyage across the ocean in one of literature’s great adventures.',
    cover: 'MOBY-DICK', coverAccent: 'ocean',
    chapters: [
      { title: 'Loomings', text: 'Call me Ishmael. Some years ago—never mind how long precisely—having little or no money in my purse, and nothing particular to interest me on shore, I thought I would sail about a little and see the watery part of the world.' },
      { title: 'The Carpet-Bag', text: 'I stuffed a shirt or two into my old carpet-bag, tucked it under my arm, and started for Cape Horn and the Pacific. Leaving the good city of Manhattan, I duly arrived in New Bedford.' },
    ],
  },
]

const HISTORY_KEY = 'codivara.typing.history.v1'
const PROGRESS_KEY = 'codivara.typing.progress.v1'
const readStored = <T,>(key: string, fallback: T): T => {
  try { const value = localStorage.getItem(key); return value ? JSON.parse(value) as T : fallback } catch { return fallback }
}
const formatTime = (seconds: number) => `${String(Math.floor(seconds / 60)).padStart(2, '0')}:${String(seconds % 60).padStart(2, '0')}`

export default function TypingLibraryPage() {
  const [selectedBookId, setSelectedBookId] = useState<string | null>(null)
  const [chapterIndex, setChapterIndex] = useState(0)
  const [search, setSearch] = useState('')
  const [genre, setGenre] = useState('All')
  const [duration, setDuration] = useState(5)
  const [lineIndex, setLineIndex] = useState(0)
  const [typed, setTyped] = useState('')
  const [correctCharacters, setCorrectCharacters] = useState(0)
  const [errors, setErrors] = useState(0)
  const [keystrokes, setKeystrokes] = useState(0)
  const [elapsedSeconds, setElapsedSeconds] = useState(0)
  const [sessionStarted, setSessionStarted] = useState(false)
  const [finished, setFinished] = useState(false)
  const [savedProgress, setSavedProgress] = useState<ProgressMap>(() => readStored(PROGRESS_KEY, {}))
  const [history, setHistory] = useState<HistoryEntry[]>(() => readStored(HISTORY_KEY, []))
  const [showHistory, setShowHistory] = useState(false)

  const selectedBook = BOOKS.find(book => book.id === selectedBookId) ?? null
  const chapter = selectedBook?.chapters[chapterIndex] ?? null
  const lines = useMemo(() => chapter ? splitTypingLines(chapter.text, 92) : [], [chapter])
  const currentLine = lines[lineIndex] ?? ''
  const accuracy = keystrokes ? Math.round((correctCharacters / keystrokes) * 100) : 100
  const wpm = calculateTypingWpm(correctCharacters, elapsedSeconds)
  const remaining = Math.max(0, duration * 60 - elapsedSeconds)
  const filteredBooks = BOOKS.filter(book => {
    const matchesGenre = genre === 'All' || book.genre === genre
    const query = search.trim().toLowerCase()
    return matchesGenre && (!query || `${book.title} ${book.author} ${book.genre}`.toLowerCase().includes(query))
  })
  const progressKey = selectedBook && chapter ? `${selectedBook.id}:${chapterIndex}` : ''

  useEffect(() => {
    if (!sessionStarted || finished) return
    const timer = window.setInterval(() => setElapsedSeconds(value => value + 1), 1000)
    return () => window.clearInterval(timer)
  }, [sessionStarted, finished])

  useEffect(() => {
    if (sessionStarted && !finished && elapsedSeconds >= duration * 60) finishSession(false)
    // finishSession is intentionally called only when the active duration is reached.
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [elapsedSeconds, duration, sessionStarted, finished])

  useEffect(() => {
    localStorage.setItem(PROGRESS_KEY, JSON.stringify(savedProgress))
  }, [savedProgress])

  useEffect(() => {
    localStorage.setItem(HISTORY_KEY, JSON.stringify(history.slice(0, 30)))
  }, [history])

  function resetSession(nextLine = 0) {
    setLineIndex(nextLine)
    setTyped('')
    setCorrectCharacters(0)
    setErrors(0)
    setKeystrokes(0)
    setElapsedSeconds(0)
    setSessionStarted(false)
    setFinished(false)
  }

  function openBook(book: Book) {
    const key = `${book.id}:0`
    setSelectedBookId(book.id)
    setChapterIndex(0)
    resetSession(savedProgress[key] ?? 0)
    setShowHistory(false)
  }

  function openChapter(index: number) {
    if (!selectedBook) return
    setChapterIndex(index)
    resetSession(savedProgress[`${selectedBook.id}:${index}`] ?? 0)
  }

  function finishSession(completed: boolean, metrics?: { correctCharacters: number; errors: number; keystrokes: number }) {
    if (finished || !selectedBook || !chapter) return
    setFinished(true)
    setSessionStarted(false)
    const finalCorrect = metrics?.correctCharacters ?? correctCharacters
    const finalErrors = metrics?.errors ?? errors
    const finalKeystrokes = metrics?.keystrokes ?? keystrokes
    const finalAccuracy = finalKeystrokes ? Math.round((finalCorrect / finalKeystrokes) * 100) : 100
    const entry: HistoryEntry = {
      bookTitle: selectedBook.title,
      chapterTitle: chapter.title,
      wpm: calculateTypingWpm(finalCorrect, Math.max(elapsedSeconds, 1)),
      accuracy: finalAccuracy,
      errors: finalErrors,
      completedAt: new Date().toISOString(),
    }
    if (completed) {
      setSavedProgress(current => ({ ...current, [progressKey]: 0 }))
    } else {
      setSavedProgress(current => ({ ...current, [progressKey]: lineIndex }))
    }
    setHistory(current => [entry, ...current].slice(0, 30))
  }

  function handleTyping(value: string) {
    if (!currentLine || finished) return
    const nextValue = value.slice(0, currentLine.length)
    let finalMetrics = { correctCharacters, errors, keystrokes }
    if (nextValue.length > typed.length) {
      const added = nextValue.slice(typed.length)
      const result = evaluateTypingLine(currentLine.slice(typed.length), added)
      const nextKeystrokes = keystrokes + added.length
      const nextCorrect = correctCharacters + result.correctCharacters
      const nextErrors = errors + result.errors
      finalMetrics = { correctCharacters: nextCorrect, errors: nextErrors, keystrokes: nextKeystrokes }
      setKeystrokes(nextKeystrokes)
      setCorrectCharacters(nextCorrect)
      setErrors(nextErrors)
      setSessionStarted(true)
    }
    if (nextValue.length >= currentLine.length) {
      const nextIndex = lineIndex + 1
      setTyped('')
      if (nextIndex >= lines.length) {
        setLineIndex(lines.length)
        setSavedProgress(current => ({ ...current, [progressKey]: 0 }))
        window.setTimeout(() => finishSession(true, finalMetrics), 0)
      } else {
        setLineIndex(nextIndex)
        setSavedProgress(current => ({ ...current, [progressKey]: nextIndex }))
      }
      return
    }
    setTyped(nextValue)
  }

  function continueNextChapter() {
    if (!selectedBook) return
    if (chapterIndex + 1 < selectedBook.chapters.length) {
      openChapter(chapterIndex + 1)
    } else {
      setSelectedBookId(null)
      resetSession()
    }
  }

  return (
    <div className="typing-library page-stack">
      {!selectedBook ? (
        <>
          <section className="typing-library-hero">
            <div className="typing-hero-copy">
              <div className="typing-eyebrow"><Sparkles size={14}/> THE CODIVARA READING ROOM</div>
              <h2>Find a story.<br/><span>Find your rhythm.</span></h2>
              <p>Explore timeless books, read one line at a time, and build typing accuracy with every chapter.</p>
              <div className="typing-hero-points"><span><BookOpen size={14}/> Curated classics</span><span><Keyboard size={14}/> Live typing feedback</span><span><Trophy size={14}/> Personal records</span></div>
            </div>
            <div className="typing-hero-art" aria-hidden="true"><div className="typing-orbit orbit-a"/><div className="typing-orbit orbit-b"/><div className="typing-hero-book"><BookOpen size={43}/><b>READ<br/>TYPE<br/>GROW</b></div><span className="typing-float float-a">01 / READ</span><span className="typing-float float-b">02 / TYPE</span></div>
          </section>

          <section className="typing-library-stats">
            <div><span>LIBRARY COLLECTION</span><b>{BOOKS.length} classics</b></div>
            <div><span>CHAPTERS TO EXPLORE</span><b>{BOOKS.reduce((total, book) => total + book.chapters.length, 0)} chapters</b></div>
            <div><span>YOUR COMPLETED SESSIONS</span><b>{history.length} sessions</b></div>
          </section>

          <div className="typing-section-heading">
            <div><div className="typing-eyebrow">CURATED FOR YOUR NEXT SESSION</div><h3>Explore the library</h3><p>Choose a book to open its chapters and begin typing.</p></div>
            <button className="typing-text-button" onClick={() => setShowHistory(value => !value)}><Trophy size={15}/>{showHistory ? 'Browse books' : 'Your history'}</button>
          </div>

          {showHistory ? (
            <section className="typing-history-panel">
              <div className="typing-panel-heading"><div><h3>Your recent sessions</h3><p>Your practice history is stored on this device.</p></div><BookMarked size={20}/></div>
              {history.length ? history.map((entry, index) => <div className="typing-history-row" key={`${entry.completedAt}-${index}`}><div><b>{entry.bookTitle}</b><span>{entry.chapterTitle} · {new Date(entry.completedAt).toLocaleDateString()}</span></div><strong>{entry.wpm} WPM</strong><span>{entry.accuracy}% accuracy</span></div>) : <div className="typing-empty">Your completed typing sessions will appear here.</div>}
            </section>
          ) : (
            <>
              <div className="typing-library-toolbar">
                <label className="typing-search"><Search size={17}/><input value={search} onChange={event => setSearch(event.target.value)} placeholder="Search books, authors or genres..."/></label>
                <label className="typing-filter"><span className="sr-only">Filter by genre</span><select value={genre} onChange={event => setGenre(event.target.value)}>{['All', ...Array.from(new Set(BOOKS.map(book => book.genre)))].map(item => <option key={item}>{item}</option>)}</select><ChevronDown size={15}/></label>
              </div>
              <div className="typing-book-grid">
                {filteredBooks.map(book => {
                  const saved = Object.entries(savedProgress).filter(([key, value]) => key.startsWith(`${book.id}:`) && value > 0).length
                  return <article className="typing-book-card" key={book.id}>
                    <button className={`typing-book-cover ${book.coverAccent}`} onClick={() => openBook(book)} aria-label={`Open ${book.title}`}>
                      <span className="typing-cover-mark"><BookOpen size={25}/></span><b>{book.cover}</b><small>{book.author.toUpperCase()}</small><span className="typing-cover-rule"/>
                    </button>
                    <div className="typing-book-info"><div className="typing-book-meta"><span>{book.genre}</span><span className={`typing-level ${book.level.toLowerCase()}`}>{book.level}</span></div><h3>{book.title}</h3><p className="typing-book-author">by {book.author}</p><p className="typing-book-description">{book.description}</p><div className="typing-book-footer"><span>{book.chapters.length} chapters{saved ? ` · ${saved} in progress` : ''}</span><button onClick={() => openBook(book)}>Read & type <ArrowRight size={14}/></button></div></div>
                  </article>
                })}
                {!filteredBooks.length && <div className="typing-empty">No books match that search. Try another title or genre.</div>}
              </div>
            </>
          )}
          <div className="typing-library-note"><Bookmark size={16}/><span>Your reading position and session history are saved locally in this browser. No account data or backend changes are required.</span></div>
        </>
      ) : (
        <>
          <div className="typing-reader-topbar">
            <button className="typing-back-button" onClick={() => { setSelectedBookId(null); resetSession() }}><ArrowLeft size={16}/> Back to library</button>
            <div className="typing-reader-breadcrumb"><Library size={14}/> Library <ChevronRight size={13}/> {selectedBook.title}</div>
            <span className="typing-theme-note"><Sun size={13}/><MoonStar size={13}/> Follows app theme</span>
          </div>
          <section className="typing-reader-heading">
            <div><div className="typing-eyebrow">NOW READING · {selectedBook.author.toUpperCase()}</div><h2>{selectedBook.title}</h2><p>{selectedBook.description}</p></div>
            <div className="typing-chapter-select"><label htmlFor="typing-chapter">CHAPTER</label><select id="typing-chapter" value={chapterIndex} onChange={event => openChapter(Number(event.target.value))}>{selectedBook.chapters.map((item, index) => <option key={item.title} value={index}>{String(index + 1).padStart(2, '0')} · {item.title}</option>)}</select></div>
          </section>

          <section className="typing-session-toolbar">
            <div className="typing-session-stats"><div><span>WPM</span><b>{sessionStarted ? wpm : '—'}</b></div><div><span>ACCURACY</span><b className="typing-stat-green">{sessionStarted ? `${accuracy}%` : '—'}</b></div><div><span>ERRORS</span><b className="typing-stat-red">{errors}</b></div><div><span>TIME LEFT</span><b>{formatTime(remaining)}</b></div></div>
            <div className="typing-duration"><span>SESSION</span>{[1, 2, 5, 10].map(value => <button key={value} className={duration === value ? 'active' : ''} disabled={sessionStarted || finished} onClick={() => setDuration(value)}>{value}m</button>)}</div>
          </section>

          <section className="typing-practice-card">
            <div className="typing-practice-card-heading"><div><div className="typing-eyebrow">CHAPTER {String(chapterIndex + 1).padStart(2, '0')} · PASSAGE {Math.min(lineIndex + 1, lines.length)} OF {lines.length}</div><h3>{chapter?.title}</h3></div><span className="typing-level beginner">{selectedBook.level}</span></div>
            <div className="typing-reading-progress"><span style={{ width: `${lines.length ? (Math.min(lineIndex, lines.length) / lines.length) * 100 : 0}%` }}/></div>
            {finished ? (
              <div className="typing-completion">
                <div className="typing-completion-icon"><Trophy size={28}/></div><div className="typing-eyebrow">SESSION COMPLETE</div><h3>{lineIndex >= lines.length ? 'Beautifully done.' : 'Time is up.'}</h3><p>{lineIndex >= lines.length ? 'You completed this chapter. Your next chapter is ready when you are.' : 'Your time is up. Your progress has been saved so you can continue later.'}</p>
                <div className="typing-result-grid"><div><b>{wpm}</b><span>WPM</span></div><div><b>{accuracy}%</b><span>ACCURACY</span></div><div><b>{errors}</b><span>ERRORS</span></div><div><b>{formatTime(elapsedSeconds)}</b><span>TIME</span></div></div>
                <div className="typing-completion-actions"><button className="typing-secondary-button" onClick={() => resetSession(lineIndex >= lines.length ? 0 : lineIndex)}><RotateCcw size={15}/> Try again</button><button className="typing-primary-button" onClick={continueNextChapter}>{chapterIndex + 1 < selectedBook.chapters.length ? 'Next chapter' : 'Back to library'} <ArrowRight size={15}/></button></div>
              </div>
            ) : (
              <>
                <div className="typing-passage-label"><BookOpen size={15}/> READ THIS LINE</div>
                <div className="typing-passage" aria-label="Passage to type">
                  {currentLine.split('').map((character, index) => {
                    const typedCharacter = typed[index]
                    const status = typedCharacter === undefined ? 'pending' : typedCharacter === character ? 'correct' : 'incorrect'
                    return <span className={`typing-character ${status}`} key={`${lineIndex}-${index}`}>{character === ' ' ? '\u00a0' : character}</span>
                  })}
                </div>
                <div className="typing-line-hint"><span><Check size={13}/> Correct characters turn green</span><span><X size={13}/> Mistakes turn red</span><span>Next line advances automatically</span></div>
                <label className="typing-input-label" htmlFor="typing-entry">YOUR TYPING AREA <span>{typed.length} / {currentLine.length} characters</span></label>
                <textarea id="typing-entry" className="typing-entry" value={typed} onChange={event => handleTyping(event.target.value)} onPaste={event => { event.preventDefault(); handleTyping(event.clipboardData.getData('text')) }} placeholder="Start typing the line above..." autoCapitalize="off" autoCorrect="off" spellCheck={false} autoFocus/>
                <div className="typing-line-footer"><span>{sessionStarted ? 'Keep going — you are doing great.' : 'The timer starts when you type your first character.'}</span><button onClick={() => resetSession(savedProgress[progressKey] ?? 0)}><RotateCcw size={13}/> Restart line</button></div>
              </>
            )}
          </section>

          <section className="typing-chapter-footer"><div><span>CHAPTER PROGRESS</span><b>{Math.round((Math.min(lineIndex, lines.length) / Math.max(lines.length, 1)) * 100)}%</b></div><div className="typing-chapter-track"><span style={{ width: `${(Math.min(lineIndex, lines.length) / Math.max(lines.length, 1)) * 100}%` }}/></div><div className="typing-chapter-footnote"><span>{Math.min(lineIndex, lines.length)} of {lines.length} lines completed</span><span>Progress saves automatically</span></div></section>
        </>
      )}
    </div>
  )
}
