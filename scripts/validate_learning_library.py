#!/usr/bin/env python3
"""Validate Codivara's generated learning-library inventory and Flyway seed SQL.

This is a structural/static validator. It does not prove the factual accuracy of
lesson prose or execute any embedded sample programs.
"""
from __future__ import annotations
import json
import re
import importlib.util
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

def split_mysql_statements(sql: str) -> list[str]:
    """Return SQL statements while respecting strings, identifiers and comments."""
    statements = []
    start = 0
    quote = None
    i = 0
    while i < len(sql):
        ch = sql[i]
        nxt = sql[i+1] if i+1 < len(sql) else ''
        if quote:
            if quote in ("'", '"') and ch == '\\':
                i += 2
                continue
            if ch == quote:
                if nxt == quote:
                    i += 2
                    continue
                quote = None
        else:
            if ch == '-' and nxt == '-':
                end = sql.find('\n', i)
                i = len(sql) if end < 0 else end + 1
                continue
            if ch == '/' and nxt == '*':
                end = sql.find('*/', i+2)
                if end < 0:
                    fail('unterminated SQL block comment')
                i = end + 2
                continue
            if ch in ("'", '"', chr(96)):
                quote = ch
            elif ch == ';':
                statement = sql[start:i+1].strip()
                if statement:
                    statements.append(statement)
                start = i + 1
        i += 1
    tail = sql[start:].strip()
    if tail:
        statements.append(tail)
    if quote:
        fail('unterminated SQL quote while splitting migration')
    return statements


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
    version_block = re.search(r'^DB_LANGUAGE_VERSIONS\s*=\s*\{([\s\S]*?)^\}', builder, re.MULTILINE)
    if not version_block:
        fail('learning-library builder is missing DB_LANGUAGE_VERSIONS')
    db_versions = dict(re.findall(r"^\s*'([^']+)'\s*:\s*'([^']*)',\s*$", version_block.group(1), re.MULTILINE))
    if set(db_versions) != EXPECTED_LANGS:
        fail(f'DB language-version map does not cover all 15 languages: {sorted(set(db_versions))}')
    oversized_db_versions = {name: len(value) for name, value in db_versions.items() if len(value) > 80}
    if oversized_db_versions:
        fail(f'generated language_version values exceed VARCHAR(80): {oversized_db_versions}')
    source_versions = re.findall(r"'source_version'\s*:\s*'([^']*)'", builder)
    if len(source_versions) != 15 or any(len(value) > 160 for value in source_versions):
        fail('source_version metadata must define 15 values, each fitting VARCHAR(160)')
    print('Generated language_version labels: 15/15 fit VARCHAR(80); source version metadata fits VARCHAR(160)')
    # V38 stores compact database labels while retaining the full source baseline separately.
    builder_path = ROOT / 'scripts/build_non_python_learning_tracks_v1.py'
    spec = importlib.util.spec_from_file_location('codivara_non_python_track_builder', builder_path)
    if spec is None or spec.loader is None:
        fail('V38 generator could not be loaded for deterministic validation')
    v38_builder = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(v38_builder)
    v38_records = v38_builder.make_records()
    expected_v38 = v38_builder.build_v38_legacy_sql(v38_records)
    v38_path = MIG/'V38__deepen_non_python_learning_tracks.sql'
    if not v38_path.is_file():
        fail('V38 migration is missing')
    v38_sql = v38_path.read_text(encoding='utf-8')
    if v38_sql != expected_v38:
        fail('V38 migration is not synchronized with its deterministic content generator')
    v58_path = MIG/'V58__preserve_v38_wording_corrections.sql'
    if not v58_path.is_file():
        fail('V58 forward wording migration is missing')
    v58_sql = v58_path.read_text(encoding='utf-8')
    if v58_sql != v38_builder.build_v58_sql():
        fail('V58 wording migration is not synchronized with its deterministic generator')
    v5_sql = (MIG/'V5__separate_learning_content_domains.sql').read_text(encoding='utf-8')
    language_widths = {int(value) for value in re.findall(r'\blanguage_version\s+VARCHAR\((\d+)\)', v5_sql, re.I)}
    if len(language_widths) != 1:
        fail('V5 language_version column width is missing or inconsistent')
    language_width = next(iter(language_widths))
    v7_sql = (MIG/'V7__learning_source_traceability_and_code_verification.sql').read_text(encoding='utf-8')
    source_width_match = re.search(r'\bsource_version\s+VARCHAR\((\d+)\)', v7_sql, re.I)
    if not source_width_match:
        fail('V7 source_version column width could not be determined')
    source_width = int(source_width_match.group(1))
    v38_language_values = [value.replace("''", "'") for value in re.findall(
        r"\bx\.language_version\s*=\s*'((?:''|[^'])*)'", v38_sql, re.I
    )]
    expected_language_updates = sum(record['kind'] in ('REFERENCE', 'TUTORIAL') for record in v38_records)
    if len(v38_language_values) != expected_language_updates:
        fail(f'V38 language_version update count: expected {expected_language_updates}, got {len(v38_language_values)}')
    oversized_v38 = [len(value) for value in v38_language_values if len(value) > language_width]
    if oversized_v38:
        fail(f'V38 language_version values exceed VARCHAR({language_width}): {oversized_v38[:10]}')
    v38_source_values = [value.replace("''", "'") for value in re.findall(
        r"\bs\.source_version\s*=\s*'((?:''|[^'])*)'", v38_sql, re.I
    )]
    if len(v38_source_values) != len(v38_records):
        fail(f'V38 source_version update count: expected {len(v38_records)}, got {len(v38_source_values)}')
    oversized_source = [len(value) for value in v38_source_values if len(value) > source_width]
    if oversized_source:
        fail(f'V38 source_version values exceed VARCHAR({source_width}): {oversized_source[:10]}')
    # Guard later authoring migrations too: literal language_version updates must
    # always fit the existing VARCHAR width, without narrowing rich source metadata.
    for migration_path in sorted(MIG.glob('V*.sql')):
        match = re.match(r'V(\d+)_', migration_path.name)
        if not match or int(match.group(1)) < 38:
            continue
        migration_sql = migration_path.read_text(encoding='utf-8')
        values = [value.replace("''", "'") for value in re.findall(
            r"(?:\b[A-Za-z_][A-Za-z0-9_]*\.)?language_version\s*=\s*'((?:''|[^'])*)'",
            migration_sql, re.I
        )]
        oversized = [len(value) for value in values if len(value) > language_width]
        if oversized:
            fail(f'{migration_path.name} language_version value exceeds VARCHAR({language_width}): {oversized[:10]}')
    print(f'V38 deterministic generation: {len(v38_records)} draft records; {len(v38_language_values)} compact language labels fit VARCHAR({language_width}); {len(v38_source_values)} full source baselines fit VARCHAR({source_width})')
    # These authored-track migrations must only use columns present in the
    # existing V5 content schema. Draft status and review guards remain intact.
    draft_track_migrations = (
        ('V41__author_java_learning_track.sql', 'scripts/build_java_track_session1_v53.py', 12, 36),
        ('V42__author_remaining_mysql_sql_learning_topics.sql', 'scripts/build_sql_track_session1_v54.py', 12, 36),
        ('V44__author_typescript_learning_track.sql', 'scripts/build_typescript_track_session1_v56.py', 12, 36),
        ('V45__author_c_learning_track.sql', 'scripts/build_c_track_session1_v57.py', 12, 36),
        ('V46__author_remaining_language_tracks.sql', 'scripts/build_remaining_tracks_session1_v58.py', 84, 0),
    )
    for migration_name, builder_name, expected_per_table, expected_source_updates in draft_track_migrations:
        migration_sql = (MIG/migration_name).read_text(encoding='utf-8')
        builder_text = (ROOT/builder_name).read_text(encoding='utf-8')
        migration_lines = migration_sql.splitlines()
        set_names_index = next(
            (index for index, line in enumerate(migration_lines)
             if line.strip().upper() == 'SET NAMES UTF8MB4;'),
            None
        )
        if set_names_index is None:
            fail(f'{migration_name} is missing its SET NAMES utf8mb4 preamble')
        invalid_preamble = [
            (index + 1, line) for index, line in enumerate(migration_lines[:set_names_index])
            if line.strip() and not line.lstrip().startswith('--')
        ]
        if invalid_preamble:
            fail(f'{migration_name} has non-comment text before SET NAMES: {invalid_preamble[:5]}')
        sql_statement_count, _ = lex_mysql(migration_sql)
        if sql_statement_count < 2:
            fail(f'{migration_name} does not contain expected content update statements')
        if 'published_at' in migration_sql or 'published_at' in builder_text:
            fail(f'{migration_name} or {builder_name} references published_at, which is absent from the V5 content schema')
        content_updates = 0
        for table in ('language_reference_articles', 'tutorials', 'interview_questions'):
            updates = len(re.findall(r'UPDATE\s+'+re.escape(table)+r'\s+x\b', migration_sql, re.I))
            if updates != expected_per_table:
                fail(f'{migration_name} {table} updates: expected {expected_per_table}, got {updates}')
            content_updates += updates
        draft_set = len(re.findall(r"x\.status='DRAFT'\s*,\s*x\.review_status='DRAFT'", migration_sql))
        draft_where = len(re.findall(r"x\.status='DRAFT'\s+AND\s+x\.review_status='DRAFT'", migration_sql))
        source_updates = len(re.findall(r'UPDATE\s+learning_content_sources\s+s\b', migration_sql, re.I))
        interview_statements = [
            statement for statement in split_mysql_statements(migration_sql)
            if re.search(r'\bUPDATE\s+interview_questions\s+x\b', statement, re.I)
        ]
        if len(interview_statements) != expected_per_table:
            fail(f'{migration_name} interview updates: expected {expected_per_table}, got {len(interview_statements)}')
        if 'interview_fields(' not in builder_text or 'x.question_text=' not in builder_text:
            fail(f'{builder_name} must generate structured interview-question fields')
        required_interview_fields = (
            'question_text', 'short_answer', 'detailed_answer',
            'follow_up_questions', 'interviewer_intent', 'code_language',
            'code_example', 'status', 'review_status', 'code_verification_status',
        )
        for index, statement in enumerate(interview_statements, 1):
            if re.search(r'\bx\.content_markdown\b', statement, re.I):
                fail(f'{migration_name} interview update {index} writes nonexistent interview_questions.content_markdown')
            missing_fields = [
                field for field in required_interview_fields
                if not re.search(r'\bx\.'+re.escape(field)+r'\s*=', statement, re.I)
            ]
            if missing_fields:
                fail(f'{migration_name} interview update {index} omits structured fields: {missing_fields}')
            if "x.status='DRAFT'" not in statement or "x.review_status='DRAFT'" not in statement:
                fail(f'{migration_name} interview update {index} must stay DRAFT-only')
            if "x.code_verification_status='PENDING'" not in statement:
                fail(f'{migration_name} interview update {index} must keep embedded code unverified')
        if draft_set != content_updates or draft_where != content_updates or source_updates != expected_source_updates:
            fail(f'{migration_name} draft/source guards mismatch: SET={draft_set}, WHERE={draft_where}, source={source_updates}, content={content_updates}')
    print('V41/V42/V44/V45/V46 schema guards: authored content is DRAFT-only; interview questions use structured schema columns and remain unverified')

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
