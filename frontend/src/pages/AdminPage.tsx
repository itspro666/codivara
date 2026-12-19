import { useEffect, useRef, useState } from 'react'
import type { FormEvent } from 'react'
import { BookOpen, Braces, CheckCircle2, FilePlus2, Layers3, Plus, Save, ShieldCheck, Sparkles } from 'lucide-react'
import { get, post } from '../lib/api'
import type { Language, Technology, Topic } from '../lib/api'
import { ErrorBanner, LoadingState, PageHeading } from '../components/Ui'

type Tab='language'|'technology'|'topic'|'question'
const blank={
  language:{name:'',slug:'',description:''},
  technology:{languageId:'1',name:'',slug:'',description:''},
  topic:{technologyId:'1',title:'',slug:'',description:'',sortOrder:'0'},
  question:{topicId:'1',title:'',difficulty:'INTERMEDIATE',experienceLevel:'FRESHER',questionType:'TEXT',shortAnswer:'',detailedAnswer:'',codeExample:'',codeLanguage:'Java',realWorldExample:'',commonMistakes:'',followUpQuestions:'',officialResources:'',tags:'java,backend',published:true,options:'[{"optionText":"Correct answer","correct":true,"sortOrder":1},{"optionText":"Alternative answer","correct":false,"sortOrder":2},{"optionText":"Another alternative","correct":false,"sortOrder":3},{"optionText":"Fourth option","correct":false,"sortOrder":4}]'}
}
export default function AdminPage(){
  const mounted=useRef(false)
  const [tab,setTab]=useState<Tab>('language');const [values,setValues]=useState<any>(blank)
  const [languages,setLanguages]=useState<Language[]>([]);const [technologies,setTechnologies]=useState<Technology[]>([]);const [topics,setTopics]=useState<Topic[]>([])
  const [busy,setBusy]=useState(false);const [loading,setLoading]=useState(true);const [error,setError]=useState('');const [success,setSuccess]=useState('')
  const refreshCatalog=async()=>{const [l,t,p]=await Promise.all([get<Language[]>('/catalog/languages'),get<Technology[]>('/catalog/technologies'),get<Topic[]>('/catalog/topics')]);if(!mounted.current)return;setLanguages(l);setTechnologies(t);setTopics(p);setValues((v:any)=>({...v,technology:{...v.technology,languageId:l.some(x=>String(x.id)===v.technology.languageId)?v.technology.languageId:String(l[0]?.id??'')},topic:{...v.topic,technologyId:t.some(x=>String(x.id)===v.topic.technologyId)?v.topic.technologyId:String(t[0]?.id??'')},question:{...v.question,topicId:p.some(x=>String(x.id)===v.question.topicId)?v.question.topicId:String(p[0]?.id??'')}}))}
  useEffect(()=>{mounted.current=true;refreshCatalog().catch(e=>{if(mounted.current)setError(e.message)}).finally(()=>{if(mounted.current)setLoading(false)});return()=>{mounted.current=false}},[])
  const update=(field:string,value:unknown)=>setValues((v:any)=>({...v,[tab]:{...v[tab],[field]:value}}))
  const slug=(value:string)=>value.toLowerCase().trim().replace(/[^a-z0-9]+/g,'-').replace(/^-|-$/g,'')
  const submit=async(e:FormEvent)=>{e.preventDefault();setBusy(true);setError('');setSuccess('')
    try{
      const data=values[tab];let payload:any={...data}
      if(tab==='language')payload={...payload,slug:payload.slug||slug(payload.name)}
      if(tab==='technology')payload={...payload,languageId:Number(payload.languageId),slug:payload.slug||slug(payload.name)}
      if(tab==='topic')payload={...payload,technologyId:Number(payload.technologyId),sortOrder:Number(payload.sortOrder),slug:payload.slug||slug(payload.title)}
      if(tab==='question'){payload={...payload,topicId:Number(payload.topicId),options:JSON.parse(payload.options||'[]')};if(payload.questionType==='MCQ'&&(payload.options.length<2||payload.options.filter((o:any)=>o.correct===true).length!==1))throw new Error('MCQ questions need at least two options and exactly one correct answer.');if(payload.questionType==='TEXT')payload.options=[]}
      const endpoint=tab==='question'?'questions':`${tab==='technology'?'technologies':tab==='topic'?'topics':'languages'}`
      const result=await post<any>(`/admin/${endpoint}`,payload)
      if(!mounted.current)return
      setSuccess(`${tab[0].toUpperCase()+tab.slice(1)} created successfully · record ID ${result.id}.`)
      await refreshCatalog()
      if(!mounted.current)return
      if(tab==='language'){setValues((v:any)=>({...v,technology:{...v.technology,languageId:String(result.id)}}));setTab('technology')}
      if(tab==='technology'){setValues((v:any)=>({...v,topic:{...v.topic,technologyId:String(result.id)}}));setTab('topic')}
      if(tab==='topic'){setValues((v:any)=>({...v,question:{...v.question,topicId:String(result.id)}}));setTab('question')}
    }catch(err){if(mounted.current)setError((err as Error).message)}finally{if(mounted.current)setBusy(false)}
  }
  const current=values[tab]
  if(loading)return <LoadingState label="Loading content administration…"/>
  return <div className="page-stack">
    <PageHeading eyebrow="CONTENT OPERATIONS" title="Admin studio" description="Extend the knowledge engine without changing code. Add a language, attach technologies, create topics and publish detailed interview content." actions={<div className="admin-access"><ShieldCheck size={16}/> Administrator access</div>}/>
    {error&&<ErrorBanner message={error}/>}{success&&<div className="success-banner"><CheckCircle2 size={17}/>{success}</div>}
    <div className="admin-intro"><div className="admin-intro-mark"><Sparkles size={23}/></div><div><b>Content-first architecture</b><p>Languages, technologies, topics and questions are stored as data. Adding Python or another stack uses this same workflow; no language-specific entity or endpoint is needed.</p></div></div>
    <div className="admin-catalog-stats"><span><b>{languages.length}</b> languages</span><span><b>{technologies.length}</b> technologies</span><span><b>{topics.length}</b> topics</span></div>
    <div className="admin-studio-grid"><aside className="admin-tabs"><span className="section-eyebrow">CREATE CONTENT</span>
      {([{id:'language',label:'New language',icon:Braces},{id:'technology',label:'New technology',icon:Layers3},{id:'topic',label:'New topic',icon:BookOpen},{id:'question',label:'New question',icon:FilePlus2}] as const).map(item=><button type="button" key={item.id} onClick={()=>{setTab(item.id);setError('');setSuccess('')}} className={tab===item.id?'active':''}><item.icon size={17}/>{item.label}<span>{tab===item.id?'●':'›'}</span></button>)}
      <div className="admin-tip"><ShieldCheck size={16}/><p>Only ADMIN accounts can change learning content. Existing IDs are shown in the selectors.</p></div>
    </aside>
    <form className="panel admin-form" onSubmit={submit}>
      <div className="admin-form-head"><div><div className="section-eyebrow">{tab.toUpperCase()} RECORD</div><h3>{tab==='language'?'Add a programming language':tab==='technology'?'Add a technology or framework':tab==='topic'?'Create a focused topic':'Publish an interview question'}</h3><p>{tab==='language'?'Create a top-level language in the shared knowledge catalog.':tab==='technology'?'Attach a framework, database or tool to an existing language.':tab==='topic'?'Organize related concepts under a technology.':'Add a detailed answer, code sample and optional quiz choices.'}</p></div><div className="form-type-icon"><Plus size={21}/></div></div>
      {tab==='language'&&<><Field label="Language name" value={current.name} onChange={v=>update('name',v)} placeholder="e.g. Python" required/><Field label="Unique slug" value={current.slug} onChange={v=>update('slug',v)} placeholder={slug(current.name)||'e.g. python'}/><Field label="Description" value={current.description} onChange={v=>update('description',v)} placeholder="What will learners study?" textarea/></>}
      {tab==='technology'&&<><label className="field"><span>Parent language *</span><select value={current.languageId} onChange={e=>update('languageId',e.target.value)} required>{languages.map(l=><option key={l.id} value={l.id}>{l.name} · ID {l.id}</option>)}</select></label><Field label="Technology name" value={current.name} onChange={v=>update('name',v)} placeholder="e.g. FastAPI" required/><Field label="Unique slug" value={current.slug} onChange={v=>update('slug',v)} placeholder={slug(current.name)||'e.g. fastapi'}/><Field label="Description" value={current.description} onChange={v=>update('description',v)} placeholder="Short overview" textarea/></>}
      {tab==='topic'&&<><label className="field"><span>Parent technology *</span><select value={current.technologyId} onChange={e=>update('technologyId',e.target.value)} required>{technologies.map(t=><option key={t.id} value={t.id}>{t.languageName} / {t.name} · ID {t.id}</option>)}</select></label><Field label="Topic title" value={current.title} onChange={v=>update('title',v)} placeholder="e.g. AsyncIO and event loops" required/><Field label="Unique slug" value={current.slug} onChange={v=>update('slug',v)} placeholder={slug(current.title)||'e.g. asyncio-event-loops'}/><Field label="Sort order" value={current.sortOrder} onChange={v=>update('sortOrder',v)} placeholder="0"/><Field label="Description" value={current.description} onChange={v=>update('description',v)} placeholder="What does this topic cover?" textarea/></>}
      {tab==='question'&&<><label className="field"><span>Parent topic *</span><select value={current.topicId} onChange={e=>update('topicId',e.target.value)} required>{topics.map(t=><option key={t.id} value={t.id}>{t.technologyName} / {t.title} · ID {t.id}</option>)}</select></label><Field label="Question title" value={current.title} onChange={v=>update('title',v)} placeholder="What is dependency injection?" required/><div className="form-two"><label className="field"><span>Difficulty</span><select value={current.difficulty} onChange={e=>update('difficulty',e.target.value)}><option>BEGINNER</option><option>INTERMEDIATE</option><option>ADVANCED</option><option>EXPERT</option></select></label><label className="field"><span>Experience level</span><select value={current.experienceLevel} onChange={e=>update('experienceLevel',e.target.value)}><option>FRESHER</option><option>JUNIOR</option><option>MID_LEVEL</option><option>SENIOR</option></select></label></div><div className="form-two"><label className="field"><span>Question type</span><select value={current.questionType} onChange={e=>update('questionType',e.target.value)}><option>TEXT</option><option>MCQ</option></select></label><Field label="Code language" value={current.codeLanguage} onChange={v=>update('codeLanguage',v)} placeholder="Java"/></div><Field label="Interview-ready short answer" value={current.shortAnswer} onChange={v=>update('shortAnswer',v)} textarea required/><Field label="Detailed explanation" value={current.detailedAnswer} onChange={v=>update('detailedAnswer',v)} textarea required/><Field label="Code example" value={current.codeExample} onChange={v=>update('codeExample',v)} textarea/><Field label="Real-world example" value={current.realWorldExample} onChange={v=>update('realWorldExample',v)} textarea/><Field label="Common mistakes" value={current.commonMistakes} onChange={v=>update('commonMistakes',v)} textarea/><Field label="Follow-up questions" value={current.followUpQuestions} onChange={v=>update('followUpQuestions',v)} textarea/><Field label="Official documentation URL" value={current.officialResources} onChange={v=>update('officialResources',v)} placeholder="https://..."/><Field label="Tags (comma separated)" value={current.tags} onChange={v=>update('tags',v)} placeholder="java, spring, dependency-injection"/>{current.questionType==='MCQ'&&<Field label="MCQ options JSON (exactly one correct option)" value={current.options} onChange={v=>update('options',v)} textarea placeholder={'[{"optionText":"Constructor injection","correct":true,"sortOrder":1},{"optionText":"Field injection","correct":false,"sortOrder":2}]'}/>}<label className="checkbox-field"><input type="checkbox" checked={current.published} onChange={e=>update('published',e.target.checked)}/> Publish immediately</label></>}
      <div className="admin-form-actions"><span>Fields marked with * are required.</span><button className="button button-primary" disabled={busy}>{busy?'Saving…':<><Save size={15}/> Save {tab}</>}</button></div>
    </form></div>
  </div>
}
function Field({label,value,onChange,placeholder,textarea=false,required=false}:{label:string;value:string;onChange:(v:string)=>void;placeholder?:string;textarea?:boolean;required?:boolean}){
  return <label className="field"><span>{label}{required?' *':''}</span>{textarea?<textarea value={value} onChange={e=>onChange(e.target.value)} placeholder={placeholder} required={required} rows={4}/>:<input value={value} onChange={e=>onChange(e.target.value)} placeholder={placeholder} required={required}/>}</label>
}
