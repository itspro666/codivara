#!/usr/bin/env python3
"""Validate Codivara Ruby V67 authored content and execute reference specimens."""
from pathlib import Path
import re, json, hashlib, subprocess, tempfile, statistics
ROOT=Path(__file__).resolve().parents[1]
LIB=ROOT/'content/library/ruby'
folders=sorted(p for p in LIB.iterdir() if p.is_dir())
assert len(folders)==12, len(folders)
records=[]; seen=set(); smoke=[]
for folder in folders:
    for kind in ('reference','tutorial','interview'):
        p=folder/f'{kind}.md'; assert p.is_file(),p
        s=p.read_text(encoding='utf-8'); words=re.findall(r"\b[\w'-]+\b",s)
        assert len(words)>=400,(p,len(words))
        assert s.count('```')%2==0,p
        assert 'Status: DRAFT' in s and 'Publication: NOT_PUBLISHED' in s,p
        assert 'PENDING_INDEPENDENT_CLAIM_TO_SOURCE_REVIEW' in s,p
        assert '## Source research' in s,p
        assert len(re.findall(r'^- \[.+\]\(https://',s,re.M))>=2,p
        records.append({'path':str(p.relative_to(ROOT)),'words':len(words),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
    s=(folder/'reference.md').read_text(encoding='utf-8')
    blocks=re.findall(r'```ruby\n(.*?)\n```',s,re.S); assert blocks,folder
    digest=hashlib.sha256(blocks[0].encode()).hexdigest(); assert digest not in seen,(seen.get(digest),folder.name); seen.add(digest)
    with tempfile.TemporaryDirectory() as td:
        src=Path(td)/'specimen.rb'; src.write_text(blocks[0],encoding='utf-8')
        syn=subprocess.run(['ruby','-c',str(src)],capture_output=True,text=True)
        assert syn.returncode==0,(folder.name,syn.stderr)
        run=subprocess.run(['ruby',str(src)],capture_output=True,text=True,timeout=20)
        assert run.returncode==0,(folder.name,run.stderr)
        smoke.append({'topic':folder.name,'syntax':'PASS','runtime':'PASS','stdout':run.stdout[:1000]})
counts=[r['words'] for r in records]
report={'result':'PASS','runtime':subprocess.run(['ruby','--version'],capture_output=True,text=True).stdout.strip(),'topics':12,'records':len(records),'min_words':min(counts),'median_words':statistics.median(counts),'total_words':sum(counts),'duplicate_reference_examples':0,'syntax_passed':12,'runtime_passed':12,'smoke_tests':smoke,'limitations':['Ruby 3.3.8 CLI only; other Ruby versions and implementations not tested.','Bundler, native extensions, framework integration and deployment not tested.','No trusted-runner certification.','Independent claim-to-source, version/platform, licensing and editorial review pending.','All records remain DRAFT and NOT_PUBLISHED.']}
out=ROOT/'docs/RUBY_TRACK_VALIDATION_V67.json'; out.write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(json.dumps({k:report[k] for k in ('result','runtime','topics','records','min_words','median_words','total_words','duplicate_reference_examples','syntax_passed','runtime_passed')},indent=2))
