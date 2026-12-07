import { useEffect, useRef, useState } from 'react'
import { Bookmark, BookOpen, Trash2 } from 'lucide-react'
import { del, get } from '../lib/api'
import { Link } from 'react-router-dom'
import type { Question } from '../lib/api'
import { EmptyState, ErrorBanner, LoadingState, PageHeading, QuestionCard } from '../components/Ui'

export default function BookmarksPage(){
  const [items,setItems]=useState<Question[]>([])
  const [loading,setLoading]=useState(true)
  const [error,setError]=useState('')
  const [removing,setRemoving]=useState<number|null>(null)
  const mounted=useRef(true)

  useEffect(()=>{
    mounted.current=true
    let active=true
    setLoading(true)
    setError('')
    get<Question[]>('/learning/bookmarks')
      .then(result=>{if(active)setItems(result)})
      .catch(reason=>{if(active)setError(reason instanceof Error?reason.message:'Could not load saved questions.')})
      .finally(()=>{if(active)setLoading(false)})
    return()=>{active=false;mounted.current=false}
  },[])

  const remove=async(id:number)=>{
    if(removing!==null)return
    setRemoving(id)
    setError('')
    try{
      await del(`/learning/bookmarks/${id}`)
      if(mounted.current)setItems(current=>current.filter(question=>question.id!==id))
    }catch(reason){
      if(mounted.current)setError(reason instanceof Error?reason.message:'Could not remove this bookmark.')
    }finally{
      if(mounted.current)setRemoving(null)
    }
  }

  return <div className="page-stack"><PageHeading eyebrow="YOUR PERSONAL REFERENCE SHELF" title="Saved questions" description="Keep important concepts close. Save tricky explanations, revisit them before interviews and build your own quick-reference library." actions={<div className="library-count"><Bookmark size={15}/>{items.length} saved</div>}/>{error&&<ErrorBanner message={error}/>}<div className="saved-toolbar"><span><BookOpen size={15}/> Your saved knowledge</span><small>Only visible in your account</small></div>{loading?<LoadingState label="Opening saved questions…"/>:items.length?<div className="question-grid">{items.map(q=><div className="saved-question-wrap" key={q.id}><QuestionCard question={q}/><button onClick={()=>remove(q.id)} className="remove-save" title="Remove bookmark" disabled={removing!==null}><Trash2 size={14}/> {removing===q.id?'Removing…':'Remove'}</button></div>)}</div>:<EmptyState title="Nothing saved yet" description="Save questions from the detail page to build a focused list for later revision." action={<Link className="button button-primary" to="/questions">Browse question bank</Link>}/>}</div>
}
