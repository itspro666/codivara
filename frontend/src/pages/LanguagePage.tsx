import { useEffect,useState } from 'react'
import { ArrowLeft, BookOpen, FileQuestion, GraduationCap, ExternalLink } from 'lucide-react'
import { Link,useParams } from 'react-router-dom'
import { get } from '../lib/api'
import { ErrorBanner,LoadingState } from '../components/Ui'
type Topic={id:number;title:string;slug:string;description:string;learningLevel:string;sortOrder:number;referenceCount:number;tutorialCount:number;interviewCount:number}
type Language={id:number;name:string;slug:string;description:string;versionLabel:string;overview:string;audience:string;officialDocsUrl:string}
export default function LanguagePage(){
 const {slug=''}=useParams();const [language,setLanguage]=useState<Language|null>(null);const [topics,setTopics]=useState<Topic[]>([]);const [error,setError]=useState('');const [loading,setLoading]=useState(true)
 useEffect(()=>{
  let active=true
  setLoading(true);setError('');setLanguage(null);setTopics([])
  Promise.allSettled([get<Language>(`/learning-content/languages/${slug}`),get<Topic[]>(`/learning-content/languages/${slug}/topics`)])
   .then(([languageResult,topicsResult])=>{
    if(!active)return
    if(languageResult.status==='rejected'){setError(languageResult.reason?.message||'Could not load this language.');return}
    setLanguage(languageResult.value)
    if(topicsResult.status==='fulfilled')setTopics(topicsResult.value)
    else setError(topicsResult.reason?.message||'The language loaded, but its topic list is temporarily unavailable.')
   })
   .finally(()=>{if(active)setLoading(false)})
  return()=>{active=false}
 },[slug])
 if(loading)return <LoadingState label="Opening language reference…"/>
 if(!language)return <div className="page-stack">{error&&<ErrorBanner message={error}/>}<Link to="/languages">Back to languages</Link></div>
 const groups=['BEGINNER','INTERMEDIATE','ADVANCED','EXPERT']
 return <div className="page-stack"><Link to="/languages" className="text-link"><ArrowLeft size={15}/> All languages</Link><section className="library-hero"><div><div className="library-hero-kicker">LANGUAGE REFERENCE · {language.versionLabel}</div><h3>{language.name}: from fundamentals<br/>to advanced engineering.</h3><p>{language.overview}</p><a className="official-doc-link" href={language.officialDocsUrl} target="_blank" rel="noreferrer">Primary documentation / reference <ExternalLink size={13}/></a></div></section><div className="page-heading"><div><h2>{language.name} learning map</h2><p>Follow the sequence or jump to a topic. Reference material, practical tutorials and interview questions remain separate content areas.</p></div></div>{groups.map(g=>{const list=topics.filter(t=>t.learningLevel===g);return list.length?<section className="panel curriculum-group" key={g}><div className="section-title-row"><h3>{g[0]+g.slice(1).toLowerCase()} topics</h3><span>{list.length} topics</span></div><div className="curriculum-list">{list.map((t,i)=><article className="curriculum-topic" key={t.id}><div className="curriculum-number">{String(i+1).padStart(2,'0')}</div><div className="curriculum-copy"><b>{t.title}</b><p>{t.description}</p><div className="curriculum-links"><Link to={`/reference?language=${language.slug}&topic=${t.slug}`}><BookOpen size={13}/> Reference ({t.referenceCount})</Link><Link to={`/tutorials?language=${language.slug}&topic=${t.slug}`}><GraduationCap size={13}/> Tutorials ({t.tutorialCount})</Link><Link to={`/interviews?language=${language.slug}&topic=${t.slug}`}><FileQuestion size={13}/> Interview ({t.interviewCount})</Link></div></div></article>)}</div></section>:null})}</div>
}
