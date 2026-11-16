#!/usr/bin/env python3
"""Build V69 cumulatively from the exact V68 archive and verify archive integrity."""
from __future__ import annotations
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
import hashlib, json, os, time

ROOT = Path(__file__).resolve().parents[1]
BASE = Path('/mnt/data/Codivara-Session1-Checkpoint-2026-11-15-V68-RUST-TRACK-COMPLETION.zip')
OUT = Path('/mnt/data/Codivara-Session1-Checkpoint-2026-11-15-V69-SWIFT-TRACK-COMPLETION.zip')
MANIFEST = Path('/mnt/data/Codivara-Session1-Checkpoint-2026-11-15-V69-SWIFT-TRACK-COMPLETION.manifest.json')
V68_MANIFEST = Path('/mnt/data/Codivara-Session1-Checkpoint-2026-11-15-V68-RUST-TRACK-COMPLETION.manifest.json')


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def is_env_path(name: str) -> bool:
    parts = Path(name).parts
    return any(part == '.env' or part.startswith('.env.') for part in parts)


def project_files() -> dict[str, Path]:
    found: dict[str, Path] = {}
    for current, dirs, files in os.walk(ROOT):
        dirs[:] = [d for d in dirs if d not in {'.git', '__pycache__', '.build', '.swiftpm'} and not is_env_path(d)]
        base = Path(current)
        for filename in files:
            rel = (base / filename).relative_to(ROOT).as_posix()
            # The environment-file exclusion is checked before any file stat/read.
            if is_env_path(rel) or filename.endswith(('.pyc', '.pyo')) or filename == '.DS_Store':
                continue
            found[rel] = base / filename
    return found

assert BASE.is_file(), BASE
assert V68_MANIFEST.is_file(), V68_MANIFEST
base_manifest = json.loads(V68_MANIFEST.read_text(encoding='utf-8'))
base_hash = sha256(BASE.read_bytes())
assert base_hash == base_manifest['sha256'], (base_hash, base_manifest['sha256'])

project = project_files()
changed_existing: list[str] = []
added: list[str] = []
base_paths: set[str] = set()
written_hashes: dict[str, str] = {}
written_sizes: dict[str, int] = {}
base_env_entries: list[str] = []

with ZipFile(BASE, 'r') as zin:
    infos = zin.infolist()
    base_file_names = [i.filename for i in infos if not i.is_dir()]
    base_env_entries = [n for n in base_file_names if is_env_path(n)]
    if base_env_entries:
        raise RuntimeError('Baseline archive unexpectedly contains environment-file paths; no such files were read.')
    base_paths = set(base_file_names)
    missing = sorted(n for n in base_file_names if n not in project)
    if missing:
        raise RuntimeError(f'Working tree is missing baseline paths: {missing[:20]}')

    # New archive is constructed from V68 entries in their original order/metadata.
    with ZipFile(OUT, 'w', compression=ZIP_DEFLATED, compresslevel=8) as zout:
        for info in infos:
            if info.is_dir():
                zout.writestr(info, b'')
                continue
            name = info.filename
            if is_env_path(name):
                raise RuntimeError('Environment-file path encountered in baseline; refusing to inspect or package it.')
            baseline_bytes = zin.read(name)
            source_path = project[name]
            current_bytes = source_path.read_bytes()
            if sha256(current_bytes) == sha256(baseline_bytes):
                payload = baseline_bytes
            else:
                payload = current_bytes
                changed_existing.append(name)
            zout.writestr(info, payload)
            written_hashes[name] = sha256(payload)
            written_sizes[name] = len(payload)

        # Append only new project files (with explicit environment/build exclusions).
        for name, path in sorted(project.items()):
            if name in base_paths:
                continue
            if is_env_path(name):
                continue
            payload = path.read_bytes()
            zout.writestr(name, payload, compress_type=ZIP_DEFLATED, compresslevel=8)
            added.append(name)
            written_hashes[name] = sha256(payload)
            written_sizes[name] = len(payload)

