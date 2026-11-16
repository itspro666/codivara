#!/usr/bin/env python3
"""Static release-gate validator for the V38 non-Python content revision.

This checks inventory, draft-only policy, non-generic content markers and the
UPDATE-only shape of V38. It does not execute MySQL, Flyway, or code examples.
"""
from __future__ import annotations
import json
import re
from collections import Counter
from pathlib import Path
from validate_learning_library import lex_mysql, fail

ROOT = Path(__file__).resolve().parents[1]
LIB = ROOT / 'content' / 'library'
MIG = ROOT / 'backend' / 'src' / 'main' / 'resources' / 'db' / 'migration' / 'V38__deepen_non_python_learning_tracks.sql'
EXPECTED_LANGS = {
    'javascript', 'java', 'c', 'cpp', 'csharp', 'typescript', 'php', 'go',
    'rust', 'kotlin', 'swift', 'ruby', 'dart', 'sql'
}


def split_sql_statements(sql: str) -> list[str]:
    parts, start = [], 0
    single = double = backtick = False
    i = 0
    while i < len(sql):
        ch = sql[i]
        nxt = sql[i + 1] if i + 1 < len(sql) else ''
        if not (single or double or backtick):
            if ch == '-' and nxt == '-':
                end = sql.find('\n', i)
                i = len(sql) if end < 0 else end + 1
                continue
            if ch == '/' and nxt == '*':
                end = sql.find('*/', i + 2)
                if end < 0: fail('unterminated SQL block comment')
                i = end + 2
                continue
            if ch == "'": single = True
            elif ch == '"': double = True
            elif ch == '`': backtick = True
            elif ch == ';':
                parts.append(sql[start:i].strip())
                start = i + 1
        else:
            if single and ch == "'":
                if nxt == "'": i += 1
                else: single = False
            elif double and ch == '"':
                if nxt == '"': i += 1
                else: double = False
            elif backtick and ch == '`':
                if nxt == '`': i += 1
                else: backtick = False
            elif ch == '\\' and (single or double):
                i += 1
        i += 1
    tail = sql[start:].strip()
    if tail: parts.append(tail)
    if single or double or backtick: fail('unterminated SQL quote')
    return [part for part in parts if part]

