import { useEffect, useMemo, useRef, useState } from 'react'
import type { FormEvent } from 'react'
import { CalendarDays, Check, CheckCircle2, ExternalLink, FolderKanban, Github, Plus, Trash2 } from 'lucide-react'
import { del, get, patch, post, put } from '../lib/api'
import { EmptyState, ErrorBanner, LoadingState, PageHeading, StatCard } from '../components/Ui'

type Milestone = { id: number; title: string; notes?: string; sortOrder: number; completed: boolean; completedAt?: string }
type Project = { id: number; title: string; technology: string; description?: string; repositoryUrl?: string; targetDate?: string; status: 'PLANNED'|'IN_PROGRESS'|'COMPLETED'|'ON_HOLD'; totalMilestones: number; completedMilestones: number; progressPercent: number; milestones: Milestone[] }
type Draft = { title: string; technology: string; description: string; repositoryUrl: string; targetDate: string; status: Project['status'] }
const blank: Draft = { title: '', technology: 'Java · Spring Boot', description: '', repositoryUrl: '', targetDate: '', status: 'PLANNED' }
const statusLabel: Record<Project['status'], string> = { PLANNED: 'Planned', IN_PROGRESS: 'In progress', COMPLETED: 'Completed', ON_HOLD: 'On hold' }

