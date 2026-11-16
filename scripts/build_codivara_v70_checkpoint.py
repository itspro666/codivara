#!/usr/bin/env python3
"""Build cumulative Codivara V70 from exact V69 and verify preservation/integrity."""
from __future__ import annotations
from pathlib import Path, PurePosixPath
from zipfile import ZipFile, ZIP_DEFLATED
import hashlib, json, os

ROOT = Path(__file__).resolve().parents[1]
BASE = Path('/mnt/data/v70_input/Codivara-Session1-Checkpoint-2026-11-15-V69-SWIFT-TRACK-COMPLETION.zip')
BASE_MANIFEST = Path('/mnt/data/v70_input/Codivara-Session1-Checkpoint-2026-11-15-V69-SWIFT-TRACK-COMPLETION.manifest.json')
OUT = Path('/mnt/data/Codivara-Session1-Checkpoint-2026-11-16-V70-METADATA-TRACEABILITY-COMPLETION.zip')
MANIFEST = Path('/mnt/data/Codivara-Session1-Checkpoint-2026-11-16-V70-METADATA-TRACEABILITY-COMPLETION.manifest.json')


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def is_env_path(name: str) -> bool:
    parts = PurePosixPath(name).parts
    return any(part == '.env' or part.startswith('.env.') for part in parts)


def project_files() -> dict[str, Path]:
    found: dict[str, Path] = {}
    for current, dirs, files in os.walk(ROOT):
        # Prune sensitive/environment directories before descending into them.
        dirs[:] = [d for d in dirs if d not in {'.git', '__pycache__', '.build', '.swiftpm'} and not is_env_path(d)]
        base = Path(current)
        for filename in files:
            rel = (base / filename).relative_to(ROOT).as_posix()
            # Exclude environment filenames before stat/read or archive inclusion.
            if is_env_path(rel) or filename.endswith(('.pyc', '.pyo')) or filename == '.DS_Store':
                continue
            found[rel] = base / filename
    return found

assert BASE.is_file(), BASE
assert BASE_MANIFEST.is_file(), BASE_MANIFEST
base_manifest = json.loads(BASE_MANIFEST.read_text(encoding='utf-8'))
base_hash = sha256(BASE.read_bytes())
assert base_hash == base_manifest['sha256'], (base_hash, base_manifest['sha256'])

project = project_files()
changed_existing: list[str] = []
added: list[str] = []
written_hashes: dict[str, str] = {}
written_sizes: dict[str, int] = {}

with ZipFile(BASE, 'r') as zin:
    infos = zin.infolist()
    base_file_infos = [i for i in infos if not i.is_dir()]
    base_file_names = [i.filename for i in base_file_infos]
    # Check archive member names only; if an env member existed, stop before reading it.
    base_env_entries = [n for n in base_file_names if is_env_path(n)]
    if base_env_entries:
        raise RuntimeError('Baseline contains environment-file paths; refusing to inspect or package them.')
    base_paths = set(base_file_names)
    missing = sorted(n for n in base_file_names if n not in project)
    if missing:
        raise RuntimeError(f'Working tree is missing baseline paths: {missing[:25]}')

    with ZipFile(OUT, 'w', compression=ZIP_DEFLATED, compresslevel=8) as zout:
        for info in infos:
            if info.is_dir():
                zout.writestr(info, b'')
                continue
            name = info.filename
            if is_env_path(name):
                raise RuntimeError('Environment-file path encountered; refusing to read/package it.')
            baseline_bytes = zin.read(name)
            current_bytes = project[name].read_bytes()
            if sha256(current_bytes) == sha256(baseline_bytes):
                payload = baseline_bytes
            else:
                payload = current_bytes
                changed_existing.append(name)
            zout.writestr(info, payload)
            written_hashes[name] = sha256(payload)
            written_sizes[name] = len(payload)

        for name, path in sorted(project.items()):
            if name in base_paths or is_env_path(name):
                continue
            payload = path.read_bytes()
            zout.writestr(name, payload, compress_type=ZIP_DEFLATED, compresslevel=8)
            added.append(name)
            written_hashes[name] = sha256(payload)
            written_sizes[name] = len(payload)

