import { useEffect, useState } from 'react'
import { ArrowUpRight, BookOpen, Code2, Search } from 'lucide-react'
import { Link } from 'react-router-dom'
import { get } from '../lib/api'
import { ErrorBanner, LoadingState, PageHeading } from '../components/Ui'

type Language={id:number;name:string;slug:string;description:string;versionLabel:string;overview:string;topicCount:number;officialDocsUrl:string}
export default function LanguagesPage(){
  const [items,setItems]=useState<Language[]>([]);const [q,setQ]=useState('');const [error,setError]=useState('');const [loading,setLoading]=useState(true)
  useEffect(()=>{let active=true;get<Language[]>('/learning-content/languages').then(data=>{if(active)setItems(data)}).catch(e=>{if(active)setError(e.message)}).finally(()=>{if(active)setLoading(false)});return()=>{active=false}},[])
  if(loading)return <LoadingState label="Loading programming language paths…"/>
  const filtered=items.filter(x=>`${x.name} ${x.description} ${x.overview}`.toLowerCase().includes(q.toLowerCase()))
  return <div className="page-stack"><PageHeading eyebrow="PROGRAMMING LANGUAGE REFERENCE" title="Explore 15 programming languages" description="A source-led curriculum map from fundamentals to advanced language behavior. Detailed reference articles, tutorials and interview answers are published only after review." actions={<span className="library-count"><Code2 size={15}/>{items.length} languages</span>}/>{error&&<ErrorBanner message={error}/>}<label className="input-search"><Search size={16}/><input value={q} onChange={e=>setQ(e.target.value)} placeholder="Search a language or concept…"/></label><div className="technology-grid">{filtered.map((l,i)=><article className="technology-card" key={l.id}><div className="technology-card-top"><div className={`technology-icon tech-tone-${i%5}`}><Code2 size={20}/></div><span className="language-label">{l.versionLabel}</span></div><h3>{l.name}</h3><p>{l.description}</p><div className="language-overview">{l.overview}</div><div className="technology-card-footer"><span>{l.topicCount} curriculum topics</span><Link to={`/languages/${l.slug}`}>Explore reference <ArrowUpRight size={14}/></Link></div></article>)}</div></div>
}