export default function ProjectsPage() {
  const [projects,setProjects] = useState<Project[]>([]); const [draft,setDraft] = useState<Draft>(blank)
  const [milestoneDraft,setMilestoneDraft] = useState<Record<number,string>>({}); const [editing,setEditing] = useState<number|null>(null)
  const mounted = useRef(false); const [loading,setLoading] = useState(true); const [saving,setSaving] = useState(false); const [error,setError] = useState(''); const [notice,setNotice] = useState('')
  const load = async () => { const data = await get<Project[]>('/learning/projects'); if (mounted.current) setProjects(data) }
  useEffect(()=>{mounted.current=true;load().catch(e=>{if(mounted.current)setError(e.message||'Could not load projects.')}).finally(()=>{if(mounted.current)setLoading(false)});return()=>{mounted.current=false}},[])
  const stats = useMemo(()=>({total:projects.length,active:projects.filter(p=>p.status==='IN_PROGRESS').length,done:projects.filter(p=>p.status==='COMPLETED').length,milestones:projects.reduce((n,p)=>n+p.completedMilestones,0)}),[projects])
  async function saveProject(e:FormEvent){e.preventDefault();setSaving(true);setError('');setNotice('');try{const payload={...draft,targetDate:draft.targetDate||null,repositoryUrl:draft.repositoryUrl.trim()||null};if(editing)await put(`/learning/projects/${editing}`,payload);else await post('/learning/projects',payload);if(!mounted.current)return;setDraft(blank);setEditing(null);await load();if(mounted.current)setNotice(editing?'Project updated.':'Project added to your workspace.')}catch(err){if(mounted.current)setError(err instanceof Error?err.message:'Could not save project.')}finally{if(mounted.current)setSaving(false)}}
  function beginEdit(p:Project){setEditing(p.id);setDraft({title:p.title,technology:p.technology,description:p.description||'',repositoryUrl:p.repositoryUrl||'',targetDate:p.targetDate||'',status:p.status});window.scrollTo({top:0,behavior:'smooth'})}
  async function removeProject(p:Project){if(!window.confirm(`Delete “${p.title}” and its milestones? This cannot be undone.`))return;try{await del(`/learning/projects/${p.id}`);if(!mounted.current)return;await load();if(mounted.current)setNotice('Project deleted.')}catch(e){if(mounted.current)setError(e instanceof Error?e.message:'Could not delete project.')}}
  async function addMilestone(projectId:number){const title=(milestoneDraft[projectId]||'').trim();if(!title)return;try{await post(`/learning/projects/${projectId}/milestones`,{title});if(!mounted.current)return;setMilestoneDraft(v=>({...v,[projectId]:''}));await load()}catch(e){if(mounted.current)setError(e instanceof Error?e.message:'Could not add milestone.')}}
  async function toggleMilestone(projectId:number,m:Milestone){try{await patch(`/learning/projects/${projectId}/milestones/${m.id}`,{completed:!m.completed});if(mounted.current)await load()}catch(e){if(mounted.current)setError(e instanceof Error?e.message:'Could not update milestone.')}}
  async function removeMilestone(projectId:number,m:Milestone){try{await del(`/learning/projects/${projectId}/milestones/${m.id}`);if(mounted.current)await load()}catch(e){if(mounted.current)setError(e instanceof Error?e.message:'Could not remove milestone.')}}
  if(loading)return <LoadingState label="Loading your project workspace…"/>
  return <div className="page-stack project-page">
    <PageHeading eyebrow="BUILD · SHIP · SHOWCASE" title="Your project workspace" description="Turn what you learn into portfolio-ready work. Track milestones, progress, target dates and repository links in one private workspace." actions={<a className="button button-secondary" href="https://github.com" target="_blank" rel="noreferrer"><Github size={15}/> GitHub <ExternalLink size={13}/></a>}/>
    {error&&<ErrorBanner message={error}/>} {notice&&<div className="study-notice" role="status"><Check size={15}/>{notice}</div>}
    <div className="project-stats"><StatCard label="Projects" value={stats.total} note="Maximum 30 projects" icon={<FolderKanban size={18}/>}/><StatCard label="In progress" value={stats.active} note="Currently being built" icon={<CalendarDays size={18}/>}/><StatCard label="Completed" value={stats.done} note="Ready to showcase" icon={<CheckCircle2 size={18}/>}/><StatCard label="Milestones done" value={stats.milestones} note="Across all projects" icon={<Check size={18}/>}/></div>
    <section className="panel project-form-panel"><div className="project-section-heading"><div><div className="section-eyebrow">PROJECT PLANNER</div><h3>{editing?'Update project':'Add a project'}</h3><p>Start with a clear scope, then break the work into small milestones.</p></div>{editing&&<button className="button button-ghost" onClick={()=>{setEditing(null);setDraft(blank)}} type="button">Cancel edit</button>}</div>
      <form className="project-form" onSubmit={saveProject}>
        <label className="field"><span>Project name *</span><input required maxLength={120} value={draft.title} onChange={e=>setDraft(v=>({...v,title:e.target.value}))} placeholder="e.g. E-commerce order management"/></label>
        <label className="field"><span>Technology / stack *</span><input required maxLength={80} value={draft.technology} onChange={e=>setDraft(v=>({...v,technology:e.target.value}))} placeholder="Java, Spring Boot, MySQL"/></label>
        <label className="field project-span"><span>Description</span><textarea maxLength={1000} rows={2} value={draft.description} onChange={e=>setDraft(v=>({...v,description:e.target.value}))} placeholder="What are you building and what will it demonstrate?"/></label>
        <label className="field"><span>Repository URL</span><input type="url" maxLength={500} value={draft.repositoryUrl} onChange={e=>setDraft(v=>({...v,repositoryUrl:e.target.value}))} placeholder="https://github.com/…"/></label>
        <label className="field"><span>Target date</span><input type="date" value={draft.targetDate} onChange={e=>setDraft(v=>({...v,targetDate:e.target.value}))}/></label>
        <label className="field"><span>Status</span><select value={draft.status} onChange={e=>setDraft(v=>({...v,status:e.target.value as Project['status']}))}>{Object.entries(statusLabel).map(([key,label])=><option key={key} value={key}>{label}</option>)}</select></label>
        <div className="project-span project-form-actions"><button className="button button-primary" disabled={saving||projects.length>=30&&!editing}><Plus size={15}/>{saving?'Saving…':editing?'Save changes':'Create project'}</button><span>{projects.length}/30 projects used</span></div>
      </form>
    </section>
    <section className="project-list-section"><div className="project-section-heading"><div><div className="section-eyebrow">YOUR BUILD LOG</div><h3>Projects & milestones</h3></div><span className="project-count">{projects.length} {projects.length===1?'project':'projects'}</span></div>
      {!projects.length?<EmptyState title="Your project workspace is ready" description="Add your first project above, then create milestones to track your progress."/>: <div className="project-grid">{projects.map(p=><article className="panel project-card" key={p.id}>
        <div className="project-card-top"><span className={`project-status status-${p.status.toLowerCase().replace('_','-')}`}>{statusLabel[p.status]}</span><div className="project-card-actions"><button className="icon-button" title="Edit project" aria-label={`Edit ${p.title}`} onClick={()=>beginEdit(p)}>✎</button><button className="icon-button danger" title="Delete project" aria-label={`Delete ${p.title}`} onClick={()=>removeProject(p)}><Trash2 size={15}/></button></div></div>
        <h4>{p.title}</h4><span className="project-tech">{p.technology}</span>{p.description&&<p className="project-description">{p.description}</p>}
        <div className="project-progress-label"><span>Milestone progress</span><b>{p.completedMilestones}/{p.totalMilestones} · {p.progressPercent}%</b></div><div className="project-progress-track"><span style={{width:`${p.progressPercent}%`}}/></div>
        <div className="project-meta">{p.targetDate&&<span><CalendarDays size={13}/> Target {new Date(`${p.targetDate}T12:00:00`).toLocaleDateString()}</span>}{p.repositoryUrl&&<a href={p.repositoryUrl} target="_blank" rel="noreferrer"><Github size={13}/> Repository <ExternalLink size={12}/></a>}</div>
        <div className="project-milestones"><b>Milestones</b>{p.milestones.map(m=><div className={`project-milestone ${m.completed?'completed':''}`} key={m.id}><button type="button" className="milestone-check" aria-label={`${m.completed?'Reopen':'Complete'} ${m.title}`} onClick={()=>toggleMilestone(p.id,m)}>{m.completed&&<Check size={12}/>}</button><span>{m.title}</span><button type="button" className="milestone-remove" aria-label={`Remove ${m.title}`} onClick={()=>removeMilestone(p.id,m)}><Trash2 size={12}/></button></div>)}
          <form className="milestone-add" onSubmit={e=>{e.preventDefault();addMilestone(p.id)}}><input aria-label={`New milestone for ${p.title}`} maxLength={160} value={milestoneDraft[p.id]||''} onChange={e=>setMilestoneDraft(v=>({...v,[p.id]:e.target.value}))} placeholder="Add a milestone…"/><button className="button button-secondary button-small" disabled={!(milestoneDraft[p.id]||'').trim()}>Add</button></form>
        </div>
      </article>)}</div>}
    </section>
  </div>
}
