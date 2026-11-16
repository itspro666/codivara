#!/usr/bin/env python3
"""Build a structured view of existing topic/source mappings for Session 1."""
from __future__ import annotations
import json
from collections import Counter
from pathlib import Path
from urllib.parse import urlsplit
ROOT=Path(__file__).resolve().parents[1]
cat=json.loads((ROOT/'content/source-catalogue.json').read_text(encoding='utf-8'))
by_track={}; status_counts=Counter(); domain_counts=Counter(); total_refs=0; https=0; other=0; no_url=0
for language in cat['languages']:
    slug=language['slug']; topics=[]; refs=0
    for topic in language.get('topics',[]):
        review=topic.get('sourceReview',{})
        status=review.get('status','MISSING')
        status_counts[status]+=1
        references=review.get('references',[]); refs+=len(references); total_refs+=len(references)
        for ref in references:
            url=ref.get('url')
            if not url: no_url+=1; continue
            parsed=urlsplit(url)
            if parsed.scheme=='https': https+=1
            else: other+=1
            domain_counts[parsed.netloc.lower()]+=1
        topics.append({'topic_slug':topic.get('slug'),'source_review_status':status,'reference_count':len(references),
                       'references':[{'title':r.get('title'),'url':r.get('url'),'section':r.get('section')} for r in references]})
    by_track[slug]={'topic_count':len(topics),'reference_count':refs,'topics':topics}
report={
 'artifact':'Codivara Session 1 Source Traceability Index V70',
 'baseline':'Existing V69 source-catalogue and track mapping files; no independent promotion of source review states.',
 'generated_on':'2026-11-16',
 'inventory':{'tracks':len(cat['languages']),'topics':cat['topicCount'],'candidate_references':total_refs,
              'https_references':https,'non_https_references':other,'references_without_url':no_url,
              'source_review_status_counts':dict(status_counts),'domains_by_reference_count':dict(domain_counts)},
 'interpretation':'This index organizes existing candidate references and their topic/section labels for reviewer navigation. It does not fetch pages, verify that URLs remain live, prove that a cited section supports a claim, approve licenses, or count as independent editorial review.',
 'tracks':by_track,
 'review_gates':{'url_live_check':'NOT_PERFORMED_IN_V70','claim_to_source_review':'PENDING','edition_platform_review':'PENDING','licensing_review':'PENDING','independent_editorial_review':'PENDING'}
}
out=ROOT/'docs/SESSION_1_SOURCE_TRACEABILITY_INDEX_V70.json'
out.write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
print(json.dumps({'tracks':report['inventory']['tracks'],'topics':report['inventory']['topics'],'candidate_references':total_refs,
 'https_references':https,'other_scheme_references':other,'statuses':dict(status_counts),'domains':len(domain_counts)},indent=2))
print('Wrote',out.relative_to(ROOT))
