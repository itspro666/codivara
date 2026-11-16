#!/usr/bin/env python3
"""Static integrity checks for the TypeScript V56 authored track."""
from pathlib import Path
import json,re,subprocess,tempfile
ROOT=Path(__file__).resolve().parents[1]
LIB=ROOT/'content/library/typescript'
expected={
'everyday-types-and-type-inference','functions-object-types-and-arrays','unions-intersections-and-narrowing',
'interfaces-type-aliases-and-structural-typing','generics-and-reusable-type-safe-apis',
'classes-access-modifiers-and-abstract-classes','modules-declaration-files-and-module-resolution',
'typescript-setup-compiler-and-project-configuration','compiler-options-build-and-project-references',
'conditional-mapped-and-template-literal-types','utility-types-and-type-level-programming',
'javascript-interoperability-and-runtime-validation'}
actual={p.name for p in LIB.iterdir() if p.is_dir()}
assert actual==expected,(actual^expected)
for slug in sorted(expected):
    for kind in ('reference','tutorial','interview'):
        body=(LIB/slug/(kind+'.md')).read_text(encoding='utf-8')
        assert '## Source sections checked' in body,(slug,kind)
        assert len(body)>1500,(slug,kind,len(body))
        assert 'Independent editorial approval remains pending' in body,(slug,kind)
    refs=(LIB/slug/'reference.md').read_text(encoding='utf-8')
    assert '## Boundaries and failure modes' in refs
    assert '## Engineering checklist' in refs
mapping=json.loads((ROOT/'content/typescript-track-source-mapping-v1.json').read_text())
assert len(mapping['topics'])==12
for slug,refs in mapping['topics'].items():
    assert refs and all(r['title'] and r['url'].startswith('https://') and r['section'] for r in refs)
    assert all('typescriptlang.org' in r['url'] or 'developer.mozilla.org' in r['url'] for r in refs)
sql=(ROOT/'backend/src/main/resources/db/migration/V44__author_typescript_learning_track.sql').read_text()
assert sql.count('UPDATE ')==72,sql.count('UPDATE ')
assert sql.count("x.status='DRAFT'")==72
assert sql.count("x.review_status='DRAFT'")==72
assert sql.count("s.source_review_status='PENDING'")==72
assert sql.count("s.source_url='https://www.typescriptlang.org/docs/handbook/intro.html'")==36
upper=sql.upper()
assert not any(token in upper for token in ('INSERT INTO','DELETE FROM','CREATE TABLE','ALTER TABLE','DROP TABLE'))
assert "WHERE L.SLUG='TYPESCRIPT'" in upper
# Compile the 9 standalone, single-file examples with the installed compiler. The
# three project/module examples require multi-file/project fixtures and are not
# represented as passing by this static validator.
with tempfile.TemporaryDirectory(prefix='codivara-ts-v56-') as td:
    td=Path(td); compiled=[]
    skip={'modules-declaration-files-and-module-resolution','typescript-setup-compiler-and-project-configuration','compiler-options-build-and-project-references'}
    for slug in sorted(expected-skip):
        body=(LIB/slug/'reference.md').read_text(encoding='utf-8')
        match=re.search(r"```typescript\n(.*?)\n```",body,re.S)
        assert match,slug
        (td/(slug+'.ts')).write_text(match.group(1),encoding='utf-8')
        compiled.append(slug)
    command=['npx','--no-install','tsc','--strict','--target','ES2022','--module','NodeNext','--moduleResolution','NodeNext','--noEmit',*map(str,td.glob('*.ts'))]
    result=subprocess.run(command,cwd=ROOT,capture_output=True,text=True)
    assert result.returncode==0,result.stdout+'\n'+result.stderr
print(f'TypeScript V56 PASS: 12 topics / 36 substantive drafts; 12 source maps; V44 72 guarded UPDATEs; {len(compiled)}/9 standalone snippets compile with installed tsc.')