with ZipFile(OUT, 'r') as z:
    bad = z.testzip()
    if bad is not None:
        raise RuntimeError(f'ZIP CRC failure: {bad}')
    output_names = [i.filename for i in z.infolist() if not i.is_dir()]
    output_env = [n for n in output_names if is_env_path(n)]
    if output_env:
        raise RuntimeError('Environment-file paths found in output archive.')
    if len(output_names) != len(set(output_names)):
        raise RuntimeError('Duplicate archive paths found.')
    if not base_paths.issubset(set(output_names)):
        raise RuntimeError('Some V69 baseline paths are not preserved.')
    # Confirm every unchanged baseline payload is byte-identical to V69.
    with ZipFile(BASE, 'r') as bz:
        for name in base_paths - set(changed_existing):
            if sha256(z.read(name)) != sha256(bz.read(name)):
                raise RuntimeError(f'Unexpected baseline content mutation: {name}')

archive_hash = sha256(OUT.read_bytes())
metrics = json.loads((ROOT/'docs/SESSION_1_CONTENT_GAP_METRICS_V70.json').read_text(encoding='utf-8'))
validation = json.loads((ROOT/'docs/SESSION_1_METADATA_VALIDATION_V70.json').read_text(encoding='utf-8'))
metadata = json.loads((ROOT/'docs/SESSION_1_METADATA_COMPLETION_V70.json').read_text(encoding='utf-8'))
source_index = json.loads((ROOT/'docs/SESSION_1_SOURCE_TRACEABILITY_INDEX_V70.json').read_text(encoding='utf-8'))
manifest = {
    'artifact': 'Codivara Session 1 cumulative checkpoint V70 — publication and source traceability metadata completion',
    'baseline': 'V69 Swift track completion',
    'created_on': '2026-11-16',
    'archive': OUT.name,
    'archive_size_bytes': OUT.stat().st_size,
    'sha256': archive_hash,
    'zip_crc_test': 'PASS',
    'entry_count': len(output_names),
    'baseline_entry_count': len(base_file_names),
    'baseline_sha256': base_hash,
    'baseline_paths_preserved': True,
    'changed_existing_paths': len(changed_existing),
    'added_paths': len(added),
    'env_entries_in_baseline': len(base_env_entries),
    'env_entries_in_archive': len(output_env),
    'metadata_completion': {
        'publication_annotations_added': metadata['publication_annotations_added'],
        'publication_annotation_coverage': validation['records'] - validation['records_without_explicit_not_published_annotation'],
        'kotlin_source_sections_normalized': metadata['kotlin_source_sections_normalized'],
        'source_section_marker_coverage': validation['records'] - validation['records_missing_source_section_marker'],
        'publication_promotions': 0,
        'all_records_status': 'DRAFT',
        'all_records_publication': 'NOT_PUBLISHED'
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
        'remaining_cross_topic_duplicate_reference_reuses': metrics['duplicate_reference_examples_across_topics']['duplicate_reuse_count']
    },
    'source_traceability': {
        'topics': source_index['inventory']['topics'],
        'candidate_references': source_index['inventory']['candidate_references'],
        'https_references': source_index['inventory']['https_references'],
        'hostnames': len(source_index['inventory']['domains_by_reference_count']),
        'url_liveness_check': 'NOT_PERFORMED',
        'claim_to_source_review': 'PENDING',
        'source_review_states_promoted': 0
    },
    'changed_paths': sorted(changed_existing),
    'added_paths_list': sorted(added),
    'env_policy': 'No .env or .env.* files were read, modified or included.'
}
MANIFEST.write_text(json.dumps(manifest, indent=2, ensure_ascii=False)+'\n', encoding='utf-8')
print(json.dumps({
    'archive':str(OUT),'size_bytes':manifest['archive_size_bytes'],'sha256':archive_hash,
    'entry_count':len(output_names),'baseline_entries_preserved':len(base_file_names),
    'changed_existing_paths':len(changed_existing),'added_paths':len(added),
    'env_entries':len(output_env),'zip_crc_test':'PASS',
    'publication_annotations_added':metadata['publication_annotations_added'],
    'kotlin_source_sections_normalized':metadata['kotlin_source_sections_normalized'],
    'missing_publication_annotations':metrics['inventory']['records_without_explicit_not_published_annotation'],
    'missing_source_section_markers':metrics['inventory']['records_missing_source_section_marker']
},indent=2))
print('Manifest:',MANIFEST)
