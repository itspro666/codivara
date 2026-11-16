#!/usr/bin/env python3
"""Validate the SQL track's source-map structure without claiming editorial approval."""
from __future__ import annotations
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
MAP=ROOT/'content/sql-track-source-mapping-v1.json'
CAT=ROOT/'content/source-catalogue.json'
EXPECTED={
'relational-model-tables-and-sql-dialects','select-projection-filtering-and-ordering','null-semantics-and-three-valued-logic','joins-set-operations-and-relationships','aggregate-functions-group-by-and-having','subqueries-ctes-and-recursive-queries','insert-update-delete-and-merge','constraints-keys-and-data-integrity','transactions-isolation-and-locking','indexes-query-plans-and-optimization','views-procedures-triggers-and-functions','window-functions-and-analytical-queries'}
m=json.loads(MAP.read_text())
c=json.loads(CAT.read_text())
sql=next(x for x in c['languages'] if x['slug']=='sql')
assert m['topicCount']==12 and set(m['topics'])==EXPECTED
assert len(sql['topics'])==12
refs_total=0
for topic in sql['topics']:
 slug=topic['slug']; refs=m['topics'][slug]
 assert refs and topic['sourceReview']['references']==refs
 assert topic['sourceReview']['status']=='EXACT_OFFICIAL_SECTIONS_IDENTIFIED_AND_OPENED_EDITORIAL_REVIEW_PENDING'
 assert topic['sourceReview']['accessedOn']=='2026-11-15'
 assert all(r['url'].startswith('https://dev.mysql.com/doc/refman/8.4/en/') and r['section'] for r in refs)
 for kind in ('reference','tutorial','interview'):
  p=ROOT/'content/library/sql'/slug/f'{kind}.md'
  s=p.read_text()
  assert 'Status: DRAFT' in s, (p,'status')
  assert any(r['url'] in s for r in refs), (p,'source URL')
 refs_total += len(refs)
assert m['status']=='EXACT_OFFICIAL_SECTIONS_IDENTIFIED_AND_OPENED_EDITORIAL_REVIEW_PENDING'
assert 'MERGE' in ' '.join(m['limitations'])
print(f'PASS: 12/12 SQL topics mapped; {refs_total} official section references; 36/36 records remain DRAFT; no publication promotion.')
# The SELECT and NULL-semantics docs were initially authored in V50; the
# remaining ten were added in V42. Full 12-topic structure is checked by
# validate_sql_track_authored_v2.py. These checks do not grant editorial approval.
select_dir=ROOT/'content/library/sql/select-projection-filtering-and-ordering'
null_dir=ROOT/'content/library/sql/null-semantics-and-three-valued-logic'
for folder, requirements in [
 (select_dir, {
  'reference':['## Logical model','## Projection and aliases','## Filtering','## Ordering and deterministic pagination','## Boundary conditions and common defects'],
  'tutorial':['## Step 1','## Step 5','## Exercises','bound parameters'],
  'interview':['## Interview question','## Interview-ready answer','## Detailed answer','## Follow-up questions']}),
 (null_dir, {
  'reference':['## Meaning of NULL','## Three-valued predicate reasoning','## Aggregates and grouping','## Common defects'],
  'tutorial':['## Step 1','## Step 4','## Step 5','## Exercises'],
  'interview':['## Interview question','## Interview-ready answer','## Detailed answer','## Follow-up questions']})
]:
 for kind, markers in requirements.items():
  body=(folder/f'{kind}.md').read_text()
  assert all(marker in body for marker in markers), (folder.name,kind,'missing topic-specific section')
  assert 'Status: DRAFT' in body and 'PENDING_TRUSTED_RUNNER' in body, (folder.name,kind,'publication gates')
  assert 'A technically strong answer distinguishes' not in body and 'Demonstrate the central contract of' not in body
print('PASS: SQL source mapping 12/12; run validate_sql_track_authored_v2.py for all 12 substantive draft sets and V42 static checks; independent review/MySQL execution pending.')
