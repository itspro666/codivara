import { Fragment } from 'react'
export default function MarkdownView({source}:{source:string}){
 const lines=(source||'').replace(/\r\n/g,'\n').split('\n');const nodes:any[]=[];let paragraph:string[]=[];let list:string[]=[];let code:string[]=[];let inCode=false
 const flushParagraph=()=>{if(paragraph.length){nodes.push(<p key={`p${nodes.length}`}>{paragraph.join(' ')}</p>);paragraph=[]}}
 const flushList=()=>{if(list.length){nodes.push(<ul key={`ul${nodes.length}`}>{list.map((x,i)=><li key={i}>{x}</li>)}</ul>);list=[]}}
 const flushCode=()=>{nodes.push(<pre className="markdown-code" key={`c${nodes.length}`}><code>{code.join('\n')}</code></pre>);code=[]}
 lines.forEach((line,i)=>{
  if(line.trim().startsWith('```')){flushParagraph();flushList();if(inCode)flushCode();inCode=!inCode;return}
  if(inCode){code.push(line);return}
  const heading=line.match(/^(#{1,4})\s+(.+)$/)
  if(heading){flushParagraph();flushList();const Tag=`h${heading[1].length}` as 'h1'|'h2'|'h3'|'h4';nodes.push(<Tag key={`h${i}`}>{heading[2]}</Tag>);return}
  if(/^\s*[-*]\s+/.test(line)){flushParagraph();list.push(line.replace(/^\s*[-*]\s+/,''));return}
  if(!line.trim()){flushParagraph();flushList();return}
  flushList();paragraph.push(line.trim())
 })
 flushParagraph();flushList();if(inCode)flushCode()
 return <div className="markdown-view">{nodes.map((node,i)=><Fragment key={i}>{node}</Fragment>)}</div>
}
