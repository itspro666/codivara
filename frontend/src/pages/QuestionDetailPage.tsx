import { useEffect, useRef, useState } from 'react'
import { ArrowLeft, Bookmark, BookmarkCheck, Check, CheckCircle2, ChevronRight, Code2, Copy, ExternalLink, Lightbulb, RotateCcw, Sparkles } from 'lucide-react'
import { Link, useParams } from 'react-router-dom'
import { del, get, post, put } from '../lib/api'
import type { Question } from '../lib/api'
import { ErrorBanner, LoadingState } from '../components/Ui'

function isSafeExternalUrl(value?: string){if(!value)return false;try{const url=new URL(value);return url.protocol==='https:'||url.protocol==='http:'}catch{return false}}

export default function QuestionDetailPage(){
  const {id}=useParams();const requestVersion=useRef(0);const copyTimer=useRef<number|null>(null);const [question,setQuestion]=useState<Question|null>(null);const [bookmarked,setBookmarked]=useState(false);const [status,setStatus]=useState('');const [loading,setLoading]=useState(true);const [error,setError]=useState('');const [copied,setCopied]=useState(false);const [saving,setSaving]=useState(false)
  useEffect(()=>{
    let active=true
    ++requestVersion.current
    setLoading(true);setError('');setQuestion(null);setSaving(false);setCopied(false)
    Promise.all([get<Question>(`/questions/${id}`),get<Question[]>('/learning/bookmarks'),get<{status:string|null}>(`/learning/progress/${id}`)])
      .then(([q,b,p])=>{if(!active)return;setQuestion(q);setBookmarked(b.some(x=>x.id===q.id));setStatus(p.status||q.progressStatus||'')})
      .catch(e=>{if(active)setError(e.message)})
      .finally(()=>{if(active)setLoading(false)})
    return()=>{
      active=false
      requestVersion.current++
      if(copyTimer.current!==null){window.clearTimeout(copyTimer.current);copyTimer.current=null}
    }
  },[id])
  const updateStatus=async(value:string)=>{if(!question||saving)return;const version=requestVersion.current;const questionId=question.id;setSaving(true);setError('');try{await put(`/learning/progress/${questionId}`,{status:value});if(requestVersion.current===version)setStatus(value)}catch(e){if(requestVersion.current===version)setError((e as Error).message)}finally{if(requestVersion.current===version)setSaving(false)}}
  const toggleBookmark=async()=>{if(!question||saving)return;const version=requestVersion.current;const questionId=question.id;setSaving(true);setError('');try{if(bookmarked){await del(`/learning/bookmarks/${questionId}`);if(requestVersion.current===version)setBookmarked(false)}else{await post(`/learning/bookmarks/${questionId}`);if(requestVersion.current===version)setBookmarked(true)}}catch(e){if(requestVersion.current===version)setError((e as Error).message)}finally{if(requestVersion.current===version)setSaving(false)}}
  const copyCode=async()=>{
    if(!question?.codeExample)return
    const version=requestVersion.current
    try{
      await navigator.clipboard.writeText(question.codeExample)
      if(requestVersion.current!==version)return
      setCopied(true)
      if(copyTimer.current!==null)window.clearTimeout(copyTimer.current)
      copyTimer.current=window.setTimeout(()=>{
        if(requestVersion.current===version)setCopied(false)
        copyTimer.current=null
      },1500)
    }catch{
      if(requestVersion.current===version)setError('Clipboard access is unavailable in this browser. Select and copy the code manually.')
    }
  }
  if(loading)return <LoadingState label="Opening the concept…"/>
  if(!question)return <div className="page-stack">{error&&<ErrorBanner message={error}/>}<Link to="/questions" className="text-link"><ArrowLeft size={15}/> Back to questions</Link><h2>Question unavailable</h2></div>
  return <div className="page-stack detail-page">
    <div className="detail-breadcrumb"><Link to="/questions"><ArrowLeft size={15}/> Question bank</Link><ChevronRight size={14}/><span>{question.technologyName}</span><ChevronRight size={14}/><span>{question.topicTitle}</span></div>
    {error&&<ErrorBanner message={error}/>}
    <div className="detail-layout"><article className="detail-main"><div className="detail-question-head"><div className="detail-badges"><span className={`difficulty ${question.difficulty.toLowerCase()}`}>{question.difficulty.toLowerCase()}</span><span className="subtle-badge">{question.experienceLevel.toLowerCase().replace('_',' ')}</span><span className="subtle-badge">{question.languageName}</span></div><button className={`save-question ${bookmarked?'saved':''}`} onClick={toggleBookmark} disabled={saving}>{bookmarked?<BookmarkCheck size={16}/>:<Bookmark size={16}/>} {bookmarked?'Saved':'Save question'}</button></div><h2 className="detail-title">{question.title}</h2><p className="detail-short-answer">{question.shortAnswer}</p>
      <section className="answer-section"><div className="answer-section-head"><div className="answer-icon"><Lightbulb size={17}/></div><div><span className="section-eyebrow">THE CONCEPT</span><h3>Detailed explanation</h3></div></div><div className="prose-text">{question.detailedAnswer.split('\n').map((line,i)=><p key={i}>{line}</p>)}</div></section>
      {question.codeExample&&<section className="answer-section"><div className="answer-section-head"><div className="answer-icon code"><Code2 size={17}/></div><div><span className="section-eyebrow">SEE IT IN CODE</span><h3>Implementation example</h3></div><button className="copy-code" onClick={copyCode}>{copied?<Check size={14}/>:<Copy size={14}/>} {copied?'Copied':'Copy code'}</button></div><div className="code-window"><div className="code-window-top"><div className="window-dots"><i/><i/><i/></div><span>{question.codeLanguage||'Code'} · Example</span><span className="code-readonly">READ ONLY</span></div><pre><code>{question.codeExample}</code></pre></div></section>}
      {question.realWorldExample&&<section className="answer-section insight-card"><div className="answer-icon green"><Sparkles size={17}/></div><div><span className="section-eyebrow">REAL-WORLD APPLICATION</span><p>{question.realWorldExample}</p></div></section>}
      {question.commonMistakes&&<section className="answer-section"><div className="answer-section-head"><div className="answer-icon amber"><RotateCcw size={17}/></div><div><span className="section-eyebrow">WATCH OUT</span><h3>Common mistakes</h3></div></div><p className="plain-detail-text">{question.commonMistakes}</p></section>}
      {question.followUpQuestions&&<section className="answer-section followup-card"><span className="section-eyebrow">GO ONE LEVEL DEEPER</span><h3>Potential follow-up questions</h3><p>{question.followUpQuestions}</p></section>}
      {question.officialResources&&<section className="answer-section resource-row"><span><ExternalLink size={15}/> Official learning resource</span>{isSafeExternalUrl(question.officialResources)?<a href={question.officialResources} target="_blank" rel="noopener noreferrer">Open documentation <ArrowLeft className="external-arrow" size={14}/></a>:<span className="resource-invalid">A valid HTTP(S) documentation link was not provided.</span>}</section>}
      <div className="detail-bottom-nav"><Link to={`/questions?topicId=${question.topicId}`} className="button button-secondary"><ArrowLeft size={15}/> More from this topic</Link><Link to="/practice" className="button button-primary">Practice a quiz <ChevronRight size={15}/></Link></div>
    </article>
    <aside className="detail-sidebar"><div className="panel status-panel"><div className="section-eyebrow">YOUR LEARNING STATUS</div><h3>How well do you know this?</h3><p>Update your progress as you learn. Your revision queue adapts to your status.</p><div className="status-options"><button onClick={()=>updateStatus('LEARNING')} className={status==='LEARNING'?'chosen':''} disabled={saving}><span className="status-dot learning-dot"/><div><b>Still learning</b><small>Come back soon</small></div>{status==='LEARNING'&&<CheckCircle2 size={16}/>}</button><button onClick={()=>updateStatus('REVIEW')} className={status==='REVIEW'?'chosen':''} disabled={saving}><span className="status-dot review-dot"/><div><b>Needs revision</b><small>Revisit this concept</small></div>{status==='REVIEW'&&<CheckCircle2 size={16}/>}</button><button onClick={()=>updateStatus('GOT_IT')} className={status==='GOT_IT'?'chosen':''} disabled={saving}><span className="status-dot mastered-dot"/><div><b>I've got it</b><small>Schedule spaced recall</small></div>{status==='GOT_IT'&&<CheckCircle2 size={16}/>}</button></div><div className="status-note"><Sparkles size={14}/> Marking a concept as understood schedules it for a future review.</div></div><div className="panel detail-info-panel"><div className="section-eyebrow">CONCEPT DETAILS</div><div className="info-line"><span>Technology</span><b>{question.technologyName}</b></div><div className="info-line"><span>Topic</span><b>{question.topicTitle}</b></div><div className="info-line"><span>Difficulty</span><b>{question.difficulty}</b></div><div className="info-line"><span>Experience</span><b>{question.experienceLevel}</b></div>{question.tags&&<div className="tag-list">{question.tags.split(',').map(tag=><span key={tag}>#{tag.trim()}</span>)}</div>}</div></aside></div>
  </div>
}
