#!/usr/bin/env python3
"""Static validation of all 12 substantive MySQL 8.4 SQL topic drafts.

Does not execute SQL, validate MySQL syntax against a server, approve sources,
or grant publication eligibility.
"""
from __future__ import annotations
import json, re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
CAT=ROOT/'content/source-catalogue.json'
MAP=ROOT/'content/sql-track-source-mapping-v1.json'
REV=ROOT/'content/sql-track-revision-v2.json'
MIG=ROOT/'backend/src/main/resources/db/migration/V42__author_remaining_mysql_sql_learning_topics.sql'
EXPECTED={
'relational-model-tables-and-sql-dialects','select-projection-filtering-and-ordering','null-semantics-and-three-valued-logic','joins-set-operations-and-relationships','aggregate-functions-group-by-and-having','subqueries-ctes-and-recursive-queries','insert-update-delete-and-merge','constraints-keys-and-data-integrity','transactions-isolation-and-locking','indexes-query-plans-and-optimization','views-procedures-triggers-and-functions','window-functions-and-analytical-queries'}

def fail(msg): raise SystemExit('FAIL: '+msg)
cat=json.loads(CAT.read_text(encoding='utf-8'))
sm=json.loads(MAP.read_text(encoding='utf-8'))
rev=json.loads(REV.read_text(encoding='utf-8'))
sql=next((x for x in cat['languages'] if x['slug']=='sql'),None)
if not sql: fail('SQL catalogue track missing')
if len(sql['topics'])!=12 or {t['slug'] for t in sql['topics']}!=EXPECTED: fail('SQL topic catalogue does not match the 12 mapped topics')
if sm.get('topicCount')!=12 or set(sm.get('topics',{}))!=EXPECTED: fail('SQL exact source mapping inventory mismatch')
if sm.get('status')!='EXACT_OFFICIAL_SECTIONS_IDENTIFIED_AND_OPENED_EDITORIAL_REVIEW_PENDING': fail('SQL sources must remain pending independent editorial review')
for topic in sql['topics']:
    slug=topic['slug']; refs=sm['topics'][slug]
    if not refs or topic.get('sourceReview',{}).get('references')!=refs: fail(f'source map mismatch: {slug}')
    if topic.get('sourceReview',{}).get('status')!='EXACT_OFFICIAL_SECTIONS_IDENTIFIED_AND_OPENED_EDITORIAL_REVIEW_PENDING': fail(f'source status mismatch: {slug}')
    if any(not r.get('url','').startswith('https://dev.mysql.com/doc/refman/8.4/en/') or not r.get('section') for r in refs): fail(f'non-MySQL 8.4 or incomplete source reference: {slug}')
    urls={r['url'] for r in refs}
    for kind in ('reference','tutorial','interview'):
        p=ROOT/'content/library/sql'/slug/f'{kind}.md'
        if not p.is_file(): fail(f'missing {p.relative_to(ROOT)}')
        body=p.read_text(encoding='utf-8')
        if len(body.split())<400: fail(f'insufficiently substantive {kind} draft: {slug}')
        if 'Status: DRAFT' not in body or ('NOT_PUBLISHED' not in body and 'not published' not in body.lower()) or ('PENDING_INDEPENDENT_REVIEW' not in body and 'independent editorial review pending' not in body.lower() and 'independent technical/editorial review: pending' not in body.lower()): fail(f'publication/review gate missing: {slug}/{kind}')
        if ('PENDING_TRUSTED_RUNNER' not in body and 'trusted-runner execution: PENDING' not in body) or ('PENDING_MYSQL_FLYWAY' not in body and 'Flyway migration validation' not in body): fail(f'execution gates missing: {slug}/{kind}')
        if not any(url in body for url in urls): fail(f'official source URL absent: {slug}/{kind}')
        if 'TODO' in body or 'Lorem ipsum' in body or 'Demonstrate the central contract of' in body: fail(f'authoring placeholder remains in {slug}/{kind}')
        if kind in ('reference','tutorial') and '```sql' not in body: fail(f'MySQL SQL example missing from {slug}/{kind}')
        if kind=='tutorial' and not (('## Guided procedure' in body and '## Challenge' in body and '## Evidence to capture' in body) or ('## Step 1' in body and '## Exercises' in body and '## Verification record required before publication' in body)): fail(f'incomplete lab structure: {slug}')
        if kind=='interview' and not (('## Short answer' in body and '## Detailed answer' in body and '## Follow-up questions' in body and '## Evaluation rubric' in body) or ('## Interview-ready answer' in body and '## Detailed answer' in body and '## Follow-up questions' in body)): fail(f'incomplete interview structure: {slug}')
        # MySQL 8.4-specific safety checks for labs that use constraints, locks and views.
        if slug in ('constraints-keys-and-data-integrity','transactions-isolation-and-locking','views-procedures-triggers-and-functions'):
            code_blocks=re.findall(r'```sql\s*\n(.*?)```',body,re.S|re.I)
            if not code_blocks: fail(f'missing executable SQL block for guarded-object topic: {slug}/{kind}')
            sql_example=code_blocks[0].upper()
            if 'DISPOSABLE SCHEMA' not in body.upper(): fail(f'persistent SQL lab lacks disposable-schema warning: {slug}/{kind}')
            if slug=='constraints-keys-and-data-integrity':
                if 'CREATE TEMPORARY TABLE' in sql_example or 'FOREIGN KEY' not in sql_example or 'ENGINE=INNODB' not in sql_example:
                    fail(f'foreign-key lab must use regular InnoDB parent/child tables (MySQL temporary-table FK restriction): {kind}')
            elif slug=='transactions-isolation-and-locking':
                if 'CREATE TEMPORARY TABLE' in sql_example or 'ENGINE=INNODB' not in sql_example or 'FOR UPDATE' not in sql_example or 'ROW_COUNT()' not in sql_example:
                    fail(f'concurrency lab must use a shared InnoDB table and checked locking update: {kind}')
            elif slug=='views-procedures-triggers-and-functions':
                if 'CREATE TEMPORARY TABLE' in sql_example or 'SQL SECURITY INVOKER' not in sql_example or 'CREATE OR REPLACE' not in sql_example or 'CREATE TABLE' not in sql_example:
                    fail(f'view lab must use a regular base table and explicit INVOKER security: {kind}')
