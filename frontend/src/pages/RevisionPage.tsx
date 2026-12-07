import { useCallback, useEffect, useState } from 'react'
import { Link, useSearchParams } from 'react-router-dom'
import { ArrowRight, CalendarClock, ChevronLeft, ChevronRight, RefreshCw, Target } from 'lucide-react'
import { get } from '../lib/api'
import type { Page, Question } from '../lib/api'
import { EmptyState, ErrorBanner, LoadingState, PageHeading, QuestionCard } from '../components/Ui'

export default function RevisionPage(){
  const [searchParams] = useSearchParams()
  const rawTopicId = searchParams.get('topicId') ?? ''
  const topicId = /^[1-9]\\d*$/.test(rawTopicId) ? rawTopicId : ''
  const [result,setResult]=useState<Page<Question>|null>(null)
  const [page,setPage]=useState(0)
  const [loading,setLoading]=useState(true)
  const [error,setError]=useState('')
  const [refreshKey,setRefreshKey]=useState(0)

  const refresh=useCallback(()=>setRefreshKey(value=>value+1),[])
  useEffect(()=>{setPage(0)},[topicId])

  useEffect(()=>{
    let active=true
    setLoading(true)
    setError('')
    const params=new URLSearchParams({page:String(page),size:'20'})
    if(topicId)params.set('topicId',topicId)
    get<Page<Question>>(`/learning/revision-due/page?${params.toString()}`)
      .then(value=>{if(active)setResult(value)})
      .catch(reason=>{if(active)setError(reason instanceof Error?reason.message:'Could not load your revision queue.')})
      .finally(()=>{if(active)setLoading(false)})
    return()=>{active=false}
  },[refreshKey,page,topicId])

  const items=result?.content??[]
  const total=result?.totalElements??0
  const totalPages=result?.totalPages??0
  return <div className="page-stack"><PageHeading eyebrow="SPACED RECALL" title="Revision queue" description={topicId?'Review only the questions due for this recommended topic.':'Bring important concepts back at the right time. A quick review today is easier than relearning everything before an interview.'} actions={<button className="button button-secondary" onClick={refresh} disabled={loading}><RefreshCw size={15}/> {loading?'Refreshing…':'Refresh queue'}</button>}/>{error&&<ErrorBanner message={error}/>}<div className="revision-banner"><div className="revision-icon"><CalendarClock size={23}/></div><div><b>{total} concept{total===1?'':'s'} due for review</b><p>Review the explanation, test your understanding and update the status from the question page.</p></div><Target size={28} className="revision-target"/></div>{loading?<LoadingState label="Checking your revision schedule…"/>:items.length?<><div className="question-grid">{items.map(q=><QuestionCard question={q} key={q.id}/>)}</div>{totalPages>1&&<div className="pagination-controls"><button className="button button-secondary" onClick={()=>setPage(value=>Math.max(0,value-1))} disabled={page===0}><ChevronLeft size={15}/> Previous</button><span>Page {page+1} of {totalPages}</span><button className="button button-secondary" onClick={()=>setPage(value=>Math.min(totalPages-1,value+1))} disabled={page>=totalPages-1}>Next <ChevronRight size={15}/></button></div>}</>:<EmptyState title={topicId?'No due questions in this topic':'Your revision queue is clear'} description={topicId?'This topic currently has no questions due. You can still review its full question set.':"Mark a question as “I have got it” to schedule spaced recall. Anything due will appear here."} action={<Link to={topicId?`/questions?topicId=${topicId}`:'/questions'} className="button button-primary">Explore questions <ArrowRight size={15}/></Link>}/>}</div>
}
