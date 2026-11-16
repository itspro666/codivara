#!/usr/bin/env python3
"""Validate V71 preliminary claim-source and license-triage artifacts.

Reads only the explicitly named source catalogue, manifest, sample Markdown records,
and V71 JSON artifacts. It does not traverse the project root, inspect environment files,
change source-review states, or approve content/licenses.
"""
from __future__ import annotations
import json, re
from pathlib import Path
from collections import Counter
ROOT=Path(__file__).resolve().parents[1]
DOC=ROOT/'docs'
CAT=json.loads((ROOT/'content/source-catalogue.json').read_text(encoding='utf-8'))
MAN=json.loads((ROOT/'content/library-manifest.json').read_text(encoding='utf-8'))
CLAIM=json.loads((DOC/'SESSION_1_CLAIM_SOURCE_REVIEW_BATCH_V71.json').read_text(encoding='utf-8'))
LICENSE=json.loads((DOC/'SESSION_1_SOURCE_LICENSE_REGISTER_V71.json').read_text(encoding='utf-8'))

def require(ok, message):
    if not ok: raise SystemExit('FAIL: '+message)

tracks={x['slug']:x for x in CAT['languages']}
require(len(tracks)==15,'expected 15 tracks')
require(sum(len(x.get('topics',[])) for x in CAT['languages'])==180,'expected 180 topics')
refs=sum(len(t.get('sourceReview',{}).get('references',[])) for x in CAT['languages'] for t in x.get('topics',[]))
require(refs==439,f'expected 439 source candidate references, got {refs}')
rows=CLAIM['topics']
require(len(rows)==15,'expected 15 reviewed topics')
require(len({x['track'] for x in rows})==15,'sample must cover 15 unique tracks')
for row in rows:
    require(row['track'] in tracks,'unknown track '+row['track'])
    require(tracks[row['track']]['topics'][0]['slug']==row['topic_slug'],'sample is not first topic for '+row['track'])
    p=ROOT/row['record']
    require(p.is_file(),'missing sample record '+row['record'])
    body=p.read_text(encoding='utf-8')
    require('DRAFT' in body and 'NOT_PUBLISHED' in body,'sample record is not DRAFT / NOT_PUBLISHED: '+row['record'])
    require(len(row['supporting_sources'])>=1,'no source evidence listed for '+row['track'])
    for src in row['supporting_sources']:
        require(src['url'].startswith('https://'),'non-HTTPS source in '+row['track'])
        require(src.get('web_evidence'),'missing opened-source evidence ref in '+row['track'])
require(len(LICENSE['rows'])==15,'expected 15 source-family license rows')
require(len({x['track'] for x in LICENSE['rows']})==15,'license rows do not cover 15 unique tracks')
require(LICENSE['summary']['legal_clearances']==0,'V71 must not claim legal clearance')
require(CLAIM['reviewer_role'].find('NOT independent')>=0,'review must be labelled non-independent')
require(CLAIM['scope']['topics_reviewed']==15 and CLAIM['scope']['records_reviewed']==15,'scope mismatch')
require(CLAIM['scope']['record_type']=='reference.md only; tutorial.md and interview.md not reviewed in this batch','record scope mismatch')
require(MAN['all_records_status']=='DRAFT','library manifest must remain DRAFT')
require('NOT_PUBLISHED' in MAN['source_review_status'],'manifest must preserve publication hold')
# Read all expected learning Markdown records only; no directory-wide project walk.
lib=ROOT/'content/library'; record_count=0; missing=[]; bad_draft=[]; bad_pub=[]
for language in CAT['languages']:
    slug=language['slug']
    for topic in language.get('topics',[]):
        for kind in ('reference','tutorial','interview'):
            p=lib/slug/topic['slug']/(kind+'.md')
            if not p.is_file(): missing.append(str(p.relative_to(ROOT))); continue
            body=p.read_text(encoding='utf-8'); record_count+=1
            if 'DRAFT' not in body: bad_draft.append(str(p.relative_to(ROOT)))
            if 'NOT_PUBLISHED' not in body: bad_pub.append(str(p.relative_to(ROOT)))
require(record_count==540,'expected 540 learning Markdown records, got '+str(record_count))
require(not missing,'missing learning records: '+str(missing[:5]))
require(not bad_draft,'records without DRAFT: '+str(bad_draft[:5]))
require(not bad_pub,'records without NOT_PUBLISHED: '+str(bad_pub[:5]))
metrics={
 'artifact':'Codivara Session 1 V71 source review validation',
 'status':'PASS_STRUCTURAL_VALIDATION_ONLY',
 'tracks':15,'topics':180,'records':record_count,'candidate_references':refs,
 'sample_topics_reviewed':len(rows),'sample_topics_fraction':round(len(rows)/180,4),
 'sample_reference_records_reviewed':len(rows),'sample_record_fraction':round(len(rows)/540,4),
 'sample_record_types':['reference'],'tutorial_and_interview_records_reviewed':0,
 'sample_review_status_counts':dict(Counter(x['review_status'] for x in rows)),
 'license_register_tracks':len(LICENSE['rows']),'legal_clearances':0,
 'source_review_states_promoted':0,'published_records':0,
 'all_records_draft':True,'all_records_not_published':True,
 'missing_markdown_records':0,'env_files_read':False,
 'limitations':['No independent human editorial review.','No legal clearance or legal advice.','Only first-topic reference records sampled.','No URL-liveness crawl.','No source-review state promoted.']
}
(DOC/'SESSION_1_SOURCE_REVIEW_VALIDATION_V71.json').write_text(json.dumps(metrics,indent=2)+'\n',encoding='utf-8')
print(json.dumps(metrics,indent=2))
