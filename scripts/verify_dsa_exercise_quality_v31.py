#!/usr/bin/env python3
"""Verify V31 detailed exercise coverage and fail-closed DRAFT guards."""
from __future__ import annotations
import hashlib, json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; DSA=ROOT/'content/dsa'
manifest=json.loads((DSA/'exercise-quality-expansion-v31.json').read_text(encoding='utf-8'))
sql=(ROOT/'backend/src/main/resources/db/migration/V31__deepen_dsa_remaining_exercise_solutions.sql').read_text(encoding='utf-8')
expected={"sorting-fundamentals-1","sorting-fundamentals-2","stacks-2","strings-1","strings-2",
          "topological-sort-1","topological-sort-2","tree-traversals-1","tree-traversals-2",
          "tries-1","tries-2","two-pointers-2","union-find-1","union-find-2"}
checks=0
def check(value:bool,label:str)->None:
    global checks
    if not value: raise SystemExit(f'FAIL: {label}')
    checks+=1
rows=manifest.get('exercises',[])
check(manifest.get('status')=='DRAFT' and manifest.get('reviewRequired') is True,'manifest remains DRAFT and review-gated')
check(manifest.get('exerciseCount')==14 and len(rows)==14,'manifest contains exactly 14 records')
check({x.get('slug') for x in rows}==expected,'manifest covers intended remaining exercise batch')
check(sql.count('UPDATE dsa_exercises e JOIN dsa_topics t ON t.id=e.topic_id')==14,'migration contains 14 guarded updates')
check(sql.count("e.status='DRAFT' AND e.editorial_status='DRAFT' AND EXISTS (SELECT 1 FROM dsa_sources s WHERE s.topic_id=t.id AND s.source_review_status='PENDING')")==14,'all updates require DRAFT and related pending source review')
for forbidden in ("'PUBLISHED'", "'APPROVED'",'DROP TABLE','TRUNCATE TABLE','DELETE FROM'):
    check(forbidden not in sql,f'migration does not approve, publish or destructively mutate ({forbidden})')
for row in rows:
    slug=row['slug']; body=(DSA/'exercises'/f'{slug}.md').read_text(encoding='utf-8')
    marker='## Correctness, proof, and edge-case walkthrough (V31)'
    parts=body.split(marker)
    check(len(parts)==2,f'{slug}: V31 section occurs once')
    section=parts[1].split('## Editorial checks before publication',1)[0].strip()
    check(len(section)>=900,f'{slug}: substantive problem-specific reasoning')
    check('status: DRAFT' in body[:300] and 'machine_io_candidate: true' in body[:300],f'{slug}: remains a draft candidate')
    check(hashlib.sha256(body.encode()).hexdigest()==row['sourceSha256'],f'{slug}: source digest matches')
    solution=row['solutionMarkdown']
    check(hashlib.sha256(solution.encode()).hexdigest()==row['solutionSha256'],f'{slug}: solution digest matches')
    payload='CONVERT(0x'+solution.encode().hex()+' USING utf8mb4)'
    check(payload in sql,f'{slug}: migration stores exact solution body')
    check(f"e.slug=CONVERT(0x{slug.encode().hex()} USING utf8mb4)" in sql,f'{slug}: guarded slug selector exists')
check('digits are retained' in (DSA/'exercises/strings-1.md').read_text(encoding='utf-8') or 'whether digits are retained' in (DSA/'exercises/strings-1.md').read_text(encoding='utf-8'),'strings-1 documents unresolved digit-filtering contract question')
print(f'DSA V31 exercise-quality expansion: {checks} checks passed, 0 failed')
print('The final 14 executable exercises have problem-specific proof and edge-case guidance; all content remains DRAFT.')
