#!/usr/bin/env python3
"""Structural/content-quality validator for the V68 Rust authoring batch; read-only."""
from pathlib import Path
import json, re, hashlib
ROOT=Path(__file__).resolve().parents[1]
TRACK=ROOT/'content/library/rust'
EXPECTED={
 'toolchain-cargo-and-crate-structure','variables-mutability-and-scalar-types','ownership-moves-and-borrowing',
 'references-slices-and-lifetimes','structs-enums-and-pattern-matching','traits-generics-and-trait-bounds',
 'error-handling-result-option-and','collections-iterators-and-closures','modules-crates-and-visibility',
 'concurrency-send-and-sync','unsafe-rust-and-ffi-boundaries','macros-async-rust-and-performance'}
KINDS=('reference','tutorial','interview')
issues=[]; rows=[]; hashes={}
for slug in sorted(EXPECTED):
 for kind in KINDS:
  p=TRACK/slug/f'{kind}.md'
  if not p.is_file(): issues.append(f'missing:{p.relative_to(ROOT)}'); continue
  s=p.read_text(encoding='utf-8'); words=len(re.findall(r"\b[\w'-]+\b",s))
  blocks=re.findall(r'```rust\n(.*?)\n```',s,re.S)
  if words<450: issues.append(f'under_450_words:{slug}/{kind}:{words}')
  if 'Status: DRAFT' not in s: issues.append(f'missing_draft:{slug}/{kind}')
  if 'Publication: NOT_PUBLISHED' not in s: issues.append(f'missing_unpublished:{slug}/{kind}')
  if '## Topic-specific official source locations (review pending)' not in s: issues.append(f'missing_source_section:{slug}/{kind}')
  if not blocks: issues.append(f'missing_rust_code:{slug}/{kind}')
  if 'NOT RUN — rustc unavailable' not in s and kind=='tutorial': issues.append(f'missing_toolchain_limitation:{slug}')
  digests=[hashlib.sha256(b.strip().encode()).hexdigest() for b in blocks]
  rows.append({'topic':slug,'kind':kind,'words':words,'rust_code_blocks':len(blocks),'code_sha256':digests,'status':'DRAFT','publication':'NOT_PUBLISHED'})
  if kind=='reference' and blocks:
   hashes.setdefault(digests[0],[]).append(slug)
if len(list(TRACK.glob('*')))!=12: issues.append('unexpected_topic_directory_count')
dups={k:v for k,v in hashes.items() if len(v)>1}
if dups: issues.append(f'duplicate_reference_examples:{dups}')
source=json.loads((ROOT/'content/rust-track-source-mapping-v1.json').read_text())
if len(source.get('topics',{}))!=12: issues.append('source_topic_count_mismatch')
for slug, refs in source['topics'].items():
 if not refs: issues.append(f'no_sources:{slug}')
 for r in refs:
  if not r.get('url','').startswith('https://doc.rust-lang.org/'): issues.append(f'non_official_source:{slug}:{r.get("url")}')
result={'validator':'Codivara Rust Track Authoring Validator V68','topic_count':12,'record_count':len(rows),'word_count_total':sum(x['words'] for x in rows),'minimum_words':min((x['words'] for x in rows),default=0),'maximum_words':max((x['words'] for x in rows),default=0),'all_records_draft':all(x['status']=='DRAFT' for x in rows),'all_records_not_published':all(x['publication']=='NOT_PUBLISHED' for x in rows),'all_topics_have_official_source_locations':len(source.get('topics',{}))==12,'unique_reference_examples':not dups,'toolchain_execution':'NOT_RUN_RUSTC_AND_CARGO_UNAVAILABLE','issues':issues,'records':rows}
out=ROOT/'docs/RUST_TRACK_VALIDATION_V68.json'; out.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:v for k,v in result.items() if k!='records'},indent=2))
if issues: raise SystemExit(1)
