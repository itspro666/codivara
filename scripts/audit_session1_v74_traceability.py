#!/usr/bin/env python3
"""V74 source-to-record traceability and targeted interview-rubric audit.

Checks that every source-catalogue reference is discoverable from all three
learning records for its topic, that Ruby version metadata matches its 3.3
compatibility baseline, and that the Ruby interview guides have distinct
question-specific answer criteria. Structural validation only; it does not
claim source URL reachability, claim accuracy, legal clearance or publication
approval. Environment files are intentionally excluded and never read.
"""
from __future__ import annotations
import json, re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
cat=json.loads((ROOT/'content/source-catalogue.json').read_text(encoding='utf-8'))
issues=[]; total_refs=0; refs_covered=0; record_count=0; records_complete=0; missing=[]
for language in cat['languages']:
    for topic in language['topics']:
        refs=topic.get('sourceReview',{}).get('references',[])
        total_refs += len(refs)
        for kind in ('reference','tutorial','interview'):
            p=ROOT/'content/library'/language['slug']/topic['slug']/(kind+'.md')
            record_count += 1
            if not p.exists():
                issues.append(f'missing record: {p.relative_to(ROOT)}'); continue
            text=p.read_text(encoding='utf-8')
            absent=[r.get('url','') for r in refs if r.get('url') and r['url'] not in text]
            refs_covered += len(refs)-len(absent)
            if absent:
                missing.append({'record':str(p.relative_to(ROOT)),'missing_urls':absent})
            else: records_complete += 1
# Ruby policy and URL consistency.
ruby=next(x for x in cat['languages'] if x['slug']=='ruby')
if '/en/4.0/' in json.dumps(ruby): issues.append('Ruby catalogue still contains a Ruby 4.0 documentation URL')
if 'Ruby 3.3' not in ruby.get('sourceVersionPolicy',''): issues.append('Ruby catalogue policy does not state the 3.3 baseline')
ruby_interviews=sorted((ROOT/'content/library/ruby').glob('*/interview.md'))
ruby_rubrics=0
for p in ruby_interviews:
    text=p.read_text(encoding='utf-8')
    questions=len(re.findall(r'^### [123]\. ',text,re.M))
    criteria=re.findall(r'^\*\*Strong answer:\*\* (.+)$',text,re.M)
    if questions!=3 or len(criteria)!=3:
        issues.append(f'{p.relative_to(ROOT)}: expected 3 questions and 3 strong-answer criteria')
    elif len(set(criteria))!=3 or any('State the Ruby model precisely' in x for x in criteria):
        issues.append(f'{p.relative_to(ROOT)}: generic or duplicated question criteria remain')
    else: ruby_rubrics += len(criteria)
# Every content record remains draft-only.
all_records=list((ROOT/'content/library').glob('*/*/*.md'))
draft=sum('Status: DRAFT' in p.read_text(encoding='utf-8') for p in all_records)
unpublished=sum('Publication: NOT_PUBLISHED' in p.read_text(encoding='utf-8') for p in all_records)
if len(all_records)!=540: issues.append(f'expected 540 records, found {len(all_records)}')
if draft!=540 or unpublished!=540: issues.append(f'publication state drift: draft={draft}, not_published={unpublished}')
result={
 'audit':'Codivara Session 1 V74 source-to-record traceability and targeted interview rubric audit',
 'status':'PASS_STRUCTURAL_TRACEABILITY_ONLY' if not issues and not missing else 'FAIL',
 'topics':sum(len(x['topics']) for x in cat['languages']),
 'catalogue_reference_entries':total_refs,
 'learning_records':record_count,
 'records_with_all_topic_source_links':records_complete,
 'record_source_link_coverage':f'{refs_covered}/{total_refs*3}',
 'records_missing_catalogue_source_links':missing,
 'ruby_documentation_version':'3.3',
 'ruby_interview_guides':len(ruby_interviews),
 'ruby_question_specific_answer_criteria':ruby_rubrics,
 'draft_records':draft,
 'not_published_records':unpublished,
 'issues':issues,
 'limitations':['URL reachability could not be tested in the offline build environment.','Mapped section labels are not independent claim verification.','This audit is not editorial approval, legal clearance or publication readiness.']
}
out=ROOT/'content/v74-session1-source-traceability-audit.json'
out.write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
print(json.dumps(result,indent=2,ensure_ascii=False))
if issues or missing: raise SystemExit(1)
