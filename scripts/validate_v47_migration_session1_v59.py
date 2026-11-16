#!/usr/bin/env python3
"""Static-only validator for the V59 UPDATE-only source provenance migration."""
from pathlib import Path
import re, sys
from validate_learning_library import lex_mysql, fail
ROOT=Path(__file__).resolve().parents[1]
path=ROOT/'backend/src/main/resources/db/migration/V47__map_remaining_topic_source_sections.sql'
if not path.exists(): fail('V47 migration missing')
sql=path.read_text(encoding='utf-8')
statements,_=lex_mysql(sql)
if statements!=541: fail(f'expected 541 statements (SET NAMES + 540 UPDATE), found {statements}')
if len(re.findall(r'(?im)^UPDATE\s+language_reference_articles\s+x\b',sql))!=84: fail('REFERENCE update count must be 84')
if len(re.findall(r'(?im)^UPDATE\s+tutorials\s+x\b',sql))!=84: fail('TUTORIAL update count must be 84')
if len(re.findall(r'(?im)^UPDATE\s+interview_questions\s+x\b',sql))!=84: fail('INTERVIEW update count must be 84')
if len(re.findall(r'(?im)^UPDATE\s+learning_content_sources\s+s\b',sql))!=288: fail('source provenance update count must be 288')
# Cross-check target provenance row counts against the original V8 seed.
# C++ has two rows per content item; the other six tracks have one.
v8=(ROOT/'backend/src/main/resources/db/migration/V8__seed_codivara_all_language_content_drafts.sql').read_text(encoding='utf-8')
seed_statements=re.findall(r'INSERT INTO learning_content_sources.*?;',v8,re.S|re.I)
seed_counts={lang:{'OFFICIAL_DOCUMENTATION':0,'AUTHORITATIVE_REFERENCE':0} for lang in ('cpp','dart','kotlin','php','ruby','rust','swift')}
for stmt in seed_statements:
 lm=re.search(r"languages WHERE slug='([^']+)'",stmt)
 km=re.search(r"'((?:OFFICIAL_DOCUMENTATION)|(?:AUTHORITATIVE_REFERENCE))'",stmt)
 if lm and km and lm.group(1) in seed_counts:
  seed_counts[lm.group(1)][km.group(1)]+=1
expected_seed={'cpp':{'OFFICIAL_DOCUMENTATION':36,'AUTHORITATIVE_REFERENCE':36}}
for lang in ('dart','kotlin','php','ruby','rust','swift'):
 expected_seed[lang]={'OFFICIAL_DOCUMENTATION':36,'AUTHORITATIVE_REFERENCE':0}
if seed_counts!=expected_seed: fail(f'V8 target source-row shape differs from expected existing records: {seed_counts}')
# Ensure V47 addresses the actual seeded rows per language/type and uses the
# original portal URL as its optimistic old-value guard.
updates_by_lang={lang:{'OFFICIAL_DOCUMENTATION':0,'AUTHORITATIVE_REFERENCE':0} for lang in seed_counts}
for line in sql.splitlines():
 if not line.startswith('UPDATE learning_content_sources s SET '): continue
 lm=re.search(r"languages WHERE slug='([^']+)'",line)
 km=re.search(r"AND s.source_kind='([^']+)'",line)
 if lm and km and lm.group(1) in updates_by_lang:
  updates_by_lang[lm.group(1)][km.group(1)]+=1
expected_updates_by_lang={'cpp':{'OFFICIAL_DOCUMENTATION':36,'AUTHORITATIVE_REFERENCE':36}}
for lang in ('dart','kotlin','php','ruby','rust','swift'):
 expected_updates_by_lang[lang]={'OFFICIAL_DOCUMENTATION':36,'AUTHORITATIVE_REFERENCE':0}
if updates_by_lang!=expected_updates_by_lang:
 fail(f'V47 provenance updates do not match existing per-track source rows: {updates_by_lang}')
old_urls={'cpp':'https://eel.is/c++draft/','dart':'https://dart.dev/language','kotlin':'https://kotlinlang.org/docs/home.html','php':'https://www.php.net/manual/en/language.types.php','ruby':'https://docs.ruby-lang.org/en/4.0/','rust':'https://doc.rust-lang.org/stable/reference/','swift':'https://www.swift.org/documentation/tspl/'}
for lang, old_url in old_urls.items():
 if f"languages WHERE slug='{lang}'" in sql and f"AND s.source_url='{old_url}'" not in sql:
  fail(f'{lang}: V47 lacks the original source URL guard {old_url}')
for kind in ('OFFICIAL_DOCUMENTATION','AUTHORITATIVE_REFERENCE'):
 expected_kind_count=252 if kind=='OFFICIAL_DOCUMENTATION' else 36
 if len(re.findall(rf"(?m)^UPDATE learning_content_sources s SET .*?AND s.source_kind='{kind}'",sql))!=expected_kind_count:
  fail(f'{kind} source update count must be {expected_kind_count}')
if sql.count("AND x.status='DRAFT'")!=252 or sql.count("AND x.review_status='DRAFT'")!=252:
 fail('all content updates must require both DRAFT guards')
if sql.count("AND s.source_review_status='PENDING'")!=288:
 fail('all source updates must require PENDING guard')
if len(re.findall(r"(?m)^UPDATE learning_content_sources s SET .*?s\.source_review_status='PENDING'",sql))!=288:
 fail('all source updates must leave source review PENDING')
if not all(token in sql for token in ('source_reviewed_by=NULL','source_reviewed_at=NULL','source_review_notes=NULL')):
 fail('source review metadata reset fields missing')
if re.search(r'(?im)^\s*(INSERT|DELETE|ALTER|DROP|CREATE|TRUNCATE|REPLACE)\b',sql):
 fail('migration contains a non-UPDATE data/schema mutation')
if re.search(r"(?:status|review_status|source_review_status)\s*=\s*'(?:(?:PUBLISHED)|(?:VERIFIED))'",sql,re.I):
 fail('migration promotes content or source review')
if sql.count('SET NAMES utf8mb4;')!=1: fail('UTF-8 session setup missing/duplicated')
print(f'PASS V47 static SQL: {statements} statements; 540 UPDATEs (252 content + 252 OFFICIAL_DOCUMENTATION + 36 AUTHORITATIVE_REFERENCE); DRAFT/PENDING guards and SQL lexical structure verified.')
print('NOTE: MySQL parser execution, transactional behavior and Flyway clean-install/upgrade remain NOT RUN.')