def main() -> None:
    non_python = sorted(p.name for p in LIB.iterdir() if p.is_dir() and p.name != 'python')
    if set(non_python) != EXPECTED_LANGS:
        fail(f'non-Python language folders differ: {non_python}')

    topics = 0
    counts = Counter()
    code_examples = 0
    authoring_scaffolds = Counter()
    for lang in non_python:
        topic_dirs = sorted(p for p in (LIB / lang).iterdir() if p.is_dir())
        if len(topic_dirs) != 12:
            fail(f'{lang}: expected 12 topics, found {len(topic_dirs)}')
        for topic_dir in topic_dirs:
            topics += 1
            for kind in ('reference', 'tutorial', 'interview'):
                path = topic_dir / f'{kind}.md'
                if not path.is_file():
                    fail(f'missing record: {path.relative_to(ROOT)}')
                text = path.read_text(encoding='utf-8')
                if '\nStatus: DRAFT\n' not in text:
                    fail(f'non-DRAFT record: {path.relative_to(ROOT)}')
                if 'PENDING_INDEPENDENT_REVIEW' not in text:
                    fail(f'independent review is not explicitly pending: {path.relative_to(ROOT)}')
                if 'exact clause/API entry not yet verified' not in text and 'exact clause/API entry' not in text:
                    if 'exact section' not in text.lower() and 'source sections checked' not in text.lower() and 'source sections identified' not in text.lower() and 'exact official sections identified' not in text.lower() and 'topic-specific official source locations' not in text.lower():
                        fail(f'source section gap is not explicit: {path.relative_to(ROOT)}')
                if kind == 'reference' and 'Before treating this example as a complete treatment' in text:
                    authoring_scaffolds['reference'] += 1
                if kind == 'tutorial' and 'Demonstrate the central contract of' in text:
                    authoring_scaffolds['tutorial'] += 1
                if kind == 'interview' and 'A technically strong answer distinguishes' in text and 'Use the companion lab as a starting point' in text:
                    authoring_scaffolds['interview'] += 1
                if kind in ('reference', 'tutorial'):
                    if 'PENDING_TRUSTED_RUNNER' not in text:
                        fail(f'trusted-runner gate is not explicit: {path.relative_to(ROOT)}')
                    if '```' not in text:
                        fail(f'code example missing: {path.relative_to(ROOT)}')
                    code_examples += 1
                counts[kind] += 1

    if topics != 168:
        fail(f'expected 168 non-Python topics, found {topics}')
    if counts != Counter({'reference': 168, 'tutorial': 168, 'interview': 168}):
        fail(f'record counts differ: {counts}')
    if authoring_scaffolds != Counter():
        fail(f'expected no legacy authoring scaffolds after V58; found {authoring_scaffolds}')

    catalogue = json.loads((ROOT / 'content' / 'source-catalogue.json').read_text(encoding='utf-8'))
    language_entries = {item['slug']: item for item in catalogue['languages']}
    source_pending = source_checked = source_partial = source_mapped = 0
    for lang in EXPECTED_LANGS:
        item = language_entries.get(lang)
        if not item or len(item.get('topics', [])) != 12:
            fail(f'source catalogue missing 12 topics for {lang}')
        for topic in item['topics']:
            sr = topic.get('sourceReview', {})
            status = sr.get('status')
            refs = sr.get('references', [])
            if status == 'EXACT_SECTION_NOT_YET_VERIFIED':
                if refs:
                    fail(f'{lang}/{topic.get("slug")}: pending source review must not contain claimed exact references')
                source_pending += 1
            elif status in ('SOURCE_SECTIONS_CHECKED_EDITORIAL_REVIEW_PENDING', 'EXACT_OFFICIAL_SECTIONS_IDENTIFIED_AND_OPENED_EDITORIAL_REVIEW_PENDING'):
                if not refs or any(not r.get('url') or not r.get('section') for r in refs):
                    fail(f'{lang}/{topic.get("slug")}: checked source mapping is incomplete')
                if not sr.get('accessedOn') or not ('opened and checked' in sr.get('notes', '') or 'identified and opened' in sr.get('notes', '') or 'located and opened' in sr.get('notes', '')):
                    fail(f'{lang}/{topic.get("slug")}: checked source mapping lacks provenance')
                source_checked += 1
            elif status == 'TOPIC_SPECIFIC_SECTION_URLS_MAPPED_EDITORIAL_REVIEW_PENDING':
                if not refs or any(not r.get('url') or not r.get('section') for r in refs):
                    fail(f'{lang}/{topic.get("slug")}: topic-specific mapping is incomplete')
                if not sr.get('accessedOn') or 'Mapped official section/page references' not in sr.get('notes', ''):
                    fail(f'{lang}/{topic.get("slug")}: mapped source provenance is incomplete')
                source_mapped += 1
            elif status == 'PARTIAL_SOURCE_MAPPING_REVIEW_PENDING':
                if not refs or 'Runtime validation' not in sr.get('notes', ''):
                    fail(f'{lang}/{topic.get("slug")}: partial source mapping must explain the runtime-validation gap')
                source_partial += 1
            else:
                fail(f'{lang}/{topic.get("slug")}: unknown source review status {status!r}')
    if (source_pending, source_checked, source_partial, source_mapped) != (0, 84, 0, 84):
        fail(f'current source catalogue counts expected pending=0 checked=84 partial=0 mapped=84; got pending={source_pending} checked={source_checked} partial={source_partial} mapped={source_mapped}')

    revision = json.loads((ROOT / 'content' / 'non-python-track-revision-v1.json').read_text(encoding='utf-8'))
    expected = {
        'languageTracksRevised': 14,
        'topicsRevised': 168,
        'contentRecordsRevised': 504,
        'status': 'DRAFT',
        'sourceSectionReview': 'TOPIC-LEVEL CANDIDATE MAPPINGS: 168/168 non-Python topics have topic-specific official page or section candidates (84 previously opened/checked and 84 newly mapped in V59). Independent source/claim review, edition reconciliation and source-row approval remain pending.',
        'editorialReview': 'PENDING_INDEPENDENT_REVIEW',
        'trustedRunnerVerification': 'PENDING_FOR_ALL_CODE_BEARING_RECORDS',
    }
    for key, value in expected.items():
        if revision.get(key) != value:
            fail(f'revision manifest {key} expected {value!r}, got {revision.get(key)!r}')

    if not MIG.is_file():
        fail('V38 migration is missing')
    sql = MIG.read_text(encoding='utf-8')
    statements, _ = lex_mysql(sql)
    expected_updates = {
        'language_reference_articles': 168,
        'tutorials': 168,
        'interview_questions': 168,
        'learning_content_sources': 504,
    }
    for table, expected_count in expected_updates.items():
        count = len(re.findall(r'(?im)^UPDATE\s+' + re.escape(table) + r'\s+(?:x|s)\b', sql))
        if count != expected_count:
            fail(f'V38 {table} UPDATE count expected {expected_count}, found {count}')
    if statements != 1009:
        fail(f'V38 expected 1009 statements (SET NAMES + 504 content updates + 504 source updates), found {statements}')
    if re.search(r"x\.status\s*=\s*'PUBLISHED'|x\.review_status\s*=\s*'VERIFIED'|s\.source_review_status\s*=\s*'VERIFIED'", sql, re.I):
        fail('V38 contains a content/source promotion assignment')
    parsed = split_sql_statements(re.sub(r'(?m)^\s*--.*$', '', sql))
    update_counts = Counter()
    allowed_starters = {'UPDATE', 'SET'}
    for statement in parsed:
        match = re.match(r'(?is)^UPDATE\s+(language_reference_articles|tutorials|interview_questions|learning_content_sources)\b', statement)
        if match:
            table = match.group(1).lower()
            update_counts[table] += 1
            if table in ('language_reference_articles', 'tutorials', 'interview_questions'):
                if not re.search(r"x\.status\s*=\s*'DRAFT'", statement, re.I):
                    fail(f'V38 {table} update lacks DRAFT status guard')
                if not re.search(r"x\.review_status\s*=\s*'DRAFT'", statement, re.I):
                    fail(f'V38 {table} update lacks DRAFT review_status guard')
            else:
                if not re.search(r"s\.source_review_status\s*=\s*'PENDING'", statement, re.I):
                    fail('V38 source update does not keep source review pending')
        else:
            first = re.match(r'(?is)^([A-Z]+)\b', statement)
            if not first or first.group(1).upper() not in allowed_starters:
                fail(f'V38 contains a non-UPDATE statement: {statement[:80]!r}')
    for table, expected_count in expected_updates.items():
        if update_counts[table] != expected_count:
            fail(f'V38 parsed {table} statement count expected {expected_count}, found {update_counts[table]}')
    if not re.search(r'(?im)^SET\s+NAMES\s+utf8mb4\s*;', sql):
        fail('V38 missing UTF-8 connection setup')

    print('PASS non-Python content inventory: 14 tracks / 168 topics / 504 DRAFT records')
    print('PASS record-specific draft gates: independent review and exact source review remain pending')
    print('PASS content authoring inventory: 504/504 non-Python records have topic-oriented reference/tutorial/interview drafts; independent editorial review and trusted-runner gates remain open')
    print(f'PASS code-bearing record placeholders: {code_examples}; trusted-runner verification remains pending')
    print('PASS current source catalogue: 84 previously checked + 84 new topic-level candidate mappings; 0 unmapped; independent review remains pending')
    print(f'PASS V38 static SQL shape: {statements} statements; 504 content updates + 504 source updates; UPDATE-only')
    print('NOTE: no MySQL/Flyway execution, code execution, source/editorial approval, or deployment test is performed here.')


if __name__ == '__main__':
    main()
