#!/usr/bin/env python3
"""Validate V75 Session 1 claim-to-source review coverage and publication state.

This validator intentionally skips every file whose basename starts with '.env'.
It never opens or reads any .env file.
"""
from pathlib import Path
import json, re, sys, collections
ROOT=Path(__file__).resolve().parents[1]
errors=[]

def load_json(rel):
    p=ROOT/rel
    return json.loads(p.read_text(encoding='utf-8'))

review=load_json('docs/SESSION_1_CLAIM_TO_SOURCE_REVIEW_V75.json')
cat=load_json('content/source-catalogue.json')
expected_tracks=15; expected_topics=180
if len(review.get('topics',[])) != expected_topics: errors.append(f"review topic count {len(review.get('topics',[]))} != {expected_topics}")
if len(review.get('coverage_by_track',{})) != expected_tracks: errors.append('track coverage map is not 15 tracks')
if sum(review.get('coverage_by_track',{}).values()) != expected_topics: errors.append('track coverage totals do not equal 180')
if len(cat.get('languages',[])) != expected_tracks: errors.append('source catalogue does not contain 15 tracks')
cat_topics={(l['slug'],t['slug']):t for l in cat['languages'] for t in l['topics']}
review_topics={(t['track'],t['topic_slug']):t for t in review.get('topics',[])}
if set(cat_topics) != set(review_topics): errors.append('catalogue topic set differs from review topic set')
claims=0; source_entries=0; body_counts=collections.Counter(); fallback=0
for key,t in review_topics.items():
    if t.get('record_status')!='DRAFT': errors.append(f'{key}: review record not DRAFT')
    if t.get('publication_status')!='NOT_PUBLISHED': errors.append(f'{key}: review record not NOT_PUBLISHED')
    srcs={s['source_id']:s for s in t.get('sources',[])}
    if not srcs: errors.append(f'{key}: no source entries')
    for s in srcs.values():
        if not s.get('url','').startswith('http'): errors.append(f'{key}: invalid source URL {s.get("url")}')
        if not s.get('section','').strip(): errors.append(f'{key}: source has no section {s.get("source_id")}')
        body_counts[s.get('body_evidence_status','MISSING')]+=1
    if not t.get('claims'): errors.append(f'{key}: no claim statements')
    for c in t.get('claims',[]):
        claims+=1
        if not c.get('claim','').strip(): errors.append(f'{key}: empty claim')
        mapped=c.get('mapped_source_ids',[])
        if not mapped: errors.append(f'{key}: claim has no mapped source {c.get("claim_id")}')
        for sid in mapped:
            if sid not in srcs: errors.append(f'{key}: dangling source ID {sid}')
        if c.get('mapping_confidence')=='TOPIC_SOURCE_BUNDLE_FALLBACK': fallback+=1
    source_entries+=len(srcs)
    ct=cat_topics.get(key)
    if not ct: errors.append(f'{key}: missing catalogue topic')
    else:
        if ct.get('sourceReview',{}).get('status')!='AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; INDEPENDENT_EDITORIAL_REVIEW_PENDING': errors.append(f'{key}: sourceReview status not updated')
        cr=ct.get('sourceReview',{}).get('claimReview',{})
        if cr.get('reviewedClaims') != len(t.get('claims',[])): errors.append(f'{key}: catalogue claim count mismatch')
# Confirm all 180 reference markdown records and all 540 learning records retain publication gates.
reference_files=list((ROOT/'content/library').glob('*/*/reference.md'))
all_md=[]
for p in (ROOT/'content/library').rglob('*.md'):
    if p.name.startswith('.env'): continue
    all_md.append(p)
if len(reference_files)!=expected_topics: errors.append(f'reference markdown files {len(reference_files)} != 180')
if len(all_md)!=540: errors.append(f'learning markdown files {len(all_md)} != 540')
for p in all_md:
    text=p.read_text(encoding='utf-8')
    if not re.search(r'(?im)^Status:\s*DRAFT\s*$',text): errors.append(f'{p.relative_to(ROOT)} missing DRAFT marker')
    if not re.search(r'(?im)^\s*(?:-\s*)?Publication:\s*NOT_PUBLISHED\s*$',text): errors.append(f'{p.relative_to(ROOT)} missing NOT_PUBLISHED marker')
for p in reference_files:
    text=p.read_text(encoding='utf-8')
    if 'AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75' not in text: errors.append(f'{p.relative_to(ROOT)} missing V75 review status')
# Active Ruby references must not retain the stale source URLs corrected in V75.
active=[ROOT/'content/ruby-track-source-mapping-v1.json']+list((ROOT/'content/library/ruby').glob('*/reference.md'))+list((ROOT/'content/library/ruby').glob('*/tutorial.md'))+list((ROOT/'content/library/ruby').glob('*/interview.md'))
stale=['bundler.io/guides/getting_started.html','bundler.io/guides/using_bundler_in_applications.html','bundler.io/man/gemfile.5.html','docs.ruby-lang.org/en/3.3/Minitest.html','docs.ruby-lang.org/en/3.3/Profiler.html']
for p in active:
    if p.exists():
        text=p.read_text(encoding='utf-8')
        for old in stale:
            if old in text: errors.append(f'{p.relative_to(ROOT)} retains stale URL {old}')
summary={
 'status':'PASS' if not errors else 'FAIL',
 'tracks':len(review.get('coverage_by_track',{})),
 'topics_reviewed':len(review_topics),
 'claims_mapped':claims,
 'topic_source_entries':source_entries,
 'topic_source_bundle_fallback_claims':fallback,
 'source_body_evidence_counts':dict(body_counts),
 'reference_records':len(reference_files),
 'all_learning_records':len(all_md),
 'draft_records':len(all_md) if not errors else None,
 'not_published_records':len(all_md) if not errors else None,
 'errors':errors
}
(ROOT/'content/v75-claim-to-source-review-validation.json').write_text(json.dumps(summary,indent=2)+'\n',encoding='utf-8')
print(json.dumps(summary,indent=2))
sys.exit(1 if errors else 0)
