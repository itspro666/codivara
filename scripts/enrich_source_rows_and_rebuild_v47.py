#!/usr/bin/env python3
"""V59: enrich secondary references, sync catalog/content, and rebuild guarded V47."""
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
TRACKS = ['cpp','dart','kotlin','php','ruby','rust','swift']
EXTRA = {
 'cpp': {'inheritance-polymorphism-and-virtual-dispatch': ('C++ working draft — [class.virtual] Virtual functions','https://eel.is/c++draft/class.virtual','[class.virtual] Virtual functions, final overriders and virtual dispatch.')},
 'dart': {
  'functions-lexical-scope-and-closures': ('Dart API — Function class','https://api.dart.dev/dart-core/Function-class.html','Function objects and callable behavior in dart:core.'),
  'exceptions-and-asynchronous-errors': ('Dart API — Error class','https://api.dart.dev/dart-core/Error-class.html','Program-failure Error objects and distinction from catchable Exception conditions.'),
  'futures-async-await-and-streams': ('Dart API — Future class','https://api.dart.dev/dart-async/Future-class.html','Asynchronous result representation and Future completion APIs.'),
  'isolates-and-concurrency': ('Dart API — Isolate class','https://api.dart.dev/dart-isolate/Isolate-class.html','Isolate execution context, ports, lifecycle and control operations.')},
 'kotlin': {
  'null-safety-and-type-checks': ('Kotlin — Type checks and casts','https://kotlinlang.org/docs/typecasts.html','is checks, smart casts and explicit casts.'),
  'classes-objects-data-classes-and-inheritance': ('Kotlin — Inheritance','https://kotlinlang.org/docs/inheritance.html','Base classes, overriding and inheritance constraints.'),
  'java-interoperability-and-jvm-behavior': ('Kotlin — Calling Kotlin from Java','https://kotlinlang.org/docs/java-to-kotlin-interop.html','Java source interoperability with Kotlin declarations.'),
  'multiplatform-source-sets-and-tooling': ('Kotlin — Multiplatform project structure','https://kotlinlang.org/docs/multiplatform-discover-project.html','Kotlin Multiplatform project and source-set structure.')},
 'php': {'exceptions-errors-and-error-handling': ('PHP Manual — Throwable interface','https://www.php.net/manual/en/class.throwable.php','Throwable base interface for thrown Error and Exception objects.')},
 'swift': {
  'constants-variables-and-basic-types': ('The Swift Programming Language — Basic Operators','https://docs.swift.org/latest/documentation/the-swift-programming-language/basicoperators/','Arithmetic, comparison, logical and overflow operators.'),
  'concurrency-tasks-actors-and-isolation': ('Apple Developer Documentation — Task','https://developer.apple.com/documentation/swift/task','Task lifecycle, asynchronous work and cooperative cancellation.')}
}
# Add the JVM interoperability context as a second source for Kotlin's erasure topic.
KOTLIN_EXTRA = ('generics-variance-and-type-erasure', {
 'title':'Kotlin — Java interoperability',
 'url':'https://kotlinlang.org/docs/java-interop.html',
 'section':'JVM interoperability context for generic declarations and runtime type behavior.'})
SOURCE_META = {
 'cpp': ('https://eel.is/c++draft/','C++20 curriculum baseline; current eel.is page is a living draft and edition reconciliation is required.'),
 'dart': ('https://dart.dev/language','Dart 3.x curriculum baseline; pin stable SDK patch and target.'),
 'kotlin': ('https://kotlinlang.org/docs/home.html','Kotlin 2.x curriculum baseline; pin compiler/plugin patch, JDK and backend.'),
 'php': ('https://www.php.net/manual/en/language.types.php','PHP 8.x curriculum baseline; pin exact stable patch, SAPI and extensions.'),
 'ruby': ('https://docs.ruby-lang.org/en/4.0/','Ruby 4.0 docs baseline; pin interpreter build and gem lockfile.'),
 'rust': ('https://doc.rust-lang.org/stable/reference/','Rust 2024 edition baseline; pin rustc/Cargo/target.'),
 'swift': ('https://www.swift.org/documentation/tspl/','Swift 6.x curriculum baseline; pin compiler, language mode, platform and tools version.')
}
def jwrite(path, data):
 path.write_text(json.dumps(data, indent=2, ensure_ascii=False)+'\n', encoding='utf-8')
# Enrich selected existing single-source maps.
for lang, items in EXTRA.items():
 path=ROOT/f'content/{lang}-track-source-mapping-v1.json'
 mp=json.loads(path.read_text(encoding='utf-8'))
 for slug,(title,url,section) in items.items():
  refs=mp['topics'][slug]
  if not any(r['url']==url for r in refs): refs.append({'title':title,'url':url,'section':section})
 jwrite(path,mp)
