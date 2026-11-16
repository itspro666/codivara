#!/usr/bin/env python3
"""Validate Codivara's generated learning-library inventory and Flyway seed SQL.

This is a structural/static validator. It does not prove the factual accuracy of
lesson prose or execute any embedded sample programs.
"""
from __future__ import annotations
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MIG = ROOT / 'backend/src/main/resources/db/migration'
LIB = ROOT / 'content/library'
EXPECTED_LANGS = {
    'python','javascript','java','c','cpp','csharp','typescript','php','go',
    'rust','kotlin','swift','ruby','dart','sql'
}

def fail(message: str) -> None:
    raise SystemExit(f'FAIL: {message}')

def lex_mysql(sql: str) -> tuple[int, int]:
    """Count semicolon-terminated statements and check quotes/parens outside strings."""
    i = 0
    in_single = in_double = in_backtick = False
    parens = 0
    statements = 0
    while i < len(sql):
        ch = sql[i]
        nxt = sql[i+1] if i+1 < len(sql) else ''
        if not (in_single or in_double or in_backtick):
            if ch == '-' and nxt == '-':
                end = sql.find('\n', i)
                i = len(sql) if end < 0 else end + 1
                continue
            if ch == '/' and nxt == '*':
                end = sql.find('*/', i+2)
                if end < 0: fail('unterminated SQL block comment')
                i = end + 2
                continue
            if ch == "'": in_single = True
            elif ch == '"': in_double = True
            elif ch == '`': in_backtick = True
            elif ch == '(': parens += 1
            elif ch == ')':
                parens -= 1
                if parens < 0: fail('unbalanced SQL closing parenthesis')
            elif ch == ';': statements += 1
        else:
            if in_single and ch == "'":
                if nxt == "'": i += 1
                else: in_single = False
            elif in_double and ch == '"':
                if nxt == '"': i += 1
                else: in_double = False
            elif in_backtick and ch == '`':
                if nxt == '`': i += 1
                else: in_backtick = False
            elif ch == '\\' and (in_single or in_double):
                i += 1
        i += 1
    if in_single or in_double or in_backtick: fail('unterminated SQL string or identifier quote')
    if parens != 0: fail(f'unbalanced SQL parentheses: {parens}')
    if statements == 0: fail('no SQL statements found')
    return statements, parens

