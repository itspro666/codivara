import { useEffect, useState } from 'react'
import type { FormEvent } from 'react'
import { Link } from 'react-router-dom'
import { CheckCircle2, FilePlus2, RefreshCw, ShieldCheck } from 'lucide-react'
import { get, post, put } from '../lib/api'
import { ErrorBanner, LoadingState, PageHeading } from '../components/Ui'

type Draft={id:number;title:string;authoringStatus:string;rightsStatus:string;[key:string]:any}
const empty={title:'',difficulty:'MEDIUM',statementMarkdown:'',constraints:[{text:'Define input bounds and edge conditions.'}],examples:[{input:'',output:'',explanation:''},{input:'',output:'',explanation:''}],hints:['Start with a straightforward approach.'],editorialMarkdown:'',starterCode:{java:'',python:'',cpp:'',javascript:''},referenceSolutions:{java:'',python:'',cpp:'',javascript:''},testcaseSuites:{java:'',python:'',cpp:'',javascript:''},tags:['arrays']}
export default function DsaProblemAuthoringAdminPage(){
 const [items,setItems]=useState<Draft[]>([]),[selected,setSelected]=useState<number|null>(null),[draft,setDraft]=useState<Draft|null>(null)
 const [candidateId,setCandidateId]=useState(''),[payload,setPayload]=useState(JSON.stringify(empty,null,2))
 const [busy,setBusy]=useState(false),[loading,setLoading]=useState(true),[error,setError]=useState(''),[notice,setNotice]=useState('')
 const load=async()=>{const rows=await get<Draft[]>('/admin/dsa/problem-authoring');setItems(rows)}
 useEffect(()=>{load().catch(e=>setError(e.message)).finally(()=>setLoading(false))},[])
 const open=async(id:number)=>{setBusy(true);setError('');try{const row=await get<Draft>('/admin/dsa/problem-authoring/'+id);setDraft(row);setSelected(id);setPayload(JSON.stringify({title:row.title,difficulty:row.difficulty,statementMarkdown:row.statementMarkdown,constraints:row.constraints,examples:row.examples,hints:row.hints,editorialMarkdown:row.editorialMarkdown,starterCode:row.starterCode,referenceSolutions:row.referenceSolutions,testcaseSuites:row.testcaseSuites,tags:row.tags},null,2))}catch(e){setError((e as Error).message)}finally{setBusy(false)}}
 const create=async(e:FormEvent)=>{e.preventDefault();setBusy(true);setError('');setNotice('');try{const row=await post<Draft>('/admin/dsa/problem-authoring/from-candidate/'+Number(candidateId));await load();await open(row.id);setNotice('Rights-cleared distinct candidate moved into isolated authoring.')}catch(e){setError((e as Error).message)}finally{setBusy(false)}}
 const save=async()=>{if(!selected)return;setBusy(true);setError('');try{const body=JSON.parse(payload);const row=await put<Draft>('/admin/dsa/problem-authoring/'+selected+'/content',body);setDraft(row);await load();setNotice('Draft saved. All prior review approvals were reset.')}catch(e){setError((e as Error).message)}finally{setBusy(false)}}
 const review=async(decision:string)=>{if(!selected)return;const notes=window.prompt('Enter review notes (minimum 20 characters):');if(!notes||notes.trim().length<20)return;setBusy(true);setError('');try{const row=await post<Draft>('/admin/dsa/problem-authoring/'+selected+'/review',{decision,notes});setDraft(row);await load();setNotice('Review stage updated to '+decision+'.')}catch(e){setError((e as Error).message)}finally{setBusy(false)}}
 if(loading)return <LoadingState label="Loading problem authoring workspace…"/>
 return <div className="page-stack">
  <PageHeading eyebrow="DSA ARENA · AUTHORING" title="Problem authoring workspace" description="Create original or rights-cleared problems, prepare all four language assets, and move through human review without publishing." actions={<Link className="button button-secondary" to="/admin"><ShieldCheck size={16}/> Admin studio</Link>}/>
  {error&&<ErrorBanner message={error}/ >}{notice&&<div className="success-banner"><CheckCircle2 size={16}/>{notice}</div>}
  <section className="panel admin-form"><h3>Create draft from reviewed candidate</h3><p>Only DISTINCT candidates with no detected match and LICENSED, PERMISSIONED, or USER_OWNED rights can enter this workflow.</p><form className="form-grid" onSubmit={create}><label className="field"><span>Duplicate-review candidate ID *</span><input type="number" min="1" required value={candidateId} onChange={e=>setCandidateId(e.target.value)}/></label><button className="button button-primary" disabled={busy}><FilePlus2 size={16}/> Create authoring draft</button></form></section>
  <section className="panel admin-form"><div className="admin-form-head"><div><h3>Authoring queue</h3><p>{items.length} drafts · DRAFT → CONTENT_REVIEWED → TEST_VERIFIED → APPROVED</p></div><button className="button button-secondary" onClick={()=>void load()} disabled={busy}><RefreshCw size={15}/> Refresh</button></div>
   {items.length===0?<p>No authoring drafts yet.</p>:<div className="button-row">{items.map(x=><button key={x.id} className={'button '+(selected===x.id?'button-primary':'button-secondary')} onClick={()=>void open(x.id)}>{x.title} · #{x.id} · {x.authoringStatus}</button>)}</div>}
  </section>
  {draft&&<section className="panel admin-form"><div className="admin-form-head"><div><div className="section-eyebrow">DRAFT #{draft.id} · {draft.rightsStatus}</div><h3>{draft.title}</h3><p>Structured JSON authoring payload. Exactly four language keys are required for starter code, reference solutions and testcase suites.</p></div><ShieldCheck size={24}/></div>
   <label className="field"><span>Problem content JSON</span><textarea rows={28} spellCheck={false} value={payload} onChange={e=>setPayload(e.target.value)}/></label>
   <div className="button-row"><button className="button button-primary" disabled={busy} onClick={()=>void save()}>Save draft content</button><button className="button button-secondary" disabled={busy||draft.authoringStatus!=='DRAFT'} onClick={()=>void review('CONTENT_REVIEWED')}>Mark content reviewed</button><button className="button button-secondary" disabled={busy||draft.authoringStatus!=='CONTENT_REVIEWED'} onClick={()=>void review('TEST_VERIFIED')}>Verify tests</button><button className="button button-secondary" disabled={busy||draft.authoringStatus!=='TEST_VERIFIED'} onClick={()=>void review('APPROVED')}>Approve draft</button></div>
   <p className="muted">Approval is not publication. This workflow does not create learner-visible exercises or enable online judging.</p>
  </section>}
 </div>
}
