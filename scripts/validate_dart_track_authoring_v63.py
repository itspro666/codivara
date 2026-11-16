#!/usr/bin/env python3
"""Static structural validation for all 12 Dart Session 1 learning topics.

This validator does not compile Dart, verify source claims independently, or grant
editorial/publication approval. It never traverses or reads environment files.
"""
from pathlib import Path
import hashlib, json, re
ROOT=Path(__file__).resolve().parents[1]
LIB=ROOT/'content'/'library'/'dart'
KINDS=('reference','tutorial','interview')
EXPECTED=12
SCaffold_PATTERNS=[
 r'This small program is a syntax and toolchain smoke-test only',
 r'Expand the example to exercise the specific construct named by',
 r'Add a boundary case such as empty input, minimum/maximum value, absent value, duplicate key or cancellation',
 r'Discuss what the snippet demonstrates and, more importantly, what it does not prove about the full topic\.',
 r'^How does .+ work in .+, and what guarantees or trade-offs should an engineer account for\?$',
]
results=[]
folders=sorted(p for p in LIB.iterdir() if p.is_dir())
assert len(folders)==EXPECTED, f'expected {EXPECTED} Dart topics, got {len(folders)}'
for folder in folders:
    for kind in KINDS:
        path=folder/f'{kind}.md'
        assert path.is_file(), f'missing {path}'
        data=path.read_bytes(); text=data.decode('utf-8')
        words=re.findall(r"\b[\w'-]+\b",text)
        fences=re.findall(r'^```',text,re.M)
        assert len(fences)%2==0, f'unbalanced Markdown fences: {path}'
        assert 'Status: DRAFT' in text, f'not DRAFT: {path}'
        assert 'Publication: NOT_PUBLISHED' in text, f'publication marker missing: {path}'
        assert 'PENDING_INDEPENDENT_REVIEW' in text, f'independent review marker missing: {path}'
        assert ('PENDING_INDEPENDENT_CLAIM_TO_SOURCE_REVIEW' in text or 'Source claims and examples require independent review' in text or 'Source claims and examples require independent review' in text), f'source review marker missing: {path}'
        assert 'NOT_RUN_DART_TOOLCHAIN_UNAVAILABLE' in text, f'execution state missing: {path}'
        assert len(words)>=450, f'content too short ({len(words)} words): {path}'
        assert len(re.findall(r'^- \[.+\]\(https://',text,re.M))>=2, f'fewer than two source links: {path}'
        for pattern in SCaffold_PATTERNS:
            assert not re.search(pattern,text,re.I|re.M), f'scaffold pattern {pattern!r}: {path}'
        code=re.findall(r'```dart\n(.*?)\n```',text,re.S)
        assert code, f'no Dart code sample: {path}'
        results.append({'path':str(path.relative_to(ROOT)),'kind':kind,'words':len(words),'code_blocks':len(code),'sha256':hashlib.sha256(data).hexdigest()})
# Detect exact duplicate first reference examples across the Dart track.
seen={}; duplicates=[]
for folder in folders:
    text=(folder/'reference.md').read_text(encoding='utf-8')
    blocks=re.findall(r'```dart\n(.*?)\n```',text,re.S)
    digest=hashlib.sha256(blocks[0].strip().encode()).hexdigest()
    if digest in seen: duplicates.append([seen[digest],folder.name])
    else: seen[digest]=folder.name
assert not duplicates, f'Dart reference examples still duplicated: {duplicates}'
report={
 'validator':'validate_dart_track_authoring_v63.py',
 'result':'PASS',
 'topic_count':len(folders),
 'record_count':len(results),
 'records':results,
 'duplicate_reference_examples':0,
 'limitations':['Static Markdown/content checks only.','No Dart SDK compilation, analyzer, test or runtime execution was available.','Source claim review and independent editorial approval remain pending.','All records remain DRAFT and NOT_PUBLISHED.']
}
out=ROOT/'docs'/'DART_TRACK_AUTHORING_VALIDATION_V63.json'
out.write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
print(json.dumps({'result':'PASS','topics':len(folders),'records':len(results),'min_words':min(x['words'] for x in results),'median_words':sorted(x['words'] for x in results)[len(results)//2],'duplicate_reference_examples':0,'report':str(out.relative_to(ROOT))},indent=2))