def main() -> None:
    manifest = json.loads((ROOT/'content/library-manifest.json').read_text(encoding='utf-8'))
    summary = json.loads((ROOT/'content/generation-summary.json').read_text(encoding='utf-8'))
    dirs = {p.name for p in LIB.iterdir() if p.is_dir()}
    if dirs != EXPECTED_LANGS:
        fail(f'language folders differ; missing={sorted(EXPECTED_LANGS-dirs)} extra={sorted(dirs-EXPECTED_LANGS)}')
    files = list(LIB.rglob('*.md'))
    if len(files) != 540: fail(f'expected 540 Markdown files, found {len(files)}')
    counts = Counter()
    missing = []
    statuses = Counter()
    for topic_dir in [p for p in LIB.glob('*/*') if p.is_dir()]:
        for kind in ('reference','tutorial','interview'):
            p = topic_dir / f'{kind}.md'
            if not p.exists():
                missing.append(str(p.relative_to(ROOT)))
                continue
            txt = p.read_text(encoding='utf-8')
            if '\nStatus: DRAFT\n' not in txt:
                fail(f'content is not marked DRAFT: {p.relative_to(ROOT)}')
            has_topic_source_locations = re.search(
                r'^## Topic-specific official source locations(?:\s|$)', txt, re.MULTILINE
            ) is not None
            if ('Primary source:' not in txt and 'Primary source portal:' not in txt and '## Source' not in txt and not has_topic_source_locations):
                fail(f'missing source block: {p.relative_to(ROOT)}')
            if len(txt.split()) < 90:
                fail(f'unusually short content record: {p.relative_to(ROOT)}')
            counts[kind] += 1
            statuses['DRAFT'] += 1
    if missing: fail(f'missing article variants: {missing[:5]}')
    if counts != Counter({'reference':180,'tutorial':180,'interview':180}):
        fail(f'content type counts are wrong: {counts}')
    if manifest.get('language_count') != 15 or manifest.get('topic_count') != 180:
        fail('manifest language/topic counts are wrong')
    if any(manifest.get(k) != 180 for k in ('reference_drafts','tutorial_drafts','interview_drafts')):
        fail('manifest content-record counts are wrong')

    # V6 curriculum version labels must fit the column contract created by V5.
    v5 = (MIG/'V5__separate_learning_content_domains.sql').read_text(encoding='utf-8')
    width_match = re.search(r'\bversion_label\s+VARCHAR\((\d+)\)', v5, re.I)
    if not width_match:
        fail('V5 curriculum version_label width could not be determined')
    version_label_width = int(width_match.group(1))
    v6 = (MIG/'V6__seed_codivara_language_curricula.sql').read_text(encoding='utf-8')
    version_labels = [value.replace("''", "'") for value in re.findall(
        r"INSERT\s+INTO\s+language_curricula\s*\([\s\S]*?\bSELECT\s+id\s*,\s*'((?:''|[^'])*)'",
        v6, re.I
    )]
    if len(version_labels) != 15:
        fail(f'V6 curriculum label count: expected 15, got {len(version_labels)}')
    oversized = [(index + 1, len(value)) for index, value in enumerate(version_labels) if len(value) > version_label_width]
    if oversized:
        fail(f'V6 curriculum version_label values exceed V5 VARCHAR({version_label_width}): {oversized}')
    print(f'V6 curriculum labels: {len(version_labels)} values fit V5 VARCHAR({version_label_width})')

    # Generated language_version columns are VARCHAR(80); keep rich source
    # version metadata separate in learning_content_sources (VARCHAR(160)).
    builder = (ROOT/'scripts/build_learning_library.py').read_text(encoding='utf-8')
    version_block = re.search(r'^DB_LANGUAGE_VERSIONS\\s*=\\s*\\{([\\s\\S]*?)^\\}', builder, re.MULTILINE)
    if not version_block:
        fail('learning-library builder is missing DB_LANGUAGE_VERSIONS')
    db_versions = dict(re.findall(r"^\\s*'([^']+)'\\s*:\\s*'([^']*)',\\s*$", version_block.group(1), re.MULTILINE))
    if set(db_versions) != EXPECTED_LANGS:
        fail(f'DB language-version map does not cover all 15 languages: {sorted(set(db_versions))}')
    oversized_db_versions = {name: len(value) for name, value in db_versions.items() if len(value) > 80}
    if oversized_db_versions:
        fail(f'generated language_version values exceed VARCHAR(80): {oversized_db_versions}')
    source_versions = re.findall(r"'source_version'\\s*:\\s*'([^']*)'", builder)
    if len(source_versions) != 15 or any(len(value) > 160 for value in source_versions):
        fail('source_version metadata must define 15 values, each fitting VARCHAR(160)')
    print('Generated language_version labels: 15/15 fit VARCHAR(80); source version metadata fits VARCHAR(160)')

    v8_path = MIG/'V8__seed_codivara_all_language_content_drafts.sql'
    v8 = v8_path.read_text(encoding='utf-8')
    for table, expected in {
        'language_reference_articles':180,
        'tutorials':180,
        'interview_questions':180,
        'learning_content_sources':576,
        'learning_content_links':360,
    }.items():
        n = len(re.findall(r'INSERT\s+INTO\s+'+re.escape(table)+r'\b', v8, re.I))
        if n != expected: fail(f'V8 insert count for {table}: expected {expected}, got {n}')
    for name in ('V7__learning_source_traceability_and_code_verification.sql',
                 'V8__seed_codivara_all_language_content_drafts.sql',
                 'V9__source_review_gate_for_learning_content.sql',
                 'V10__classify_manual_code_attestations.sql',
                 'V37__deepen_python_learning_track.sql'):
        sql = (MIG/name).read_text(encoding='utf-8')
        n, _ = lex_mysql(sql)
        print(f'{name}: {n} semicolon-terminated statements; lexical checks passed')
        if name.startswith('V37__'):
            for table in ('language_reference_articles', 'tutorials', 'interview_questions'):
                updates = len(re.findall(r'UPDATE\s+'+re.escape(table)+r'\s+x\b', sql, re.I))
                if updates != 12:
                    fail(f'V37 {table} updates: expected 12 draft-only topic updates, got {updates}')
            source_updates = len(re.findall(r'UPDATE\s+learning_content_sources\s+s\b', sql, re.I))
            source_inserts = len(re.findall(r'INSERT\s+INTO\s+learning_content_sources\b', sql, re.I))
            if source_updates != 36 or source_inserts != 54:
                fail(f'V37 source delta mismatch: expected 36 targeted source updates and 54 supporting inserts, got {source_updates}/{source_inserts}')
            if "status='PUBLISHED'" in sql or "review_status='VERIFIED'" in sql:
                fail('V37 must not promote or publish content')
            if "s.source_url='https://docs.python.org/3/reference/index.html'" not in sql:
                fail('V37 must target only the original V8 Python source row when repointing it')
    if 'PUBLISHED' in v8:
        # The word appears in comments describing publication constraints, but no row value may be published.
        if re.search(r",\s*'PUBLISHED'\s*[,)]", v8, re.I):
            fail('a V8 seed row appears to have status PUBLISHED')
    if not any(token in json.dumps(summary) for token in ('PENDING_VERIFICATION', 'PENDING_TRUSTED_RUNNER')):
        fail('summary does not state pending code verification')
    print('Languages:', len(dirs))
    print('Topics:', 180)
    print('Reference drafts:', counts['reference'])
    print('Tutorial drafts:', counts['tutorial'])
    print('Interview drafts:', counts['interview'])
    print('Markdown records:', len(files))
    print('Published records in V8 seed: 0 (all content rows are DRAFT)')
    print('NOTE: structural validation only; it does not certify content correctness or execute code.')

if __name__ == '__main__': main()
