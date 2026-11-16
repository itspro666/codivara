#!/usr/bin/env python3
from pathlib import Path
import json,re,sys
ROOT=Path(__file__).resolve().parents[1]
TRACKS=['cpp','dart','kotlin','php','ruby','rust','swift']
cat=json.loads((ROOT/'content/source-catalogue.json').read_text())
langs={x['slug']:x for x in cat['languages']}
errors=[]; checked=0
for lang in TRACKS:
    row=langs[lang]
    mp=json.loads((ROOT/'content'/f'{lang}-track-source-mapping-v1.json').read_text())
    rv=json.loads((ROOT/'content'/f'{lang}-track-revision-v1.json').read_text())
    if mp['topicCount']!=12 or len(mp['topics'])!=12: errors.append(f'{lang}: source map count mismatch')
    if rv['contentRecordsAuthored']!=36 or rv['publicationStatus']!='NOT_PUBLISHED': errors.append(f'{lang}: revision metadata mismatch')
    for t in row['topics']:
        slug=t['slug']; d=ROOT/'content/library'/lang/slug
        for kind in ['reference','tutorial','interview']:
            p=d/(kind+'.md')
            if not p.is_file(): errors.append(f'missing {p}'); continue
            body=p.read_text(encoding='utf-8')
            if len(body)<1800: errors.append(f'too short {p}: {len(body)}')
            if 'Status: DRAFT' not in body or 'PENDING_INDEPENDENT_REVIEW' not in body or 'PENDING_TRUSTED_RUNNER' not in body: errors.append(f'status marker missing {p}')
            if t['title'] not in body: errors.append(f'topic title missing {p}')
            if kind=='tutorial' and all(x not in body for x in ['Verification matrix','Guided investigation','Evidence requirements']): errors.append(f'tutorial structure missing {p}')
            if kind=='interview' and 'Evaluation rubric' not in body: errors.append(f'interview rubric missing {p}')
            checked+=1
mig=ROOT/'backend/src/main/resources/db/migration/V46__author_remaining_language_tracks.sql'
sql=mig.read_text(encoding='utf-8')
updates=len(re.findall(r'^UPDATE\s+',sql,re.M))
if updates!=252: errors.append(f'V46 expected 252 updates, got {updates}')
if re.search(r'^\s*(INSERT|DELETE|ALTER|DROP|CREATE)\b',sql,re.I|re.M): errors.append('V46 contains prohibited DDL/insert/delete')
if sql.count("AND x.status='DRAFT'")!=252 or sql.count("AND x.review_status='DRAFT'")!=252: errors.append('V46 does not guard all rows as DRAFT')
if "SET NAMES utf8mb4;" not in sql: errors.append('V46 missing utf8mb4')
if any(p.name.startswith('.env') for p in ROOT.rglob('*') if p.is_file()): errors.append('project tree contains env file; do not package')
print(f'V58 validation: {checked}/252 content files checked; V46 {updates} guarded UPDATEs; {len(errors)} errors')
for e in errors: print('ERROR:',e)
sys.exit(1 if errors else 0)
