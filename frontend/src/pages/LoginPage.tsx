import { useState } from 'react'
import type { FormEvent } from 'react'
import { ArrowRight, BookOpen, Eye, EyeOff, ShieldCheck, Sparkles } from 'lucide-react'
import { Link, useLocation, useNavigate } from 'react-router-dom'
import { useAuth } from '../context/AuthContext'

export default function LoginPage() {
  const { login } = useAuth()
  const navigate = useNavigate()
  const location = useLocation()
  const [email, setEmail] = useState('')
  const [password, setPassword] = useState('')
  const [showPassword, setShowPassword] = useState(false)
  const [busy, setBusy] = useState(false)
  const [error, setError] = useState('')
  const requestedFrom = (location.state as { from?: string } | null)?.from
  const from = requestedFrom?.startsWith('/') && !requestedFrom.startsWith('//') && !requestedFrom.includes('\\')
    ? requestedFrom
    : '/'
  const submit = async (event: FormEvent) => {
    event.preventDefault(); setBusy(true); setError('')
    try { await login(email.trim(), password); navigate(from, { replace: true }) }
    catch (reason) { setError((reason as Error).message) }
    finally { setBusy(false) }
  }
  return <main className="auth-screen">
    <section className="auth-story"><Link to="/login" className="auth-brand"><span className="brand-mark"><BookOpen size={20}/></span><b>Code<span>divara</span></b></Link>
      <div className="auth-story-copy"><div className="welcome-kicker"><Sparkles size={14}/> YOUR ENGINEERING JOURNEY</div><h1>Learn the system.<br/><span>Own the interview.</span></h1><p>A source-led space to understand programming, learn through practical examples, prepare for interviews and track your progress.</p>
        <div className="auth-benefits"><div><ShieldCheck size={17}/><span><b>Structured knowledge</b><small>From language fundamentals to advanced engineering.</small></span></div><div><BookOpen size={17}/><span><b>Practice with purpose</b><small>Language references, tutorials, coding practice and interview preparation.</small></span></div></div>
      </div><div className="auth-story-foot">LEARN DEEPLY · EXPLAIN CLEARLY · BUILD CONFIDENCE</div>
    </section>
    <section className="auth-form-side"><div className="auth-form-wrap"><div className="auth-mobile-brand"><span className="brand-mark"><BookOpen size={19}/></span><b>Code<span>divara</span></b></div><div className="auth-form-heading"><div className="section-eyebrow">WELCOME BACK</div><h2>Sign in to your workspace</h2><p>Pick up where your learning left off.</p></div>
      {error && <div className="error-banner">{error}</div>}
      <form className="auth-form" onSubmit={submit}><label className="field"><span>Email address</span><input type="email" autoComplete="email" value={email} onChange={e=>setEmail(e.target.value)} placeholder="you@example.com" required/></label><label className="field"><span>Password</span><div className="password-wrap"><input type={showPassword?'text':'password'} autoComplete="current-password" value={password} onChange={e=>setPassword(e.target.value)} placeholder="Enter your password" required/><button type="button" className="password-toggle" onClick={()=>setShowPassword(v=>!v)} aria-label={showPassword?'Hide password':'Show password'}>{showPassword?<EyeOff size={17}/>:<Eye size={17}/>}</button></div></label><button className="button button-primary button-wide auth-submit" disabled={busy}>{busy?'Signing in…':'Sign in'} <ArrowRight size={16}/></button></form>
      <div className="auth-switch">New to Codivara? <Link to="/register">Create an account</Link></div><div className="auth-secure-note"><ShieldCheck size={15}/> Your learning progress is saved to your account.</div>
    </div></section>
  </main>
}
