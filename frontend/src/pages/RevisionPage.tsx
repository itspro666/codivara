import { useCallback, useEffect, useState } from 'react'
import { Link, useSearchParams } from 'react-router-dom'
import { ArrowRight, CalendarClock, RefreshCw, Target } from 'lucide-react'
import { get } from '../lib/api'
import type { Question } from '../lib/api'
import { EmptyState, ErrorBanner, LoadingState, PageHeading, QuestionCard } from '../components/Ui'

export default function RevisionPage(){
  const [searchParams] = useSearchParams()
  const rawTopicId = searchParams.get('topicId') ?? ''
  const topicId = /^[1-9]\\d*$/.test(rawTopicId) ? rawTopicId : ''
  const [items,setItems]=useState<Question[]>([])
  const [loading,setLoading]=useState(true)
  const [error,setError]=useState('')
  const [refreshKey,setRefreshKey]=useState(0)

  const refresh=useCallback(()=>setRefreshKey(value=>value+1),[])
  useEffect(()=>{
    let active=true
    setLoading(true)
    setError('')
    get<Question[]>('/learning/revision-due')
      .then(result=>{if(active)setItems(result)})
      .catch(reason=>{if(active)setError(reason instanceof Error?reason.message:'Could not load your revision queue.')})
      .finally(()=>{if(active)setLoading(false)})
    return()=>{active=false}
  },[refreshKey])

  const visibleItems = topicId ? items.filter(question => String(question.topicId) === topicId) : items
  return <div className="page-stack"><PageHeading eyebrow="SPACED RECALL" title="Revision queue" description={topicId?'Review only the questions due for this recommended topic.':'Bring important concepts back at the right time. A quick review today is easier than relearning everything before an interview.'} actions={<button className="button button-secondary" onClick={refresh} disabled={loading}><RefreshCw size={15}/> {loading?'Refreshing…':'Refresh queue'}</button>}/>{error&&<ErrorBanner message={error}/>}<div className="revision-banner"><div className="revision-icon"><CalendarClock size={23}/></div><div><b>{visibleItems.length} concept{visibleItems.length===1?'':'s'} due for review</b><p>Review the explanation, test your understanding and update the status from the question page.</p></div><Target size={28} className="revision-target"/></div>{loading?<LoadingState label="Checking your revision schedule…"/>:visibleItems.length?<div className="question-grid">{visibleItems.map(q=><QuestionCard question={q} key={q.id}/>)}</div>:<EmptyState title={topicId?'No due questions in this topic':'Your revision queue is clear'} description={topicId?'This topic currently has no questions due. You can still review its full question set.':"Mark a question as “I have got it” to schedule spaced recall. Anything due will appear here."} action={<Link to={topicId?`/questions?topicId=${topicId}`:'/questions'} className="button button-primary">Explore questions <ArrowRight size={15}/></Link>}/>}</div>
}
