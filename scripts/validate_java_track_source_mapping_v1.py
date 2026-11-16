#!/usr/bin/env python3
"""Static gate for Java 21 Session 1 authored material. Never runs Java or MySQL."""
from __future__ import annotations
import hashlib,json,re
from collections import Counter
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
MAP=ROOT/'content/java-track-source-mapping-v1.json'
CAT=ROOT/'content/source-catalogue.json'
MIG=ROOT/'backend/src/main/resources/db/migration/V41__author_java_learning_track.sql'
EVIDENCE=ROOT/'content/java-track-execution-evidence-v1.json'
LIB=ROOT/'content/library/java'
KINDS=('reference','tutorial','interview')
def fail(s): raise SystemExit('FAIL: '+s)
def split_sql(sql):
    sql=re.sub(r'(?m)^\s*--.*$','',sql)
    out=[]; start=0; i=0; quote=None
    while i<len(sql):
        c=sql[i]; n=sql[i+1] if i+1<len(sql) else ''
        if quote:
            if c==quote:
                if n==quote: i+=1
                else: quote=None
            elif c=='\\' and quote in ("'",'"'): i+=1
        else:
            if c in ("'",'"','`'): quote=c
            elif c==';':
                q=sql[start:i].strip()
                if q: out.append(q)
                start=i+1
        i+=1
    if quote: fail('unclosed SQL quote')
    if sql[start:].strip(): out.append(sql[start:].strip())
    return out
source=json.loads(MAP.read_text(encoding='utf-8'))
cat=json.loads(CAT.read_text(encoding='utf-8'))
evidence=json.loads(EVIDENCE.read_text(encoding='utf-8'))
if source.get('revision')!='java-track-source-mapping-v1' or source.get('topicCount')!=12: fail('source map metadata invalid')
if source.get('status')!='SOURCE_SECTIONS_CHECKED_EDITORIAL_REVIEW_PENDING': fail('editorial review status was changed')
java=next((x for x in cat['languages'] if x['slug']=='java'),None)
if not java or set(source['topics'])!={t['slug'] for t in java['topics']}: fail('source map does not match Java topic inventory')
refs=0
for topic in java['topics']:
    slug=topic['slug']; rr=source['topics'][slug]
    if not rr: fail(f'no references: {slug}')
    sr=topic['sourceReview']
    expected=[{'title':r['title'],'url':r['url'],'section':r['section']} for r in rr]
    if sr.get('status')!=source['status'] or sr.get('references')!=expected: fail(f'catalogue source refs mismatch: {slug}')
    texts={}
    for kind in KINDS:
        p=LIB/slug/f'{kind}.md'; txt=p.read_text(encoding='utf-8'); texts[kind]=txt
        if 'Status: DRAFT' not in txt or 'NOT_PUBLISHED' not in txt: fail(f'publication status invalid: {p}')
        if 'PENDING_INDEPENDENT_REVIEW' not in txt or 'PENDING_TRUSTED_RUNNER' not in txt: fail(f'release gate marker missing: {p}')
        if '## Source sections checked' not in txt or len(txt.split())<120: fail(f'content too short or source list missing: {p}')
        for r in rr:
            if f"[{r['title']}]({r['url']})" not in txt or r['section'] not in txt: fail(f'citation missing: {p}')
        for marker in ('Demonstrate the central contract of','Use the companion lab as a starting point','A complete answer must also state the pinned version/host assumptions'):
            if marker in txt: fail(f'old scaffold remains: {p}')
    code=re.search(r'```java\n(.*?)\n```',texts['reference'],re.S)
    if not code: fail(f'example missing: {slug}')
    digest=hashlib.sha256(code.group(1).encode()).hexdigest()
    dm=re.search(r'Code SHA-256: `([0-9a-f]{64})`',texts['reference'])
    if not dm or dm.group(1)!=digest: fail(f'code hash mismatch: {slug}')
    for kind in ('tutorial','interview'):
        cm=re.search(r'```java\n(.*?)\n```',texts[kind],re.S)
        if not cm or cm.group(1)!=code.group(1): fail(f'sample differs in {kind}: {slug}')
    refs+=len(rr)
if refs!=30: fail(f'expected 30 exact source refs, got {refs}')
if evidence.get('status')!='LOCAL_EXECUTION_EVIDENCE_ONLY' or evidence.get('passedLocalExamples')!=12 or evidence.get('totalExamples')!=12 or evidence.get('publicationEligible') is not False: fail('Java local evidence must show 12/12 and remain non-publication evidence')
if evidence.get('trustedRunnerExecution')!='PENDING_FOR_ALL_CODE_BEARING_RECORDS': fail('Java trusted-runner gate was incorrectly closed')
for slug,item in evidence.get('results',{}).items():
    sample=(LIB/slug/'reference.md').read_text(encoding='utf-8')
    code=re.search(r'```java\n(.*?)\n```',sample,re.S)
    if not code or hashlib.sha256(code.group(1).encode()).hexdigest()!=item.get('sha256') or item.get('compileExitCode')!=0 or item.get('exitCode')!=0 or item.get('executionStatus')!='PASSED_LOCAL_JDK_21_ONLY': fail(f'Java local execution evidence mismatch: {slug}')
statements=split_sql(MIG.read_text(encoding='utf-8'))
if len(statements)!=73: fail(f'expected 73 SQL statements after comment stripping, got {len(statements)}')
if not re.fullmatch(r'(?is)SET\s+NAMES\s+utf8mb4',statements[0]): fail('charset setup missing')
counts=Counter()
for st in statements[1:]:
    m=re.match(r'(?is)^UPDATE\s+(language_reference_articles|tutorials|interview_questions|learning_content_sources)\b',st)
    if not m: fail('non-UPDATE statement in V41')
    table=m.group(1).lower(); counts[table]+=1
    if re.search(r"(?:x\.status|x\.review_status|s\.source_review_status)\s*=\s*'(?:PUBLISHED|VERIFIED)'",st,re.I): fail('V41 attempts publication/source promotion')
    if table=='learning_content_sources':
        if "s.source_review_status='PENDING'" not in st or 's.source_reviewed_by=NULL' not in st or 's.source_reviewed_at=NULL' not in st: fail('source status not held pending')
        if "s.source_url='https://docs.oracle.com/javase/specs/jls/se21/html/index.html'" not in st: fail('source update not identity-scoped to original Java source')
    else:
        if "l.slug='java'" not in st or "x.status='DRAFT'" not in st or "x.review_status='DRAFT'" not in st or 'AND x.slug=' not in st: fail('content update missing exact draft guards')
if counts!=Counter({'language_reference_articles':12,'tutorials':12,'interview_questions':12,'learning_content_sources':36}): fail(f'update counts mismatch: {counts}')
print('PASS Java source map: 12/12 topics; 30 official Java SE 21 sections checked')
print('PASS content: 36 topic-specific DRAFT records; matching examples, citations and hashes')
print('PASS local execution: 12/12 examples compile and run on OpenJDK 21; local-only evidence, not trusted-runner approval')
print('PASS V41 static migration: 73 statements; 36 content + 36 source updates; UPDATE-only and guarded')
print('OPEN: trusted runner, independent editorial review and live MySQL/Flyway; local JDK tests are not runner approval')
