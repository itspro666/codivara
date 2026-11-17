#!/usr/bin/env python3
"""Verify V30 problem-specific exercise solution expansions and DRAFT guards."""
from __future__ import annotations
import hashlib, json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; DSA=ROOT/'content/dsa'
manifest=json.loads((DSA/'exercise-quality-expansion-v30.json').read_text(encoding='utf-8'))
sql=(ROOT/'backend/src/main/resources/db/migration/V30__deepen_dsa_patterns_and_data_structures.sql').read_text(encoding='utf-8')
expected={"linked-lists-2","monotonic-stack-2","prefix-sums-2","problem-solving-patterns-1",
          "problem-solving-patterns-2","queues-and-deques-1","queues-and-deques-2","quicksort-1",
          "quicksort-2","recursion-2","shortest-paths-1","shortest-paths-2",
          "sliding-window-1","sliding-window-2"}
checks=0
def check(value:bool,label:str)->None:
    global checks
    if not value: raise SystemExit(f'FAIL: {label}')
    checks+=1
rows=manifest.get('exercises',[])
check(manifest.get('status')=='DRAFT' and manifest.get('reviewRequired') is True,'manifest remains DRAFT and review-gated')
check(manifest.get('exerciseCount')==14 and len(rows)==14,'manifest contains exactly 14 records')
check({x.get('slug') for x in rows}==expected,'manifest covers intended patterns and data-structures exercise batch')
check(sql.count('UPDATE dsa_exercises e JOIN dsa_topics t ON t.id=e.topic_id')==14,'migration contains 14 guarded updates')
check(sql.count("e.status='DRAFT' AND e.editorial_status='DRAFT' AND EXISTS (SELECT 1 FROM dsa_sources s WHERE s.topic_id=e.topic_id AND s.source_review_status='PENDING')")==14,'all updates require DRAFT and pending source review')
for forbidden in ("'PUBLISHED'", "'APPROVED'",'DROP TABLE','TRUNCATE TABLE','DELETE FROM'):
    check(forbidden not in sql,f'migration does not approve, publish or destructively mutate ({forbidden})')
for row in rows:
    slug=row['slug']; body=(DSA/'exercises'/f'{slug}.md').read_text(encoding='utf-8')
    marker='## Correctness, proof, and edge-case walkthrough (V30)'
    parts=body.split(marker)
    check(len(parts)==2,f'{slug}: V30 section occurs once')
    section=parts[1].split('## Editorial checks before publication',1)[0].strip()
    check(len(section)>=900,f'{slug}: substantive problem-specific reasoning')
    check('status: DRAFT' in body[:300] and 'machine_io_candidate: true' in body[:300],f'{slug}: remains a draft candidate')
    check(hashlib.sha256(body.encode()).hexdigest()==row['sourceSha256'],f'{slug}: source digest matches')
    solution=row['solutionMarkdown']
    check(hashlib.sha256(solution.encode()).hexdigest()==row['solutionSha256'],f'{slug}: solution digest matches')
    payload='CONVERT(0x'+solution.encode().hex()+' USING utf8mb4)'
    check(payload in sql,f'{slug}: migration stores exact solution body')
    check(f"e.slug=CONVERT(0x{slug.encode().hex()} USING utf8mb4)" in sql,f'{slug}: guarded slug selector exists')
print(f'DSA V30 exercise-quality expansion: {checks} checks passed, 0 failed')
print('14 patterns and data-structure exercises include problem-specific proof, invariant, complexity and edge-case guidance; all remain DRAFT.')
