import { useEffect, useRef, useState } from 'react'
import type { FormEvent } from 'react'
import { NavLink, Outlet, useLocation, useNavigate } from 'react-router-dom'
import { Activity, Bookmark, BookOpen, BrainCircuit, Binary, FolderKanban, ClipboardList, ChevronRight, CircleHelp, Command, FileUp, Gauge, Layers3, LogOut, Menu, Moon, Search, ShieldCheck, Sparkles, Sun, Target, X, Code2, GraduationCap, FileQuestion, Keyboard, ArrowLeft } from 'lucide-react'
import { useAuth } from '../context/AuthContext'
import { get } from '../lib/api'

const nav = [
  { label: 'Workspace', items: [
    { to: '/', label: 'Overview', icon: Gauge },
    { to: '/library', label: 'Knowledge library', icon: BookOpen },
    { to: '/questions', label: 'Question bank', icon: CircleHelp },
  ]},
  { label: 'Learn', items: [
    { to: '/dsa', label: 'DSA roadmap', icon: Binary },
    { to: '/languages', label: 'Languages', icon: Code2 },
    { to: '/reference', label: 'Language reference', icon: BookOpen },
    { to: '/tutorials', label: 'Tutorials', icon: GraduationCap },
    { to: '/interviews', label: 'Interview preparation', icon: FileQuestion },
  ]},
  { label: 'Practice', items: [
    { to: '/practice', label: 'Quiz & interview drills', icon: BrainCircuit },
    { to: '/typing-practice', label: 'Typing practice', icon: Keyboard },
    { to: '/playground', label: 'Code playground', icon: Code2 },
    { to: '/revision', label: 'Revision queue', icon: Target },
    { to: '/bookmarks', label: 'Saved questions', icon: Bookmark },
    { to: '/analytics', label: 'Performance', icon: Activity },
    { to: '/study-plan', label: 'Study plan & streaks', icon: Target },
    { to: '/recommendations', label: 'Recommended next', icon: Sparkles },
    { to: '/projects', label: 'Project workspace', icon: FolderKanban },
    { to: '/interview-journal', label: 'Interview journal', icon: ClipboardList },
    { to: '/interview-readiness', label: 'Interview readiness', icon: Gauge },
  ]},
]

type Theme = 'light' | 'dark'
type SearchSuggestion = { title: string; type: string; url: string; languageName?: string }
type SearchSuggestResponse = { suggestions: SearchSuggestion[] }

