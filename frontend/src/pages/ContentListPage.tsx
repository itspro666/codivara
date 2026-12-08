import { useEffect,useState } from 'react'
import { ArrowUpRight,BookOpen,FileQuestion,GraduationCap,Search } from 'lucide-react'
import { Link,useLocation } from 'react-router-dom'
import { get } from '../lib/api'
import { ErrorBanner,LoadingState,PageHeading } from '../components/Ui'
type Item={id:number;title:string;slug:string;summary?:string;difficulty?:string;estimatedMinutes?:number;questionText?:string;languageName:string;languageSlug:string;topicTitle?:string}
type ContentPage={content:Item[];page:number;size:number;totalElements:number;totalPages:number;first:boolean;last:boolean}
export default function ContentListPage({kind}:{kind:'reference'|'tutorials'|'interviews'}){
 const location=useLocation();const params=new URLSearchParams(location.search);const [items,setItems]=useState<Item[]>([]);const [page,setPage]=useState(0);const [totalPages,setTotalPages]=useState(0);const [totalElements,setTotalElements]=useState(0);const [qDraft,setQDraft]=useState('');const [q,setQ]=useState('');const [language,setLanguage]=useState(params.get('language')||'');const [difficulty,setDifficulty]=useState('');const [error,setError]=useState('');const [loading,setLoading]=useState(true)
 useEffect(()=>{setLanguage(params.get('language')||'');setPage(0)},[location.search])
 useEffect(()=>{const timer=window.setTimeout(()=>setQ(qDraft.trim()),250);return()=>window.clearTimeout(timer)},[qDraft])
 const titles={reference:'Programming language reference',tutorials:'Practical tutorials',interviews:'Interview preparation'}
 const desc={reference:'Deep explanations of language semantics, syntax, runtime behavior and engineering trade-offs.',tutorials:'Guided, hands-on lessons with prerequisites, worked examples and practical exercises.',interviews:'Important topic-wise questions with detailed answers, code examples and follow-up questions.'}
 const endpoint=kind==='reference'?'reference':kind
 useEffect(()=>{
  let active=true
  setLoading(true);setError('');setItems([])
  const qs=new URLSearchParams();qs.set('page',String(page));qs.set('size','20');if(language)qs.set('language',language);if(q)qs.set('q',q);if(difficulty)qs.set('difficulty',difficulty);if(params.get('topic'))qs.set('topic',params.get('topic')!)
  get<ContentPage>(`/learning-content/${endpoint}/page?${qs}`)
   .then(data=>{if(active){setItems(data.content);setTotalPages(data.totalPages);setTotalElements(data.totalElements)}})
   .catch(e=>{if(active)setError(e.message)})
   .finally(()=>{if(active)setLoading(false)})
  return()=>{active=false}
 },[kind,language,q,difficulty,location.search,page])
 const Icon=kind==='reference'?BookOpen:kind==='tutorials'?GraduationCap:FileQuestion
 return <div className="page-stack"><PageHeading eyebrow="SEPARATE LEARNING CONTENT" title={titles[kind]} description={desc[kind]}/>{error&&<ErrorBanner message={error}/>}<div className="content-filters"><label className="input-search"><Search size={16}/><input value={qDraft} onChange={e=>{setQDraft(e.target.value);setPage(0)}} placeholder="Search titles and summaries…"/></label><input className="content-language-filter" value={language} onChange={e=>{setLanguage(e.target.value.toLowerCase());setPage(0)}} placeholder="Language slug (e.g. java)"/>{kind!=='reference'&&<select className="content-language-filter" value={difficulty} onChange={e=>{setDifficulty(e.target.value);setPage(0)}}><option value="">All difficulty levels</option><option>BEGINNER</option><option>INTERMEDIATE</option><option>ADVANCED</option><option>EXPERT</option></select>}</div>{loading?<LoadingState label="Finding learning content…"/>:items.length?<div className="question-grid">{items.map(item=><article className="question-card" key={item.id}><div className="question-card-top"><span className={`difficulty ${(item.difficulty||'intermediate').toLowerCase()}`}>{item.difficulty||kind.toUpperCase()}</span><span className="question-tech">{item.languageName}</span></div><h3>{item.title}</h3><p>{item.summary||item.questionText}</p><div className="question-card-foot"><span>{item.topicTitle||'Language reference'}{item.estimatedMinutes?` · ${item.estimatedMinutes} min`:''}</span><Link className="read-link" to={`/${kind}/${item.id}`}>Open <ArrowUpRight size={13}/></Link></div></article>)}</div>:<div className="empty-state"><div className="empty-icon"><Icon size={20}/></div><h3>No published content found</h3><p>This content type is intentionally independent. Drafts stay private until an administrator publishes reviewed material.</p><Link to="/languages" className="button button-secondary">Explore language curricula</Link></div>}{!loading&&totalElements>0&&<div className="pagination-controls"><span>Showing {page*20+1}–{Math.min((page+1)*20,totalElements)} of {totalElements}</span><div className="pagination-actions"><button className="button button-secondary" disabled={page===0} onClick={()=>setPage(value=>Math.max(0,value-1))}>Previous</button><span>Page {page+1} of {Math.max(totalPages,1)}</span><button className="button button-secondary" disabled={page+1>=totalPages} onClick={()=>setPage(value=>value+1)}>Next</button></div></div>}</div>
}
