import { ArrowLeft, SearchX } from 'lucide-react'
import { Link } from 'react-router-dom'
export default function NotFoundPage(){return <div className="empty-state not-found"><div className="empty-icon"><SearchX size={25}/></div><div className="section-eyebrow">404 · PAGE NOT FOUND</div><h2>This page isn't in the atlas.</h2><p>The address may have changed, or the page may no longer be available.</p><Link className="button button-primary" to="/"><ArrowLeft size={15}/> Return to dashboard</Link></div>}
