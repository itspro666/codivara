#!/usr/bin/env python3
"""Validate V55 Go tutorial/interview authoring and UPDATE-only migration shape.

Static checks only: no MySQL/Flyway or trusted-runner execution is performed.
"""
from __future__ import annotations
import json, re, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
LIB=ROOT/'content/library/go'
MIG=ROOT/'backend/src/main/resources/db/migration/V43__author_go_tutorials_and_interviews.sql'
CAT=json.loads((ROOT/'content/source-catalogue.json').read_text())
GO=next(x for x in CAT['languages'] if x['slug']=='go')

def fail(s):
    print('FAIL:',s); sys.exit(1)

def split(sql):
    out=[]; start=0; quote=None; i=0
    while i<len(sql):
        c=sql[i]
        if quote:
            if c==quote:
                if i+1<len(sql) and sql[i+1]==quote: i+=1
                else: quote=None
            elif c=='\\': i+=1
        else:
            if c in "'\"`": quote=c
            elif c==';': out.append(sql[start:i].strip()); start=i+1
        i+=1
    if quote: fail('unterminated SQL quote')
    if sql[start:].strip(): out.append(sql[start:].strip())
    return [x for x in out if x]

if len(GO['topics'])!=12: fail('Go catalogue topic count changed')
updates=[]
for t in GO['topics']:
    d=LIB/t['slug']
    for kind in ('tutorial','interview'):
        p=d/(kind+'.md')
        if not p.exists(): fail(f'missing {p}')
        txt=p.read_text()
        if '\nStatus: DRAFT\n' not in txt: fail(f'{p}: not DRAFT')
        if 'PENDING_INDEPENDENT_REVIEW' not in txt: fail(f'{p}: independent review gate missing')
        if 'PENDING_TRUSTED_RUNNER' not in txt and kind=='tutorial': fail(f'{p}: trusted runner gate missing')
        if '## Guided investigation' not in txt and kind=='tutorial': fail(f'{p}: topic-specific lab steps missing')
        if '## Evaluation rubric' not in txt and kind=='interview': fail(f'{p}: interview rubric missing')
        if len(txt)<1800: fail(f'{p}: suspiciously short content ({len(txt)})')
        if 'Demonstrate the central contract of' in txt or 'A technically strong answer distinguishes' in txt: fail(f'{p}: generic scaffold remains')
    # Check reference code exists and local example is preserved.
    if not (ROOT/'content/examples/go'/t['slug']/'go.mod').exists(): fail('missing go.mod for '+t['slug'])

if not MIG.exists(): fail('V43 migration missing')
sql=MIG.read_text()
sql=re.sub(r'(?m)^\s*--.*$', '', sql)
stmts=split(sql)
if len(stmts)!=49: fail(f'expected 49 statements incl SET NAMES, got {len(stmts)}')
if not re.search(r'(?im)^SET\s+NAMES\s+utf8mb4\s*;',sql): fail('missing SET NAMES')
counts={'tutorials':0,'interview_questions':0,'learning_content_sources':0}
for s in stmts:
    if re.match(r'(?is)^SET\s+NAMES\b',s): continue
    m=re.match(r'(?is)^UPDATE\s+(tutorials|interview_questions|learning_content_sources)\b',s)
    if not m: fail('non-UPDATE statement: '+s[:80])
    table=m.group(1); counts[table]+=1
    if table=='tutorials':
        if not re.search(r"x\.status\s*=\s*'DRAFT'",s,re.I) or not re.search(r"x\.review_status\s*=\s*'DRAFT'",s,re.I): fail('tutorial update missing draft guards')
        if re.search(r"x\.status\s*=\s*'PUBLISHED'|x\.review_status\s*=\s*'VERIFIED'",s,re.I): fail('tutorial promotion found')
    elif table=='interview_questions':
        if not re.search(r"x\.status\s*=\s*'DRAFT'",s,re.I) or not re.search(r"x\.review_status\s*=\s*'DRAFT'",s,re.I): fail('interview update missing draft guards')
        if re.search(r"x\.status\s*=\s*'PUBLISHED'|x\.review_status\s*=\s*'VERIFIED'",s,re.I): fail('interview promotion found')
    else:
        if not re.search(r"s\.source_review_status\s*=\s*'PENDING'",s,re.I) or not re.search(r"WHERE[\s\S]*s\.source_review_status\s*=\s*'PENDING'",s,re.I): fail('source update does not guard and preserve pending review')
if counts!={'tutorials':12,'interview_questions':12,'learning_content_sources':24}:
    fail(f'update counts differ: {counts}')
manifest=json.loads((ROOT/'content/go-tutorial-interview-revision-v1.json').read_text())
if manifest['contentRecordsRevised']!=24 or manifest['publicationStatus']!='DRAFT': fail('manifest mismatch')
print('PASS Go tutorial/interview content: 12 topics / 24 substantive DRAFT records')
print('PASS V43 static migration: 48 UPDATE statements + SET NAMES; content DRAFT guards and source PENDING guards')
print('NOTE: static validation only; no MySQL/Flyway, trusted runner or independent editorial review was performed.')
