import { useEffect, useState } from 'react'
import type { CSSProperties } from 'react'
import { ArrowRight, ArrowUpRight, BookOpen, BrainCircuit, CheckCircle2, Clock3, Flame, Layers3, Sparkles, Target, Trophy, Zap } from 'lucide-react'
import { Link } from 'react-router-dom'
import { get } from '../lib/api'
import type { DashboardSummary, Language, LearningRecommendation, Page, Question, Technology } from '../lib/api'
import { PageHeading, QuestionCard, StatCard, LoadingState, ErrorBanner } from '../components/Ui'
import { useAuth } from '../context/AuthContext'

export default function DashboardPage() {
  const { user } = useAuth()
  const [summary,setSummary]=useState<DashboardSummary|null>(null)
  const [questions,setQuestions]=useState<Question[]>([])
  const [languages,setLanguages]=useState<Language[]>([])
  const [technologies,setTechnologies]=useState<Technology[]>([])
  const [recommendations,setRecommendations]=useState<LearningRecommendation[]>([])
  const [error,setError]=useState(''); const [loading,setLoading]=useState(true)
  useEffect(()=>{let active=true;get<LearningRecommendation[]>('/learning/recommendations?limit=3').then(data=>{if(active)setRecommendations(data)}).catch(()=>{});return()=>{active=false}},[])
  useEffect(()=>{
    let active=true
    const requests=[
      get<DashboardSummary>('/learning/dashboard'),
      get<Page<Question>>('/questions?size=4'),
      get<Language[]>('/catalog/languages'),
      get<Technology[]>('/catalog/technologies'),
    ] as const
    Promise.allSettled(requests).then(results=>{
      if(!active)return
      const failures:string[]=[]
      const read=<T,>(index:number,label:string):T|null=>{
        const result=results[index]
        if(result.status==='fulfilled')return result.value as T
        failures.push(label)
        return null
      }
      const s=read<DashboardSummary>(0,'learning summary')
      const q=read<Page<Question>>(1,'recent questions')
      const l=read<Language[]>(2,'languages')
      const t=read<Technology[]>(3,'technologies')
      if(s)setSummary(s)
      if(q)setQuestions(q.content)
      if(l)setLanguages(l)
      if(t)setTechnologies(t)
      if(failures.length)setError(`Some dashboard data could not be loaded: ${failures.join(', ')}. Available sections are still shown.`)
    }).finally(()=>{if(active)setLoading(false)})
    return()=>{active=false}
  },[])
  if(loading)return <LoadingState/>
  return <div className="page-stack">
    {error&&<ErrorBanner message={error}/>}
    <section className="welcome-banner"><div className="welcome-copy"><div className="welcome-kicker"><Sparkles size={14}/> YOUR NEXT INTERVIEW STARTS HERE</div><h2>Build knowledge that<br/><span>stands up in interviews.</span></h2><p>Good engineering is more than remembering answers. Learn the reasoning, practice the trade-offs, and get comfortable explaining your decisions.</p><div className="welcome-actions"><Link to="/library" className="button button-light">Explore knowledge <ArrowRight size={16}/></Link><Link to="/practice" className="button button-glass">Start a practice round</Link></div></div><div className="welcome-art"><div className="orbit orbit-one"/><div className="orbit orbit-two"/><div className="hero-orb"><BrainCircuit size={57}/></div><div className="floating-tag tag-top"><Zap size={14}/> Learn with intent</div><div className="floating-tag tag-bottom"><Target size={14}/> Practice. Recall. Repeat.</div><div className="hero-spark s1">✦</div><div className="hero-spark s2">✧</div></div></section>
    <PageHeading eyebrow="YOUR PROGRESS" title={`Welcome back, ${user?.displayName?.split(' ')[0] || 'Developer'}`} description="A quick look at your preparation momentum and what to work on next." actions={<><Link to="/study-plan" className="text-link">Study plan <ArrowRight size={15}/></Link><Link to="/projects" className="text-link">Projects <ArrowRight size={15}/></Link><Link to="/interview-journal" className="text-link">Interview journal <ArrowRight size={15}/></Link><Link to="/interview-readiness" className="text-link">Readiness <ArrowRight size={15}/></Link><Link to="/revision" className="text-link">Open revision queue <ArrowRight size={15}/></Link></>}/>
    <div className="stats-grid">
      <StatCard label="Knowledge library" value={summary?.totalQuestions??0} note="Curated interview questions" icon={<BookOpen size={19}/>} tone="violet"/>
      <StatCard label="Concepts mastered" value={summary?.completedQuestions??0} note="Marked as understood" icon={<CheckCircle2 size={19}/>} tone="green"/>
      <StatCard label="Due for revision" value={summary?.needsReview??0} note="Keep your recall sharp" icon={<Clock3 size={19}/>} tone="amber"/>
      <StatCard label="Quiz average" value={`${Math.round(summary?.averageQuizScore??0)}%`} note={`${summary?.quizAttempts??0} practice attempts`} icon={<Trophy size={19}/>} tone="blue"/>
    </div>
    {recommendations.length>0&&<section className="dashboard-recommendations"><div className="panel-heading"><div><div className="section-eyebrow">YOUR PERSONAL LEARNING PATH</div><h3>Recommended next steps</h3></div><Link to="/recommendations" className="icon-link">View all <ArrowUpRight size={15}/></Link></div><div className="recommendation-preview-grid">{recommendations.map((item,i)=><Link to={item.focus==='REVIEW_DUE'?`/revision?topicId=${item.topicId}`:item.focus==='NEEDS_PRACTICE'||item.focus==='BUILD_CONFIDENCE'?`/practice?topicId=${item.topicId}`:`/questions?topicId=${item.topicId}`} className="recommendation-preview" key={item.topicId}><span className={`recommendation-preview-icon focus-${item.focus.toLowerCase()}`}>{i===0?<Target size={17}/>:<Sparkles size={17}/>}</span><span className="recommendation-preview-copy"><small>{item.technologyName} · {item.focus.replaceAll('_',' ')}</small><b>{item.topicTitle}</b><em>{item.headline}</em></span><ArrowUpRight size={16}/></Link>)}</div></section>}
    <div className="dashboard-grid">
      <section className="panel recent-panel"><div className="panel-heading"><div><div className="section-eyebrow">PICK UP WHERE YOU LEFT OFF</div><h3>Explore the knowledge base</h3></div><Link to="/library" className="icon-link">View all <ArrowUpRight size={15}/></Link></div><div className="tech-strip">{technologies.slice(0,6).map((tech,i)=><Link to={`/questions?technologyId=${tech.id}`} className={`tech-chip chip-${i%5}`} key={tech.id}><span>{tech.name.slice(0,1)}</span>{tech.name}</Link>)}</div><div className="panel-heading questions-heading"><div><div className="section-eyebrow">FRESH KNOWLEDGE</div><h3>Recently added questions</h3></div><Link to="/questions" className="icon-link">Question bank <ArrowUpRight size={15}/></Link></div><div className="question-grid">{questions.slice(0,4).map(q=><QuestionCard key={q.id} question={q} compact/>)}</div></section>
      <aside className="right-column"><section className="panel progress-panel"><div className="section-eyebrow">YOUR LEARNING PULSE</div><h3>Every concept counts.</h3><p>Build a consistent habit. Mark concepts as understood and revisit the ones that need another pass.</p><div className="progress-ring-wrap"><div className="progress-ring" style={{'--progress':`${summary&&summary.totalQuestions?Math.min(100,Math.round(summary.completedQuestions/summary.totalQuestions*100)):0}%`} as CSSProperties}><div><strong>{summary&&summary.totalQuestions?Math.round(summary.completedQuestions/summary.totalQuestions*100):0}%</strong><small>mastered</small></div></div></div><div className="pulse-line"><span><CheckCircle2 size={14}/> Mastered concepts</span><b>{summary?.completedQuestions??0}</b></div><div className="pulse-line"><span><BookmarkIcon/> Saved for later</span><b>{summary?.bookmarkedQuestions??0}</b></div><Link to="/revision" className="button button-primary button-wide">Review due concepts <ArrowRight size={15}/></Link></section><section className="mini-cta"><div className="mini-cta-icon"><Flame size={19}/></div><div><b>Make today count</b><p>One focused 10-question round can sharpen your recall.</p><Link to="/practice">Start practicing <ArrowRight size={13}/></Link></div></section><section className="language-mini"><div className="section-eyebrow">EXPAND YOUR HORIZON</div><div className="language-mini-row"><div><b>{languages.length} language{languages.length===1?'':'s'} available</b><p>Add more languages from Admin Studio.</p></div><Layers3 size={22}/></div></section></aside>
    </div>
  </div>
}
function BookmarkIcon(){return <BookOpen size={14}/>}