# Validate CRC, baseline preservation, exact changed/addition sets, and no env-file names.
with ZipFile(OUT, 'r') as z:
    bad = z.testzip()
    if bad is not None:
        raise RuntimeError(f'ZIP CRC failure: {bad}')
    output_names = [i.filename for i in z.infolist() if not i.is_dir()]
    output_env = [n for n in output_names if is_env_path(n)]
    if output_env:
        raise RuntimeError('Environment-file paths must not appear in the checkpoint.')
    output_paths = set(output_names)
    if not base_paths.issubset(output_paths):
        raise RuntimeError('Some V68 baseline paths were not preserved.')
    if len(output_names) != len(set(output_names)):
        raise RuntimeError('Duplicate archive paths found.')
    # Recheck every baseline path; unchanged content must be byte-identical to V68.
    with ZipFile(BASE, 'r') as base_zip:
        for name in base_paths:
            if name not in changed_existing and sha256(z.read(name)) != sha256(base_zip.read(name)):
                raise RuntimeError(f'Unexpected baseline content change: {name}')

archive_hash = sha256(OUT.read_bytes())
metrics = json.loads((ROOT/'docs/SESSION_1_CONTENT_GAP_METRICS_V69.json').read_text(encoding='utf-8'))
swift_validation = json.loads((ROOT/'docs/SWIFT_TRACK_VALIDATION_V69.json').read_text(encoding='utf-8'))
manifest = {
    'artifact': 'Codivara Session 1 cumulative checkpoint V69 — Swift track completion',
    'baseline': 'V68 Rust track completion',
    'created_on': '2026-11-15',
    'archive': OUT.name,
    'archive_size_bytes': OUT.stat().st_size,
    'sha256': archive_hash,
    'zip_crc_test': 'PASS',
    'entry_count': len(output_names),
    'baseline_entry_count': len(base_paths),
    'baseline_sha256': base_hash,
    'baseline_paths_preserved': True,
    'changed_existing_paths': len(changed_existing),
    'added_paths': len(added),
    'env_entries_in_baseline': len(base_env_entries),
    'env_entries_in_archive': len(output_env),
    'swift_track': {
        'topics': swift_validation['topics'],
        'records': swift_validation['records'],
        'words': swift_validation['total_words'],
        'minimum_words_per_record': swift_validation['minimum_words_per_record'],
        'status': 'DRAFT',
        'publication': 'NOT_PUBLISHED',
        'static_validator': 'PASS',
        'compiler': swift_validation['compiler'],
        'host_target': swift_validation['host_target'],
        'compile_passed': swift_validation['reference_compile_passed'],
        'runtime_passed': swift_validation['reference_runtime_passed'],
        'swiftpm_test': 'ONE_SWIFT_TESTING_ASSERTION_PASSED',
        'trusted_runner': 'PENDING',
        'apple_platform_matrix': 'NOT_RUN'
    },
    'whole_library': {
        'tracks': metrics['inventory']['language_tracks'],
        'topics': metrics['inventory']['topic_directories'],
        'records': metrics['inventory']['markdown_records'],
        'missing_markdown_files': len(metrics['inventory']['missing_expected_files']),
        'draft_records_missing': metrics['inventory']['records_missing_draft_marker'],
        'records_without_explicit_not_published_annotation': metrics['inventory']['records_without_explicit_not_published_annotation'],
        'records_missing_source_section_marker': metrics['inventory']['records_missing_source_section_marker'],
        'remaining_template_flags': metrics['detected_reusable_authoring_patterns']['records_needing_substantive_reauthoring'],
        'remaining_cross_topic_duplicate_reference_reuses': metrics['duplicate_reference_examples_across_topics']['duplicate_reuse_count'],
        'swift_evidence_hashes_matched': metrics['execution_evidence_hash_linkage']['Swift']['matched']
    },
    'changed_paths': sorted(changed_existing),
    'added_paths_list': sorted(added),
    'env_policy': 'No .env or .env.* paths were read, modified or included.'
}
MANIFEST.write_text(json.dumps(manifest, indent=2, ensure_ascii=False)+'\n', encoding='utf-8')
print(json.dumps({
    'archive':str(OUT), 'size_bytes':manifest['archive_size_bytes'], 'sha256':archive_hash,
    'entry_count':len(output_names), 'baseline_entries_preserved':len(base_paths),
    'changed_existing_paths':len(changed_existing), 'added_paths':len(added),
    'env_entries':len(output_env), 'zip_crc_test':'PASS'
}, indent=2))
print('Manifest:', MANIFEST)
