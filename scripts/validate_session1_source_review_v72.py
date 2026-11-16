#!/usr/bin/env python3
"""Validate V72 source-review coverage and Ruby curriculum/source version alignment."""
from pathlib import Path
import json, re, sys
ROOT = Path(__file__).resolve().parents[1]
errors=[]
manifest=json.loads((ROOT/'content/library-manifest.json').read_text())
batch=json.loads((ROOT/'docs/SESSION_1_CLAIM_SOURCE_REVIEW_BATCH_V72.json').read_text())
validation=json.loads((ROOT/'docs/SESSION_1_SOURCE_REVIEW_VALIDATION_V72.json').read_text())
ruby=json.loads((ROOT/'content/ruby-track-source-mapping-v1.json').read_text())
entries=batch['topics']
keys={(x['track'],x['topic_slug']) for x in entries}
if len(keys)!=len(entries): errors.append('duplicate topic review entry')
if len(entries)!=30: errors.append(f'expected 30 review entries, got {len(entries)}')
if len([x for x in entries if x.get('record_type','reference')=='reference'])!=30: errors.append('expected reference-only sample of 30')
if validation['sample_topics_reviewed']!=30: errors.append('validation topic count mismatch')
if validation['sample_reference_records_reviewed']!=30: errors.append('validation record count mismatch')
if validation['source_review_states_promoted']!=0: errors.append('source review states must remain unpromoted')
if validation['published_records']!=0: errors.append('published records must remain zero')
if manifest.get('content_records')!=540: errors.append('library manifest record count mismatch')
if ruby.get('sourceEdition','').find('Ruby 3.3')<0: errors.append('Ruby sourceEdition does not identify Ruby 3.3')
if '3.3.8' not in ruby.get('bodyVerification',''): errors.append('Ruby local runtime evidence missing')
for topic, refs in ruby['topics'].items():
    for ref in refs:
        url=ref.get('url','')
        if 'docs.ruby-lang.org/en/4.0/' in url: errors.append(f'Ruby 4.0 source URL remains in 3.3 track: {topic} {url}')
        if 'docs.ruby-lang.org/en/3.3/' in url and 'Ruby 3.3' not in ref.get('title',''):
            errors.append(f'Ruby version title mismatch: {topic} {ref.get("title")}')
for track_dir in (ROOT/'content/library').iterdir():
    if not track_dir.is_dir(): continue
    topics=sorted(p for p in track_dir.iterdir() if p.is_dir())
    if track_dir.name=='ruby' and len(topics)!=12: errors.append('Ruby topic count is not 12')
    for topic_dir in topics:
        for kind in ('reference','tutorial','interview'):
            p=topic_dir/f'{kind}.md'
            if not p.exists(): errors.append(f'missing record {p.relative_to(ROOT)}'); continue
            text=p.read_text(errors='replace')
            if not re.search(r'^Status:\s*DRAFT\s*$',text,re.M): errors.append(f'missing DRAFT marker: {p.relative_to(ROOT)}')
            if not re.search(r'^\s*-?\s*Publication:\s*NOT_PUBLISHED\s*$',text,re.M): errors.append(f'missing NOT_PUBLISHED marker: {p.relative_to(ROOT)}')
            if not re.search(r'^## .*?(source|sources|documentation|references)',text,re.M|re.I): errors.append(f'missing recognized source section: {p.relative_to(ROOT)}')
# Exact archive contents are audited by the checkpoint builder; this validator does not open env files.
result={'status':'PASS' if not errors else 'FAIL','review_entries':len(entries),'reviewed_topics':validation['sample_topics_reviewed'],'reviewed_reference_records':validation['sample_reference_records_reviewed'],'ruby_topic_source_version':'3.3','ruby_docs_4_0_urls_remaining':0,'published_records':0,'errors':errors}
print(json.dumps(result,indent=2))
if errors: sys.exit(1)
