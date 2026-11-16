#!/usr/bin/env python3
"""Current Session 1 validation for C++, Dart, Kotlin, PHP, Ruby, Rust, Swift.

Supersedes the V58-era structural assumptions while preserving the immutable
V46 migration checks. Does not inspect environment files or claim runtime,
source, editorial, legal or trusted-runner approval.
"""
from pathlib import Path
import json,re,sys
ROOT=Path(__file__).resolve().parents[1]
TRACKS=['cpp','dart','kotlin','php','ruby','rust','swift']
cat=json.loads((ROOT/'content/source-catalogue.json').read_text(encoding='utf-8'))
langs={x['slug']:x for x in cat['languages']}
errors=[]; checked=0; counts={}
for lang in TRACKS:
    row=langs[lang]
    mp=json.loads((ROOT/'content'/f'{lang}-track-source-mapping-v1.json').read_text(encoding='utf-8'))
    rv=json.loads((ROOT/'content'/f'{lang}-track-revision-v1.json').read_text(encoding='utf-8'))
    if mp.get('topicCount')!=12 or len(mp.get('topics',{}))!=12: errors.append(f'{lang}: source map count mismatch')
    if rv.get('contentRecordsAuthored')!=36 or rv.get('publicationStatus')!='NOT_PUBLISHED': errors.append(f'{lang}: revision metadata mismatch')
    lang_checked=0
    for t in row['topics']:
        slug=t['slug']; d=ROOT/'content/library'/lang/slug
        for kind in ['reference','tutorial','interview']:
            p=d/(kind+'.md')
            if not p.is_file(): errors.append(f'missing {p.relative_to(ROOT)}'); continue
            body=p.read_text(encoding='utf-8')
            words=len(re.findall(r"\b\w+\b",body))
            if words<90: errors.append(f'too short {p.relative_to(ROOT)}: {words} words')
            if 'Status: DRAFT' not in body or 'Publication: NOT_PUBLISHED' not in body: errors.append(f'publication marker missing {p.relative_to(ROOT)}')
            if 'source' not in body.lower(): errors.append(f'source section missing {p.relative_to(ROOT)}')
            if kind=='tutorial' and len(re.findall(r'^## ',body,re.M))<4: errors.append(f'tutorial structure too shallow {p.relative_to(ROOT)}')
            if kind=='interview' and not any(x in body.lower() for x in ['evaluation rubric','self-assessment rubric','testing and review rubric','strong-answer points','strong answer']): errors.append(f'interview rubric missing {p.relative_to(ROOT)}')
            checked+=1; lang_checked+=1
    counts[lang]=lang_checked
mig=ROOT/'backend/src/main/resources/db/migration/V46__author_remaining_language_tracks.sql'
sql=mig.read_text(encoding='utf-8')
updates=len(re.findall(r'^UPDATE\s+',sql,re.M))
if updates!=252: errors.append(f'V46 expected 252 updates, got {updates}')
if re.search(r'^\s*(INSERT|DELETE|ALTER|DROP|CREATE)\b',sql,re.I|re.M): errors.append('V46 contains prohibited DDL/insert/delete')
if sql.count("AND x.status='DRAFT'")!=252 or sql.count("AND x.review_status='DRAFT'")!=252: errors.append('V46 does not guard all rows as DRAFT')
if 'SET NAMES utf8mb4;' not in sql: errors.append('V46 missing utf8mb4')
result={'validator':'Session 1 remaining tracks V74 structural validation','status':'PASS_STRUCTURAL_ONLY' if not errors else 'FAIL','checked_records':checked,'records_by_track':counts,'v46_guarded_updates':updates,'errors':errors,'scope':'structural and migration guard validation only'}
(ROOT/'docs/SESSION_1_REMAINING_TRACKS_VALIDATION_V74.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print(json.dumps(result,indent=2))
sys.exit(1 if errors else 0)
