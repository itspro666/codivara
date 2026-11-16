from pathlib import Path
import hashlib, json, re
root=Path('/mnt/data/codivara_v60_audit')
base=root/'content/library/dart/variables-built-in-types-and-null-safety'
required={
'reference.md':['## Scope and learning contract','## 1. Variables hold references to objects','## 2. `final`, `const` and object mutability','## 3. Built-in types and their boundaries','## 4. Nullability is part of the static type','## 5. Initialization and `late`','## 6. External data is not made safe by a type annotation','## Source basis and review state'],
'tutorial.md':['## Learning outcome','## Part A — Observe inference and binding mutability','## Part B — Parse nullable, untrusted input','## Part C — Compare nullable flow with an assertion','## Part D — Test matrix','## Evidence requirements','## Sources for this lab'],
'interview.md':['## Core question','## Interview-ready answer','## Detailed answer','## Code scenario','## Edge cases and follow-ups','## Interviewer intent','## Evaluation rubric','## Source basis and review state']}
scaffold=[r'This small program is a syntax and toolchain smoke-test only',r'Expand the example to exercise the specific construct named by',r'^How does .+ work in .+, and what guarantees or trade-offs should an engineer account for\?$',r'Discuss what the snippet demonstrates and, more importantly, what it does not prove about the full topic\.']
results={}
for name,heads in required.items():
 p=base/name; text=p.read_text(encoding='utf-8')
 missing=[h for h in heads if h not in text]
 matches=[pat for pat in scaffold if re.search(pat,text,re.I|re.M)]
 code=re.findall(r'```[^\n]*\n(.*?)\n```',text,re.S)
 assert not missing,(name,missing)
 assert not matches,(name,matches)
 assert 'Status: DRAFT' in text and 'Publication: NOT_PUBLISHED' in text
 assert 'PENDING_INDEPENDENT_REVIEW' in text
 results[name]={'bytes':len(text.encode()),'words':len(re.findall(r"\b[\w'-]+\b",text)),'code_blocks':len(code),'sha256':hashlib.sha256(text.encode()).hexdigest(),'missing_headings':missing,'scaffold_matches':matches,'draft_and_unpublished':True}
# Ensure the tutorial explicitly distinguishes proposed expected behavior from observed execution.
t= (base/'tutorial.md').read_text(encoding='utf-8')
assert 'not yet observed' in t and 'NOT_RUN_DART_TOOLCHAIN_UNAVAILABLE' in t
out={'validator':'validate_dart_variables_topic_v62.py','result':'PASS','records':results,'scope':'3 Dart records; content/static structure only; no Dart compilation or runtime assertion'}
(root/'docs/DART_VARIABLES_TOPIC_VALIDATION_V62.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
