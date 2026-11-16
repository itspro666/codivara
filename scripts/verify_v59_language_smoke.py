#!/usr/bin/env python3
"""V59 rerun of syntax smoke checks for generated starter examples; not topic-level or trusted-runner evidence."""
from pathlib import Path
import re, subprocess, tempfile, json, shutil, hashlib
ROOT=Path(__file__).resolve().parents[1]
LANGS=['cpp','dart','kotlin','php','ruby','rust','swift']
TOOLS={'cpp':'g++','dart':'dart','kotlin':'kotlinc','php':'php','ruby':'ruby','rust':'rustc','swift':'swiftc'}
def code(p):
 m=re.search(r'```[^\n]*\n(.*?)\n```',p.read_text(encoding='utf-8'),re.S); return m.group(1) if m else None
results={}
for lang in LANGS:
 tool=TOOLS[lang]; paths=sorted((ROOT/'content/library'/lang).glob('*/reference.md'))
 if not shutil.which(tool):
  results[lang]={'status':'NOT_RUN_TOOLCHAIN_UNAVAILABLE','tool':tool,'checked':0}; print(f'{lang}: NOT RUN (toolchain unavailable)'); continue
 failures=[]; checked=0
 with tempfile.TemporaryDirectory(prefix='codivara-v59-') as td:
  d=Path(td)
  if lang=='kotlin':
   srcs=[]
   for i,p in enumerate(paths):
    c=code(p)
    if c is None: failures.append(p.parent.name); continue
    f=d/f'Topic{i}.kt'; f.write_text(f'package smoke.topic{i}\n'+c,encoding='utf-8'); srcs.append(str(f)); checked+=1
   cmd=[tool,*srcs,'-d',str(d/'smoke.jar')]
   r=subprocess.run(cmd,capture_output=True,text=True,timeout=150)
   if r.returncode: failures.append({'batch':'all','stderr':r.stderr[-5000:]})
  elif lang=='swift':
   # Parse each single-file example independently; top-level code is valid in a script file.
   for i,p in enumerate(paths):
    c=code(p)
    if c is None: failures.append(p.parent.name); continue
    f=d/f'Topic{i}.swift'; f.write_text(c,encoding='utf-8')
    r=subprocess.run([tool,'-frontend','-parse',str(f)],capture_output=True,text=True,timeout=40)
    if r.returncode: failures.append({'topic':p.parent.name,'stderr':r.stderr[-1500:]})
    checked+=1
  else:
   for p in paths:
    c=code(p)
    if c is None: failures.append({'topic':p.parent.name,'error':'missing code block'}); continue
    ext={'cpp':'cpp','php':'php','ruby':'rb'}[lang]; f=d/(p.parent.name+'.'+ext); f.write_text(c,encoding='utf-8')
    cmd={'cpp':[tool,'-std=c++20','-Wall','-Wextra','-Wpedantic','-fsyntax-only',str(f)],'php':[tool,'-l',str(f)],'ruby':[tool,'-c',str(f)]}[lang]
    r=subprocess.run(cmd,capture_output=True,text=True,timeout=40)
    if r.returncode: failures.append({'topic':p.parent.name,'stderr':r.stderr[-1500:]})
    checked+=1
 status='PASS_LOCAL_SYNTAX_SMOKE_ONLY' if not failures else 'FAIL'
 results[lang]={'status':status,'tool':tool,'checked':checked,'failed':failures}
 print(f'{lang}: {checked}/12 syntax checks; {status}')
(ROOT/'content/v59-language-smoke-evidence.json').write_text(json.dumps({'scope':'Generated starter snippets only; syntax smoke checks do not establish topic-level correctness, runtime behavior or trusted-runner evidence.','results':results},indent=2)+'\n')
if any(v['status']=='FAIL' for v in results.values()): raise SystemExit(1)