kp=ROOT/'content/kotlin-track-source-mapping-v1.json'
km=json.loads(kp.read_text(encoding='utf-8'))
kslug,kref=KOTLIN_EXTRA
if not any(r['url']==kref['url'] for r in km['topics'][kslug]): km['topics'][kslug].append(kref)
jwrite(kp,km)
# Synchronize references to catalogue and every authored markdown artifact.
cat_path=ROOT/'content/source-catalogue.json'
cat=json.loads(cat_path.read_text(encoding='utf-8'))
bylang={x['slug']:x for x in cat['languages']}
for lang in TRACKS:
 mp=json.loads((ROOT/f'content/{lang}-track-source-mapping-v1.json').read_text(encoding='utf-8'))
 for topic in bylang[lang]['topics']:
  refs=mp['topics'][topic['slug']]
  topic.setdefault('sourceReview',{})['references']=refs
  topic['sourceReview']['status']='TOPIC_SPECIFIC_SECTION_URLS_MAPPED_EDITORIAL_REVIEW_PENDING'
  slug=topic['slug']
  block='\n'.join(f"- [{r['title']}]({r['url']}) — {r['section']}" for r in refs)
  for kind in ['reference','tutorial','interview']:
   f=ROOT/'content/library'/lang/slug/f'{kind}.md'
   body=f.read_text(encoding='utf-8')
   heading='## Topic-specific official source locations (review pending)'
   start=body.index(heading)
   end=body.find('\n---\n',start)
   section=(heading+'\n'+block+'\n\nThe links above identify topic-specific official chapter/page locations selected for research. '+mp.get('bodyVerification','Body-level and edition review remains pending.')+' These are source mappings, not independent approval. Review every normative and explanatory claim against the cited material before publication.\n')
   f.write_text(body[:start]+section+body[end:],encoding='utf-8')
jwrite(cat_path,cat)
# Rebuild UPDATE-only migration: 252 content URL + 288 existing source provenance updates.
def q(v): return "'"+str(v).replace('\\','\\\\').replace("'","''")+"'"
lines=[
 '-- Codivara V59: map the remaining 84 topics to topic-specific primary and supporting sources.',
 '-- 252 content URL updates + 288 existing provenance updates; UPDATE-only; 540 UPDATE statements total.',
 '-- Content records remain DRAFT. Source provenance rows remain PENDING and unapproved.',
 '-- C++ living draft and version-dependent pages require editorial edition reconciliation.',
 '-- No INSERT, DELETE, DDL, review approval, publication promotion or source verification.',
 '-- Execute only after backup and clean-install + upgrade rehearsals on supported MySQL 8.4.',
 'SET NAMES utf8mb4;','']
updates=content_updates=source_updates=0
suffixes=[('REFERENCE','language_reference_articles','reference'),('TUTORIAL','tutorials','practical-lab'),('INTERVIEW','interview_questions','interview')]
for lang,(old_url,edition) in SOURCE_META.items():
 mp=json.loads((ROOT/f'content/{lang}-track-source-mapping-v1.json').read_text(encoding='utf-8'))
 for topic,refs in mp['topics'].items():
  if len(refs)<2: raise SystemExit(f'{lang}/{topic} has fewer than two source references')
  # V8 seed audit: every target record has one OFFICIAL_DOCUMENTATION row;
  # C++ additionally has one AUTHORITATIVE_REFERENCE row per record. Do not
  # emit UPDATE statements for provenance kinds that do not exist.
  pairs=[('OFFICIAL_DOCUMENTATION',refs[0])]
  if lang=='cpp': pairs.append(('AUTHORITATIVE_REFERENCE',refs[1]) )
  for ct,table,suf in suffixes:
   cslug=f'{topic}-{suf}'
   lines.append(f"UPDATE {table} x JOIN languages l ON l.id=x.language_id SET x.official_source_url={q(refs[0]['url'])} WHERE l.slug={q(lang)} AND x.slug={q(cslug)} AND x.status='DRAFT' AND x.review_status='DRAFT' AND x.official_source_url={q(old_url)};")
   updates+=1; content_updates+=1
   for source_kind,ref in pairs:
    lines.append(f"UPDATE learning_content_sources s SET s.source_title={q(ref['title'])}, s.source_url={q(ref['url'])}, s.source_section_hint={q(ref['section'])}, s.source_version={q(edition)}, s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL WHERE s.content_type={q(ct)} AND s.content_id=(SELECT id FROM {table} WHERE language_id=(SELECT id FROM languages WHERE slug={q(lang)}) AND slug={q(cslug)}) AND s.source_kind={q(source_kind)} AND s.source_review_status='PENDING' AND s.source_url={q(old_url)};")
    updates+=1; source_updates+=1
lines.append('')
(ROOT/'backend/src/main/resources/db/migration/V47__map_remaining_topic_source_sections.sql').write_text('\n'.join(lines),encoding='utf-8')
print(f"V59 mapping refresh: {sum(len(v) for l in TRACKS for v in json.loads((ROOT/f'content/{l}-track-source-mapping-v1.json').read_text())['topics'].values())} source references; V47: {updates} UPDATEs ({content_updates} content + {source_updates} existing source rows).")
