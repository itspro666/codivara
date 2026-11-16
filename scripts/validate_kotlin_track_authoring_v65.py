#!/usr/bin/env python3
"""Structural validation plus explicitly scoped Kotlin 1.9 JVM smoke tests."""
from pathlib import Path
import re, json, hashlib, subprocess, tempfile, shutil
ROOT=Path(__file__).resolve().parents[1]
LIB=ROOT/'content/library/kotlin'
folders=sorted(p for p in LIB.iterdir() if p.is_dir())
assert len(folders)==12, len(folders)
records=[]; duplicate={}; dup=[]
for folder in folders:
    for kind in ('reference','tutorial','interview'):
        p=folder/f'{kind}.md'; assert p.is_file(), p
        s=p.read_text(encoding='utf-8'); words=re.findall(r"\b[\w'-]+\b",s)
        assert len(words)>=500,(p,len(words))
        assert len(re.findall(r'^```',s,re.M))%2==0,p
        assert 'Status: DRAFT' in s and 'Publication: NOT_PUBLISHED' in s,p
        assert 'PENDING_INDEPENDENT_REVIEW' in s and 'PENDING_INDEPENDENT_CLAIM_TO_SOURCE_REVIEW' in s,p
        assert len(re.findall(r'^- \[.+\]\(https://',s,re.M))>=2,p
        assert '## ' in s and len(re.findall(r'^## ',s,re.M))>=5,p
        records.append({'path':str(p.relative_to(ROOT)),'words':len(words),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
    s=(folder/'reference.md').read_text(encoding='utf-8')
    blocks=re.findall(r'```kotlin\n(.*?)\n```',s,re.S)
    assert blocks,folder
    digest=hashlib.sha256(blocks[0].strip().encode()).hexdigest()
    if digest in duplicate: dup.append((duplicate[digest],folder.name))
    else: duplicate[digest]=folder.name
assert not dup,dup
# Kotlin 1.9.0 is installed; compile/run compatible, self-contained examples only.
compiler=shutil.which('kotlinc'); java=shutil.which('java'); assert compiler and java
skip={
 'coroutines-cancellation-and-structured-concurrency':'Requires kotlinx-coroutines dependency; no standalone dependency resolution assumed.',
 'toolchain-syntax-and-kotlin-project-model':'This is a Gradle Kotlin DSL build file, not a Kotlin source file.',
 'multiplatform-source-sets-and-tooling':'Expect/actual source-set compilation requires a configured multiplatform Gradle build.'
}
smoke=[]
with tempfile.TemporaryDirectory(prefix='codivara-kotlin-v65-') as td:
    td=Path(td); srcs=[]; eligible=[]
    for folder in folders:
        if folder.name in skip:
            smoke.append({'topic':folder.name,'status':'NOT_RUN','reason':skip[folder.name]}); continue
        s=(folder/'reference.md').read_text(encoding='utf-8')
        code=re.findall(r'```kotlin\n(.*?)\n```',s,re.S)[0]
        src=td/(f'Topic{len(eligible)}.kt'); src.write_text(code,encoding='utf-8'); srcs.append(str(src)); eligible.append((folder.name,src.stem+'Kt'))
    jar=td/'kotlin-smoke.jar'
    c=subprocess.run([compiler,*srcs,'-include-runtime','-d',str(jar)],capture_output=True,text=True,timeout=90)
    assert c.returncode==0, c.stderr[-5000:]
    for name,facade in eligible:
        r=subprocess.run([java,'-cp',str(jar),facade],capture_output=True,text=True,timeout=10)
        smoke.append({'topic':name,'status':'PASS' if r.returncode==0 else 'RUN_FAIL','exit_code':r.returncode,'stdout':r.stdout[:1000],'stderr':r.stderr[-1000:]})
assert all(x['status']=='PASS' for x in smoke if x['status']!='NOT_RUN'),smoke
report={'validator':'validate_kotlin_track_authoring_v65.py','result':'PASS','topic_count':len(folders),'record_count':len(records),'min_words':min(x['words'] for x in records),'median_words':sorted(x['words'] for x in records)[len(records)//2],'duplicate_reference_examples':0,'compiler':'kotlinc-jvm 1.9.0','runtime':'OpenJDK 21.0.12','smoke_tests':smoke,'limitations':['Kotlin 1.9.0 smoke tests do not certify Kotlin 2.x baseline.','Coroutines sample not executed because kotlinx-coroutines dependency was not resolved.','Gradle DSL sample not executed as a standalone Kotlin program.','Multiplatform expect/actual sample not built through KMP Gradle plugin.','No independent source-claim or editorial review.','All records remain DRAFT and NOT_PUBLISHED.']}
out=ROOT/'docs/KOTLIN_TRACK_VALIDATION_V65.json'; out.write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
print(json.dumps({'result':'PASS','topics':len(folders),'records':len(records),'min_words':report['min_words'],'median_words':report['median_words'],'duplicate_examples':0,'smoke_passed':sum(x['status']=='PASS' for x in smoke),'not_run':sum(x['status']=='NOT_RUN' for x in smoke),'report':str(out.relative_to(ROOT))},indent=2))
