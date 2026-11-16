#!/usr/bin/env python3
from pathlib import Path
import json,re,sys
ROOT=Path(__file__).resolve().parents[1]
TRACKS=['cpp','dart','kotlin','php','ruby','rust','swift']
cat=json.loads((ROOT/'content/source-catalogue.json').read_text(encoding='utf-8'))
langs={x['slug']:x for x in cat['languages']}
errors=[]; topics=0; files=0
for lang in TRACKS:
    mp=json.loads((ROOT/'content'/f'{lang}-track-source-mapping-v1.json').read_text(encoding='utf-8'))
    row=langs[lang]
    if len(mp.get('topics',{}))!=12 or mp.get('topicCount')!=12: errors.append(f'{lang}: map does not contain 12 topics')
    if mp.get('status')!='TOPIC_SPECIFIC_SECTION_URLS_MAPPED; EDITORIAL_AND_EDITION_REVIEW_PENDING': errors.append(f'{lang}: map status mismatch')
    if mp.get('accessedOn')!='2026-11-15': errors.append(f'{lang}: access date mismatch')
    if set(mp['topics'])!={t['slug'] for t in row['topics']}: errors.append(f'{lang}: topic keys mismatch catalogue')
    for topic in row['topics']:
        slug=topic['slug']; refs=mp['topics'].get(slug,[])
        if len(refs)<2: errors.append(f'{lang}/{slug}: requires distinct primary and supporting source references')
        for ref in refs:
            if not ref.get('url','').startswith('https://'): errors.append(f'{lang}/{slug}: non-HTTPS source URL')
            if not ref.get('section') or 'landing page' in ref.get('section','').lower(): errors.append(f'{lang}/{slug}: missing specific section label')
        sr=topic.get('sourceReview',{})
        if sr.get('status')!='TOPIC_SPECIFIC_SECTION_URLS_MAPPED_EDITORIAL_REVIEW_PENDING': errors.append(f'{lang}/{slug}: catalogue source status mismatch')
        if sr.get('references')!=refs: errors.append(f'{lang}/{slug}: catalogue/source-map reference mismatch')
        topics+=1
        d=ROOT/'content/library'/lang/slug
        primary=refs[0]['url'] if refs else ''
        for kind in ['reference','tutorial','interview']:
            p=d/f'{kind}.md'; files+=1
            if not p.exists(): errors.append(f'missing {p}'); continue
            body=p.read_text(encoding='utf-8')
            if '## Topic-specific official source locations (review pending)' not in body: errors.append(f'{p}: topic-source heading missing')
            if any(ref['url'] not in body for ref in refs): errors.append(f'{p}: one or more topic source URLs missing')
            if 'Status: DRAFT' not in body: errors.append(f'{p}: not DRAFT')
            if 'PENDING_INDEPENDENT_REVIEW' not in body: errors.append(f'{p}: independent review pending marker missing')
            if 'PENDING_TRUSTED_RUNNER' not in body: errors.append(f'{p}: trusted runner pending marker missing')
            if re.search(r'## Source sections pending|Exact topic section: PENDING_EDITORIAL_SOURCE_VERIFICATION',body): errors.append(f'{p}: stale source placeholder remains')

mig=ROOT/'backend/src/main/resources/db/migration/V47__map_remaining_topic_source_sections.sql'
sql=mig.read_text(encoding='utf-8')
updates=len(re.findall(r'^UPDATE\s+',sql,re.M))
if updates!=540: errors.append(f'V47 expected 540 UPDATE statements, found {updates}')
if len(re.findall(r'^UPDATE (?:language_reference_articles|tutorials|interview_questions) ',sql,re.M))!=252: errors.append('V47 content URL update count is not 252')
if len(re.findall(r'^UPDATE learning_content_sources ',sql,re.M))!=288: errors.append('V47 source-row update count is not 288')
if len(re.findall(r"AND s.source_kind='OFFICIAL_DOCUMENTATION'",sql))!=252: errors.append('V47 OFFICIAL_DOCUMENTATION update count is not 252')
if len(re.findall(r"AND s.source_kind='AUTHORITATIVE_REFERENCE'",sql))!=36: errors.append('V47 AUTHORITATIVE_REFERENCE update count is not 36')
if re.search(r'^\s*(INSERT|DELETE|ALTER|DROP|CREATE|TRUNCATE)\b',sql,re.I|re.M): errors.append('V47 contains prohibited DDL/insert/delete')
if sql.count("AND x.status='DRAFT'")!=252 or sql.count("AND x.review_status='DRAFT'")!=252: errors.append('V47 does not guard all 252 content URL updates as DRAFT')
if sql.count("AND s.source_review_status='PENDING'")!=288: errors.append('V47 does not guard all 288 source-row updates as PENDING')
if len(re.findall(r"(?m)^UPDATE learning_content_sources s SET .*?s\.source_review_status='PENDING'",sql))!=288: errors.append('V47 must keep all 288 source records PENDING in SET clauses')
if 'source_reviewed_by=NULL' not in sql or 'source_reviewed_at=NULL' not in sql: errors.append('V47 does not clear prior review metadata on the guarded pending rows')
if "source_review_status='VERIFIED'" in sql or "status='PUBLISHED'" in sql or 'published_at=' in sql.lower(): errors.append('V47 attempts source verification/publication promotion')
if sql.count('SET NAMES utf8mb4;')!=1: errors.append('V47 missing/duplicate utf8mb4 declaration')
# Confirm all 540 records and no publication status promotion in the catalog.
manifest=json.loads((ROOT/'content/library-manifest.json').read_text(encoding='utf-8'))
if manifest.get('content_records')!=540 or manifest.get('all_records_status')!='DRAFT': errors.append('library manifest count/status mismatch')
if any(p.name.startswith('.env') for p in ROOT.rglob('*') if p.is_file()): errors.append('environment file present in project tree; never package')
print(f'V59 source mapping validation: {topics}/84 topics; {files}/252 Markdown records; V47 {updates} guarded UPDATEs (252 content, 252 official + 36 authoritative source rows); errors={len(errors)}')
for e in errors: print('ERROR:',e)
sys.exit(1 if errors else 0)
