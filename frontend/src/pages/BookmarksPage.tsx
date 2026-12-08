import { useEffect, useRef, useState } from 'react'
import { Bookmark, BookOpen, ChevronLeft, ChevronRight, Trash2 } from 'lucide-react'
import { del, get } from '../lib/api'
import { Link } from 'react-router-dom'
import type { Page, Question } from '../lib/api'
import { EmptyState, ErrorBanner, LoadingState, PageHeading, QuestionCard } from '../components/Ui'

export default function BookmarksPage(){
  const [result,setResult]=useState<Page<Question>|null>(null)
  const [page,setPage]=useState(0)
  const [loading,setLoading]=useState(true)
  const [error,setError]=useState('')
  const [removing,setRemoving]=useState<number|null>(null)
  const mounted=useRef(true)
  const items=result?.content??[]
  const total=result?.totalElements??0
  const totalPages=result?.totalPages??0

  useEffect(()=>{
    mounted.current=true
    let active=true
    setLoading(true)
    setError('')
    get<Page<Question>>(`/learning/bookmarks/page?page=${page}&size=20`)
      .then(value=>{if(active)setResult(value)})
      .catch(reason=>{if(active)setError(reason instanceof Error?reason.message:'Could not load saved questions.')})
      .finally(()=>{if(active)setLoading(false)})
    return()=>{active=false;mounted.current=false}
  },[page])

  const remove=async(id:number)=>{
    if(removing!==null)return
    setRemoving(id)
    setError('')
    try{
      await del(`/learning/bookmarks/${id}`)
      if(!mounted.current)return
      if(items.length===1&&page>0){
        setResult(current=>current?{...current,totalElements:Math.max(0,current.totalElements-1)}:current)
        setPage(value=>Math.max(0,value-1))
      }else{
        setResult(current=>current?{...current,content:current.content.filter(question=>question.id!==id),totalElements:Math.max(0,current.totalElements-1)}:current)
      }
    }catch(reason){
      if(mounted.current)setError(reason instanceof Error?reason.message:'Could not remove this bookmark.')
    }finally{
      if(mounted.current)setRemoving(null)
    }
  }

  return <div className="page-stack">
    <PageHeading eyebrow="YOUR PERSONAL REFERENCE SHELF" title="Saved questions" description="Keep important concepts close. Save tricky explanations, revisit them before interviews and build your own quick-reference library." actions={<div className="library-count"><Bookmark size={15}/>{total} saved</div>}/>
    {error&&<ErrorBanner message={error}/>}
    <div className="saved-toolbar"><span><BookOpen size={15}/> Your saved knowledge</span><small>Only visible in your account</small></div>
    {loading?<LoadingState label="Opening saved questions…"/>:items.length?<>
      <div className="question-grid">{items.map(q=><div className="saved-question-wrap" key={q.id}><QuestionCard question={q}/><button onClick={()=>remove(q.id)} className="remove-save" title="Remove bookmark" disabled={removing!==null}><Trash2 size={14}/> {removing===q.id?'Removing…':'Remove'}</button></div>)}</div>
      {totalPages>1&&<div className="pagination">
        <button className="button button-secondary" onClick={()=>setPage(value=>Math.max(0,value-1))} disabled={page===0}><ChevronLeft size={15}/> Previous</button>
        <span>Page {page+1} of {totalPages}</span>
        <button className="button button-secondary" onClick={()=>setPage(value=>Math.min(totalPages-1,value+1))} disabled={page>=totalPages-1}>Next <ChevronRight size={15}/></button>
      </div>}
    </>:<EmptyState title="Nothing saved yet" description="Save questions from the detail page to build a focused list for later revision." action={<Link className="button button-primary" to="/questions">Browse question bank</Link>}/>}
  </div>
}
