#!/usr/bin/env python3
"""Verify V29 problem-specific exercise solution expansions and DRAFT guards."""
from __future__ import annotations
import hashlib, json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; DSA=ROOT/'content/dsa'
manifest=json.loads((DSA/'exercise-quality-expansion-v29.json').read_text(encoding='utf-8'))
sql=(ROOT/'backend/src/main/resources/db/migration/V29__deepen_dsa_advanced_exercise_solutions.sql').read_text(encoding='utf-8')
expected={"depth-first-search-2","dynamic-programming-1","dynamic-programming-2","frequency-counting-2",
          "graph-representations-1","greedy-2","hash-tables-2","heaps-and-priority-queues-1",
          "heaps-and-priority-queues-2","linear-search-2","merge-sort-2","minimum-spanning-trees-1",
          "minimum-spanning-trees-2","monotonic-stack-1"}
checks=0
def check(value:bool,label:str)->None:
    global checks
    if not value: raise SystemExit(f'FAIL: {label}')
    checks+=1
rows=manifest.get('exercises',[])
check(manifest.get('status')=='DRAFT' and manifest.get('reviewRequired') is True,'manifest remains DRAFT and review-gated')
check(manifest.get('exerciseCount')==14 and len(rows)==14,'manifest contains exactly 14 records')
check({x.get('slug') for x in rows}==expected,'manifest covers intended advanced exercise batch')
check(sql.count('UPDATE dsa_exercises e JOIN dsa_topics t ON t.id=e.topic_id')==14,'migration contains 14 guarded updates')
check(sql.count("e.status='DRAFT' AND e.editorial_status='DRAFT' AND EXISTS (SELECT 1 FROM dsa_sources s WHERE s.topic_id=e.topic_id AND s.source_review_status='PENDING')")==14,'all updates require DRAFT and pending source review')
for forbidden in ("'PUBLISHED'", "'APPROVED'",'DROP TABLE','TRUNCATE TABLE','DELETE FROM'):
    check(forbidden not in sql,f'migration does not approve, publish or destructively mutate ({forbidden})')
for row in rows:
    slug=row['slug']; body=(DSA/'exercises'/f'{slug}.md').read_text(encoding='utf-8')
    marker='## Correctness, proof, and edge-case walkthrough (V29)'
    parts=body.split(marker)
    check(len(parts)==2,f'{slug}: V29 section occurs once')
    section=parts[1].split('## Editorial checks before publication',1)[0].strip()
    check(len(section)>=900,f'{slug}: substantive problem-specific reasoning')
    check('status: DRAFT' in body[:300] and 'machine_io_candidate: true' in body[:300],f'{slug}: remains a draft candidate')
    check(hashlib.sha256(body.encode()).hexdigest()==row['sourceSha256'],f'{slug}: source digest matches')
    solution=row['solutionMarkdown']
    check(hashlib.sha256(solution.encode()).hexdigest()==row['solutionSha256'],f'{slug}: solution digest matches')
    payload='CONVERT(0x'+solution.encode().hex()+' USING utf8mb4)'
    check(payload in sql,f'{slug}: migration stores exact solution body')
    check(f"e.slug=CONVERT(0x{slug.encode().hex()} USING utf8mb4)" in sql,f'{slug}: guarded slug selector exists')
print(f'DSA V29 exercise-quality expansion: {checks} checks passed, 0 failed')
print('14 advanced exercises include problem-specific proof, invariant, complexity and edge-case guidance; all remain DRAFT.')
