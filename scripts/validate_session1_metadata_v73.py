#!/usr/bin/env python3
"""Validate Codivara V73 metadata coverage without reading environment files."""
from __future__ import annotations
import hashlib, json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LIB = ROOT / 'content' / 'library'
KINDS = ('reference', 'tutorial', 'interview')
MARKERS = (
    '## Topic-specific official source locations (review pending)',
    '## Source map (review pending)', '## Source sections checked',
    '## Source sections pending', '## Source research',
    '## Official source sections', '## Official documentation',
    '## Sources reviewed', '## Sources', '## Source basis',
    '## Source references', '## Official MySQL 8.4 source locations',
)
metadata = json.loads((ROOT/'docs/SESSION_1_METADATA_COMPLETION_V70.json').read_text(encoding='utf-8'))
manifest = json.loads((ROOT/'content/library-manifest.json').read_text(encoding='utf-8'))
source_catalogue = json.loads((ROOT/'content/source-catalogue.json').read_text(encoding='utf-8'))
kotlin_mapping = json.loads((ROOT/'content/kotlin-track-source-mapping-v1.json').read_text(encoding='utf-8'))

records=[]; missing=[]; bad=[]; kotlin_section_records=[]
for track_dir in sorted(p for p in LIB.iterdir() if p.is_dir()):
    topic_dirs=sorted(p for p in track_dir.iterdir() if p.is_dir())
    for topic in topic_dirs:
        for kind in KINDS:
            path=topic/f'{kind}.md'
            if not path.is_file():
                missing.append(path.relative_to(ROOT).as_posix()); continue
            text=path.read_text(encoding='utf-8')
            errors=[]
            if 'Status: DRAFT' not in text: errors.append('DRAFT marker missing')
            if 'Publication: NOT_PUBLISHED' not in text: errors.append('NOT_PUBLISHED annotation missing')
            if not any(m in text for m in MARKERS): errors.append('recognized source section missing')
            if text.count('```') % 2: errors.append('unbalanced Markdown code fence')
            if errors: bad.append({'path':path.relative_to(ROOT).as_posix(),'errors':errors})
            records.append({'path':path.relative_to(ROOT).as_posix(),'track':track_dir.name,'topic':topic.name,'kind':kind,
                            'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'word_count':len(re.findall(r"\b[\w'-]+\b",text))})
            if track_dir.name=='kotlin' and kind in ('tutorial','interview') and '## Official documentation (topic-specific section mapping; claim review pending)' in text:
                links=re.findall(r'^- \[.+\]\(https://[^)]+\) — Mapped topic scope:',text,re.M)
                if not links: bad.append({'path':path.relative_to(ROOT).as_posix(),'errors':['Kotlin mapped-source list missing']})
                kotlin_section_records.append(path.relative_to(ROOT).as_posix())

tracks=sorted(p for p in LIB.iterdir() if p.is_dir())
topics=sum(len([p for p in t.iterdir() if p.is_dir()]) for t in tracks)
assert len(records)==540, len(records)
assert len(tracks)==15, len(tracks)
assert topics==180, topics
assert not missing, missing
assert not bad, bad[:20]
assert len(kotlin_mapping['topics'])==12
assert len(kotlin_section_records)==24, len(kotlin_section_records)
assert metadata['publication_annotations_added']==150, metadata['publication_annotations_added']
assert metadata['kotlin_source_sections_normalized']==24, metadata['kotlin_source_sections_normalized']
assert metadata['content_records_published']==0
assert manifest['all_records_status']=='DRAFT'
assert manifest['content_revision']=='session1-v73-whole-library-qa-and-interview-rubric-improvements'
assert source_catalogue['contentRevision']=='V73_SESSION1_WHOLE_LIBRARY_QA_AND_INTERVIEW_RUBRIC_IMPROVEMENTS'
assert source_catalogue['topicCount']==180

claim_review=json.loads((ROOT/'docs/SESSION_1_CLAIM_SOURCE_REVIEW_BATCH_V71.json').read_text(encoding='utf-8'))
license_register=json.loads((ROOT/'docs/SESSION_1_SOURCE_LICENSE_REGISTER_V71.json').read_text(encoding='utf-8'))
report={
 'validator':'Codivara Session 1 Metadata Validator V73','result':'PASS_STRUCTURAL_ONLY','tracks':len(tracks),'topics':topics,'records':len(records),
 'missing_markdown_files':len(missing),'records_missing_draft_marker':0,
 'records_without_explicit_not_published_annotation':0,'records_missing_source_section_marker':0,
 'publication_annotations_added_in_v70':metadata['publication_annotations_added'],
 'kotlin_topic_source_sections_normalized_in_v70':len(kotlin_section_records),
 'kotlin_topic_mapping_count':len(kotlin_mapping['topics']),
 'publication_states_promoted':0,'independent_claim_reviews_completed':0,'editorial_approvals_completed':0,
 'author_side_claim_source_sample_topics':len(claim_review['topics']),'author_side_claim_source_sample_record_types':['reference'],
 'source_license_register_tracks':len(license_register['rows']),'legal_clearances':license_register['summary']['legal_clearances'],
 'source_catalogue_topics':source_catalogue['topicCount'],
 'source_catalogue_reference_candidates':sum(len(t.get('sourceReview',{}).get('references',[])) for l in source_catalogue['languages'] for t in l['topics']),
 'record_inventory':records,
 'limitations':[
   'A structural marker verifies presence of a source section, not claim accuracy or editorial approval.',
   'The 24 Kotlin source blocks reuse the pre-existing topic mapping; source claims remain review pending.',
   'Historical V71 claim-to-source review covered only the first reference topic in each track; it is not independent review.',
   'Historical V71 license register is source-family triage, not legal advice or legal clearance.',
   'All 540 records remain DRAFT and NOT_PUBLISHED; no release gate is waived.',
 ]
}
out=ROOT/'docs/SESSION_1_METADATA_VALIDATION_V73.json'
out.write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
print(json.dumps({k:report[k] for k in ['result','tracks','topics','records','publication_annotations_added_in_v70','kotlin_topic_source_sections_normalized_in_v70','records_without_explicit_not_published_annotation','records_missing_source_section_marker','publication_states_promoted']},indent=2))
print('Report:',out.relative_to(ROOT))
