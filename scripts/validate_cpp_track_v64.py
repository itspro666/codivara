#!/usr/bin/env python3
"""Static validation for the Codivara C++ V64 first-draft authoring batch.

This validator reads only the C++ content tree and named V64 metadata/evidence files.
It does not inspect environment files, modify learning content, or execute code.
"""
from pathlib import Path
import hashlib, json, re
ROOT=Path(__file__).resolve().parents[1]
BASE=ROOT/'content/library/cpp'
KINDS=('reference','tutorial','interview')
EXPECTED={
 'compilation-translation-units-and-build-model','types-initialization-and-expressions',
 'references-pointers-and-object-lifetime','classes-constructors-destructors-and-raii',
 'inheritance-polymorphism-and-virtual-dispatch','templates-concepts-and-generic-programming',
 'stl-containers-iterators-and-algorithms','move-semantics-and-value-categories',
 'lambdas-ranges-and-modern-c-features','exceptions-error-handling-and-resource-safety',
 'concurrency-and-memory-model','undefined-behavior-optimization-and-tooling'
}
def digest(s): return hashlib.sha256(s.encode()).hexdigest()
def main():
 topics={p.name:p for p in BASE.iterdir() if p.is_dir()}
 assert set(topics)==EXPECTED, f'topic mismatch: {set(topics)^EXPECTED}'
 records=[]; code_hashes={}; failures=[]
 for slug,folder in sorted(topics.items()):
  per_kind=[]
  for kind in KINDS:
   p=folder/f'{kind}.md'
   if not p.is_file(): failures.append(f'missing {p.relative_to(ROOT)}'); continue
   s=p.read_text(encoding='utf-8')
   checks={
    'draft':'Status: DRAFT' in s,
    'not_published':'Publication: NOT_PUBLISHED' in s,
    'edition_pending':'PENDING_CLAUSE_BY_CLAUSE_C++20' in s,
    'editorial_pending':'PENDING_INDEPENDENT_REVIEW' in s,
    'n4860_link':'https://isocpp.org/files/papers/N4860.pdf' in s,
    'balanced_fences':s.count('```')%2==0,
    'source_map':'Source map (review pending)' in s,
   }
   for name,ok in checks.items():
    if not ok: failures.append(f'{p.relative_to(ROOT)}: {name}')
   blocks=re.findall(r'```cpp\n(.*?)\n```',s,re.S)
   if not blocks: failures.append(f'{p.relative_to(ROOT)}: no C++ specimen')
   code_hash=digest(blocks[0].strip()) if blocks else None
   per_kind.append(code_hash)
   records.append({'path':str(p.relative_to(ROOT)),'words':len(re.findall(r"\b[\w+#'-]+\b",s)),'code_sha256':code_hash,'checks':checks})
  if len(set(x for x in per_kind if x))!=1: failures.append(f'{slug}: examples differ across record kinds')
  if per_kind and per_kind[0]: code_hashes.setdefault(per_kind[0],[]).append(slug)
 duplicates={k:v for k,v in code_hashes.items() if len(v)>1}
 if duplicates: failures.append(f'cross-topic duplicate first examples: {duplicates}')
 result={'topics':len(topics),'records':len(records),'records_all_draft':all(r['checks']['draft'] for r in records),'records_all_unpublished':all(r['checks']['not_published'] for r in records),'unique_topic_examples':len(code_hashes),'cross_topic_duplicate_examples':duplicates,'minimum_words':min((r['words'] for r in records),default=0),'maximum_words':max((r['words'] for r in records),default=0),'failures':failures,'status':'PASS' if not failures else 'FAIL'}
 out=ROOT/'docs/CPP_TRACK_VALIDATION_V64.json'
 out.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
 print(json.dumps(result,indent=2))
 if failures: raise SystemExit(1)
if __name__=='__main__': main()