if rev.get('topicCount')!=12 or rev.get('topicsAuthored')!=10 or rev.get('contentRecordsAuthored')!=30 or rev.get('substantiveTopicDrafts')!=12: fail('revision manifest counts do not match the completed SQL draft set')
if rev.get('contentStatus')!='DRAFT' or rev.get('publicationStatus')!='NOT_PUBLISHED' or rev.get('editorialReviewStatus')!='PENDING_INDEPENDENT_REVIEW': fail('SQL revision manifest must remain draft-only')
if rev.get('mysqlExecution')!='NOT_RUN_NO_MYSQL_SERVER_OR_CLIENT_IN_AUTHORING_ENVIRONMENT' or rev.get('trustedRunnerExecution')!='PENDING_FOR_ALL_CODE_BEARING_RECORDS': fail('SQL execution evidence was overstated')
text=MIG.read_text(encoding='utf-8')
def split_mysql_statements(sql_text: str) -> list[str]:
    statements=[]; buf=[]; i=0; in_quote=False
    while i < len(sql_text):
        ch=sql_text[i]
        if in_quote:
            buf.append(ch)
            if ch=='\\' and i+1<len(sql_text):
                i+=1; buf.append(sql_text[i])
            elif ch=="'":
                if i+1<len(sql_text) and sql_text[i+1]=="'":
                    i+=1; buf.append(sql_text[i])
                else: in_quote=False
        else:
            if ch=="'": in_quote=True; buf.append(ch)
            elif ch=='-' and i+1<len(sql_text) and sql_text[i+1]=='-':
                while i<len(sql_text) and sql_text[i]!='\n': i+=1
                buf.append('\n')
            elif ch=='/' and i+1<len(sql_text) and sql_text[i+1]=='*':
                i+=2
                while i+1<len(sql_text) and not (sql_text[i]=='*' and sql_text[i+1]=='/'): i+=1
                i+=1
            elif ch==';':
                stmt=''.join(buf).strip()
                if stmt: statements.append(stmt)
                buf=[]
            else: buf.append(ch)
        i+=1
    tail=''.join(buf).strip()
    if tail: statements.append(tail)
    if in_quote: fail('unterminated SQL string literal in V42')
    return statements

statements=split_mysql_statements(text)
if len(statements)!=73: fail(f'expected 73 executable SQL statements, found {len(statements)}')
updates=[]
update_statements=[]
for statement in statements:
    match=re.match(r'UPDATE\s+([A-Za-z_][A-Za-z0-9_]*)\b',statement,re.I)
    if match: updates.append(match.group(1)); update_statements.append(statement)
    elif not re.match(r'SET\s+NAMES\s+utf8mb4\b',statement,re.I):
        fail('non-update-only V42 statement found: '+statement[:80].replace('\n',' '))
if len(updates)!=72: fail(f'expected 72 UPDATE statements, found {len(updates)}')
if updates.count('language_reference_articles')!=12 or updates.count('tutorials')!=12 or updates.count('interview_questions')!=12 or updates.count('learning_content_sources')!=36: fail('V42 table update distribution is wrong')

content_update_text='\n'.join(stmt for stmt,table in zip(update_statements,updates) if table in ('language_reference_articles','tutorials','interview_questions'))
source_update_text='\n'.join(stmt for stmt,table in zip(update_statements,updates) if table=='learning_content_sources')
for statement in (stmt for stmt,table in zip(update_statements,updates) if table in ('language_reference_articles','tutorials','interview_questions')):
    where_pos=statement.rfind("\nWHERE ")
    if where_pos<0: fail('content update lacks a final guarded WHERE clause')
    where_tail=statement[where_pos:]
    if "x.status='DRAFT'" not in where_tail or "x.review_status='DRAFT'" not in where_tail: fail('content update does not guard existing DRAFT state')
if len(re.findall(r"s\.source_review_status='PENDING'",source_update_text))!=36: fail('source updates do not preserve PENDING review status')
if re.search(r"status\s*=\s*'PUBLISHED'|review_status\s*=\s*'APPROVED'|published_at\s*=\s*CURRENT_TIMESTAMP",'\n'.join(update_statements),re.I): fail('publication promotion detected')
# Verify that the V42 columns actually exist in earlier migrations, without a live DB.
prior='\n'.join(p.read_text(encoding='utf-8') for p in (ROOT/'backend/src/main/resources/db/migration').glob('V[0-9]*.sql') if p.name!='V42__author_remaining_mysql_sql_learning_topics.sql')
for col in ('source_section_hint','source_version','source_review_status','source_reviewed_by','source_reviewed_at','source_review_notes'):
    if col not in prior: fail(f'V42 uses source column not found in earlier migrations: {col}')
print('PASS: SQL content 12/12 topics × 3 records; source map 12/12; all records DRAFT; 72 update-only V42 statements; previous migration columns statically present.')
print('OPEN: independent editorial/source review, trusted-runner execution, MySQL 8.4 SQL tests and live Flyway clean/upgrade rehearsals.')