export default function AppLayout() {
  const { user, logout } = useAuth()
  const [mobileOpen, setMobileOpen] = useState(false)
  const [searchTerm, setSearchTerm] = useState('')
  const [searchSuggestions, setSearchSuggestions] = useState<SearchSuggestion[]>([])
  const [searchFocused, setSearchFocused] = useState(false)
  const [theme, setTheme] = useState<Theme>(() => localStorage.getItem('backendatlas.theme') === 'dark' ? 'dark' : 'light')
  const searchRef = useRef<HTMLInputElement>(null)
  const location = useLocation()
  const navigate = useNavigate()

  const titles: Record<string, string> = {
    '/': 'Overview', '/library': 'Knowledge library', '/questions': 'Question bank',
    '/practice': 'Practice studio', '/typing-practice': 'Typing Practice', '/playground': 'Code playground', '/revision': 'Revision queue', '/bookmarks': 'Saved questions',
    '/analytics': 'Performance analytics', '/study-plan': 'Study plan & streaks', '/recommendations': 'Recommended next', '/projects': 'Project workspace', '/interview-journal': 'Interview journal', '/interview-readiness': 'Interview readiness', '/dsa': 'Data structures & algorithms', '/admin': 'Content administration', '/admin/content': 'Learning content studio', '/languages': 'Programming languages', '/reference': 'Language reference', '/tutorials': 'Practical tutorials', '/interviews': 'Interview preparation',
  }
  const languageQuery = new URLSearchParams(location.search).get('language') || ''
  const languageDetailPath = /^\/(reference|tutorials|interviews)\/\d+$/.test(location.pathname)
  const isLanguageWorkspace = location.pathname.startsWith('/languages/') || Boolean(languageQuery) || languageDetailPath
  const focusedLanguageSlug = location.pathname.startsWith('/languages/') ? location.pathname.split('/')[2] : languageQuery
  const title = location.pathname === '/search' ? 'Search Codivara' : location.pathname.startsWith('/questions/') ? 'Question details' : location.pathname.startsWith('/dsa/') ? 'DSA topic' : location.pathname.startsWith('/languages/') ? 'Language curriculum' : location.pathname.startsWith('/reference/') ? 'Reference article' : location.pathname.startsWith('/tutorials/') ? 'Tutorial' : location.pathname.startsWith('/interviews/') ? 'Interview question' : titles[location.pathname] || 'Codivara'

  useEffect(() => {
    const query = location.pathname === '/search' ? new URLSearchParams(location.search).get('q') ?? '' : ''
    setSearchTerm(query)
  }, [location.pathname, location.search])

  useEffect(() => {
    const query = searchTerm.trim()
    if (!searchFocused || query.length < 2) { setSearchSuggestions([]); return }
    let active = true
    const timer = window.setTimeout(() => {
      const params = new URLSearchParams({ q: query, limit: '8' })
      get<SearchSuggestResponse>(`/search?${params.toString()}`).then(data => { if (active) setSearchSuggestions(data.suggestions || []) }).catch(() => { if (active) setSearchSuggestions([]) })
    }, 220)
    return () => { active = false; window.clearTimeout(timer) }
  }, [searchTerm, searchFocused])

  useEffect(() => {
    document.documentElement.dataset.theme = theme
    localStorage.setItem('backendatlas.theme', theme)
  }, [theme])

  useEffect(() => {
    const onShortcut = (event: KeyboardEvent) => {
      const target = event.target as HTMLElement | null
      const editing = target?.tagName === 'INPUT' || target?.tagName === 'TEXTAREA' || target?.tagName === 'SELECT' || target?.isContentEditable
      if ((event.ctrlKey || event.metaKey) && event.key.toLowerCase() === 'k') {
        event.preventDefault()
        searchRef.current?.focus()
      }
      if (event.key === 'Escape') {
        if (document.activeElement === searchRef.current) searchRef.current?.blur()
        setMobileOpen(false)
      }
      if (event.key === '/' && !editing) {
        event.preventDefault()
        searchRef.current?.focus()
      }
    }
    window.addEventListener('keydown', onShortcut)
    return () => window.removeEventListener('keydown', onShortcut)
  }, [])

  const submitSearch = (event?: FormEvent) => {
    event?.preventDefault()
    const query = searchTerm.trim()
    navigate(query ? `/search?q=${encodeURIComponent(query)}` : '/search')
    setMobileOpen(false)
    setSearchFocused(false)
    setSearchSuggestions([])
    searchRef.current?.blur()
  }

  const Sidebar = () => <>
    <div className="brand-row"><div className="brand-mark"><Command size={21} strokeWidth={2.4}/></div><div><strong>Code<span>divara</span></strong><small>PROGRAMMING KNOWLEDGE</small></div></div>
    <div className="workspace-switch"><div className="workspace-icon"><Layers3 size={16}/></div><div><b>Developer learning hub</b><small>Knowledge · Tutorials · Practice</small></div><ChevronRight size={15} className="muted-icon"/></div>
    <nav className="side-nav" aria-label="Main navigation">
      {nav.map(group => <div className="nav-group" key={group.label}><div className="nav-label">{group.label}</div>{group.items.map(item => <NavLink onClick={()=>setMobileOpen(false)} end={item.to==='/'} className={({isActive})=>`nav-item ${isActive?'active':''}`} to={item.to} key={item.to}><item.icon size={18}/><span>{item.label}</span></NavLink>)}</div>)}
      {user?.role==='ADMIN' && <div className="nav-group"><div className="nav-label">Platform</div><NavLink onClick={()=>setMobileOpen(false)} className={({isActive})=>`nav-item ${isActive?'active':''}`} to="/admin"><ShieldCheck size={18}/><span>Admin studio</span><span className="admin-pill">ADMIN</span></NavLink><NavLink onClick={()=>setMobileOpen(false)} className={({isActive})=>`nav-item ${isActive?'active':''}`} to="/admin/content"><BookOpen size={18}/><span>Learning content CMS</span></NavLink><NavLink onClick={()=>setMobileOpen(false)} className={({isActive})=>`nav-item ${isActive?'active':''}`} to="/admin/curriculum-importer"><FileUp size={18}/><span>Universal PDF importer</span></NavLink></div>}
    </nav>
    <div className="sidebar-bottom"><div className="sidebar-tip"><div className="tip-icon"><Sparkles size={16}/></div><b>Small steps, strong recall.</b><p>Review a few concepts every day to keep your knowledge interview-ready.</p><div className="tip-progress"><span/></div><small>Consistency beats cramming</small></div><div className="side-user"><div className="avatar">{user?.displayName?.slice(0,1).toUpperCase() || 'U'}</div><div className="user-copy"><b>{user?.displayName}</b><small>{user?.role==='ADMIN'?'Administrator':'Learner'}</small></div><button className="icon-button logout-button" title="Sign out" aria-label="Sign out" onClick={logout}><LogOut size={16}/></button></div></div>
  </>

  return <div className={`app-shell ${isLanguageWorkspace ? 'learning-focus-shell' : ''}`}>
    {!isLanguageWorkspace && <aside className="sidebar"><Sidebar/></aside>}
    {mobileOpen && <div className="mobile-overlay" onClick={()=>setMobileOpen(false)}><aside className="sidebar mobile-sidebar" onClick={e=>e.stopPropagation()}><button className="mobile-close icon-button" aria-label="Close menu" onClick={()=>setMobileOpen(false)}><X size={18}/></button><Sidebar/></aside></div>}
    <main className="main-shell">
      <header className={`topbar ${isLanguageWorkspace ? 'learning-focus-topbar' : ''}`}><div className="topbar-left">{isLanguageWorkspace && <button className="learning-exit-button" type="button" onClick={() => navigate(focusedLanguageSlug ? `/languages/${focusedLanguageSlug}` : '/languages')}><ArrowLeft size={17}/> <span>{focusedLanguageSlug ? `Back to ${focusedLanguageSlug}` : 'All languages'}</span></button>}<button className="mobile-menu icon-button" aria-label="Open menu" aria-expanded={mobileOpen} onClick={()=>setMobileOpen(true)}><Menu size={20}/></button><div><div className="eyebrow">YOUR LEARNING SPACE <span className="eyebrow-dot"/></div><h1>{title}</h1></div></div><div className="topbar-right"><div className="global-search-wrap"><form className="global-search" role="search" onClick={()=>searchRef.current?.focus()} onSubmit={submitSearch}><Search size={16}/><input ref={searchRef} role="combobox" aria-autocomplete="list" aria-haspopup="listbox" aria-label="Search all Codivara content" aria-expanded={searchFocused && searchSuggestions.length > 0} aria-controls="global-search-suggestions" value={searchTerm} onFocus={()=>setSearchFocused(true)} onBlur={()=>window.setTimeout(()=>setSearchFocused(false),160)} onChange={e=>setSearchTerm(e.target.value)} onKeyDown={e=>{if(e.key==='Escape'){setSearchFocused(false);setSearchSuggestions([])} if(e.key==='ArrowDown' && searchSuggestions.length){e.preventDefault();document.getElementById('global-search-suggestions')?.querySelector<HTMLButtonElement>('button[role=option]')?.focus()}}} placeholder="Search languages, DSA, tutorials…"/><kbd>Ctrl / ⌘ K</kbd></form><div className="global-search-suggestions" id="global-search-suggestions" role="listbox" aria-label="Search suggestions" hidden={!(searchFocused && searchSuggestions.length > 0)}>{searchSuggestions.map((item,index)=><button type="button" role="option" aria-selected="false" key={`${item.type}-${item.url}-${index}`} onMouseDown={e=>e.preventDefault()} onClick={()=>{navigate(item.url);setSearchFocused(false);setSearchSuggestions([]);setSearchTerm('')}}><span className="suggestion-icon"><Search size={14}/></span><span className="suggestion-copy"><b>{item.title}</b><small>{item.languageName ? `${item.languageName} · ` : ''}{item.type.toLowerCase().replace('_',' ')}</small></span><ChevronRight size={14}/></button>)}<button type="button" className="suggestion-all" onMouseDown={e=>e.preventDefault()} onClick={()=>submitSearch()}>View all results <ChevronRight size={13}/></button></div></div><button className="theme-toggle icon-button" type="button" title={`Switch to ${theme==='light'?'dark':'light'} mode`} aria-label={`Switch to ${theme==='light'?'dark':'light'} mode`} onClick={()=>setTheme(v=>v==='light'?'dark':'light')}>{theme==='light'?<Moon size={18}/>:<Sun size={18}/>}</button><div className="topbar-divider"/><div className="top-user"><div className="avatar avatar-small">{user?.displayName?.slice(0,1).toUpperCase()}</div><div><b>{user?.displayName}</b><small>Personal account</small></div></div></div></header>
      <div className="page-content"><Outlet/></div>
      <footer className="app-footer"><span>Codivara <i>·</i> The Universe of Programming Knowledge.</span><span>Learn. Practice. Build. Master. <Sparkles size={13}/></span></footer>
    </main>
  </div>
}
