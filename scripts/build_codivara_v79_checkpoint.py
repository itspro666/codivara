#!/usr/bin/env python3
"""Build and verify cumulative Codivara V79 checkpoint without opening env files."""
from __future__ import annotations

import hashlib
import json
import os
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT.parent / 'Codivara-Session1-Checkpoint-2026-11-16-V79-AUTH-REGISTRATION-HARDENING.zip'
MANIFEST = ROOT / 'docs' / 'V79_CHECKPOINT_MANIFEST.json'
V78 = Path('/mnt/data/Codivara-Session1-Checkpoint-2026-11-16-V78-CI-AND-RELEASE-VERIFICATION.zip')
EXPECTED_CHANGED = {
    '.github/workflows/ci.yml',
    'docs/RELEASE_GATE_MATRIX.md',
    'backend/src/main/java/com/backendatlas/auth/AuthService.java',
    'backend/src/main/java/com/backendatlas/common/ApiDtos.java',
    'frontend/src/pages/RegisterPage.tsx',
}
EXPECTED_NEW = {
    'backend/src/test/java/com/backendatlas/auth/AuthServiceTest.java',
    'frontend/src/lib/passwordPolicy.ts',
    'frontend/tests/passwordPolicy.test.mjs',
    'scripts/validate_auth_registration_contracts_v79.py',
    'docs/SESSION_PROGRESS_V79.md',
    'docs/SESSION_HANDOFF_2026-11-16_V79.md',
    'scripts/build_codivara_v79_checkpoint.py',
}


def forbidden_env_path(relative: Path) -> bool:
    # Filename/path-only check. Matching files are skipped before any file read.
    return any(part.lower() == '.env' or part.lower().startswith('.env.') for part in relative.parts)


def excluded_generated(relative: Path) -> bool:
    parts = {part.lower() for part in relative.parts}
    return bool(parts & {'.git', '__pycache__', '.pytest_cache', '.mypy_cache', 'node_modules', 'target', 'dist', 'build'}) or relative.suffix.lower() in {'.pyc', '.pyo', '.class'}


def excluded_sensitive(relative: Path) -> bool:
    parts = {part.lower() for part in relative.parts}
    return bool(parts & {'.ssh', 'secrets', 'credentials'}) or relative.suffix.lower() in {'.pem', '.key', '.p12', '.pfx', '.crt', '.cer'}


def safe_archive_names(path: Path) -> set[str]:
    with zipfile.ZipFile(path) as archive:
        return {name for name in archive.namelist() if not name.endswith('/') and not forbidden_env_path(Path(name))}


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open('rb') as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b''):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> None:
    if not V78.is_file():
        raise SystemExit(f'V78 baseline archive is unavailable: {V78}')

    files: list[Path] = []
    for path in ROOT.rglob('*'):
        relative = path.relative_to(ROOT)
        if forbidden_env_path(relative):
            continue
        if excluded_generated(relative) or excluded_sensitive(relative):
            continue
        if not path.is_file() or path == MANIFEST:
            continue
        files.append(path)
    files.sort(key=lambda item: item.relative_to(ROOT).as_posix())

    hashes: dict[str, str] = {}
    content_digest = hashlib.sha256()
    with zipfile.ZipFile(OUT, 'w', compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for path in files:
            relative = path.relative_to(ROOT).as_posix()
            payload = path.read_bytes()
            digest = hashlib.sha256(payload).hexdigest()
            hashes[relative] = digest
            content_digest.update(relative.encode('utf-8') + b'\0' + bytes.fromhex(digest))
            archive.writestr(relative, payload)

    baseline_names = safe_archive_names(V78)
    current_names = safe_archive_names(OUT)
    missing = sorted(baseline_names - current_names)
    if missing:
        raise SystemExit(f'V78 path preservation failed: {len(missing)} missing paths: {missing[:10]}')

    changed: list[str] = []
    with zipfile.ZipFile(V78) as baseline:
        for name in sorted(baseline_names & current_names):
            if hashlib.sha256(baseline.read(name)).hexdigest() != hashes[name]:
                changed.append(name)
    if set(changed) != EXPECTED_CHANGED:
        raise SystemExit(f'Unexpected changed baseline paths: {changed}; expected {sorted(EXPECTED_CHANGED)}')

    new_paths = sorted(current_names - baseline_names)
    if set(new_paths) != EXPECTED_NEW:
        raise SystemExit(f'Unexpected new paths: {new_paths}; expected {sorted(EXPECTED_NEW)}')

    manifest = {
        'project': 'Codivara',
        'checkpoint': 'V79 authentication registration hardening continuation',
        'baseline': 'V78 cumulative CI and release verification checkpoint',
        'created_on': '2026-11-16',
        'archive': OUT.name,
        'source_file_count_excluding_manifest': len(files),
        'file_count_including_manifest': len(current_names) + 1,
        'source_tree_content_digest_before_manifest': content_digest.hexdigest(),
        'v78_baseline_path_count': len(baseline_names),
        'v78_missing_paths': missing,
        'v78_changed_existing_paths': changed,
        'new_paths_since_v78_excluding_manifest': new_paths,
        'new_paths_since_v78_including_manifest': sorted(new_paths + [MANIFEST.relative_to(ROOT).as_posix()]),
        'zip_crc_test': 'PENDING_FINAL_CHECK',
        'forbidden_env_entries': 0,
        'environment_file_handling': 'Excluded by filename/path only; never opened, read, printed, inspected or modified.',
        'verification': 'See docs/SESSION_PROGRESS_V79.md',
    }
    MANIFEST.write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf-8')
    with zipfile.ZipFile(OUT, 'a', compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        archive.write(MANIFEST, MANIFEST.relative_to(ROOT).as_posix())

    with zipfile.ZipFile(OUT) as archive:
        bad_member = archive.testzip()
        final_names = [name for name in archive.namelist() if not name.endswith('/')]
        env_named = [name for name in final_names if forbidden_env_path(Path(name))]
    if bad_member or env_named or not baseline_names.issubset(set(final_names)):
        raise SystemExit(f'Initial archive verification failed: crc={bad_member!r}, env_entries={len(env_named)}')

    manifest_data = json.loads(MANIFEST.read_text(encoding='utf-8'))
    manifest_data['zip_crc_test'] = 'PASS'
    manifest_data['file_count_including_manifest'] = len(final_names)
    MANIFEST.write_text(json.dumps(manifest_data, indent=2) + '\n', encoding='utf-8')

    temporary = OUT.with_suffix('.tmp.zip')
    with zipfile.ZipFile(OUT, 'r') as source, zipfile.ZipFile(temporary, 'w', compression=zipfile.ZIP_DEFLATED, compresslevel=9) as target:
        for item in source.infolist():
            if item.filename == MANIFEST.relative_to(ROOT).as_posix():
                target.write(MANIFEST, item.filename)
            else:
                target.writestr(item, source.read(item.filename))
    os.replace(temporary, OUT)

    with zipfile.ZipFile(OUT) as archive:
        bad_member = archive.testzip()
        final_names = [name for name in archive.namelist() if not name.endswith('/')]
        env_named = [name for name in final_names if forbidden_env_path(Path(name))]
    final_set = set(final_names)
    if bad_member or env_named or not baseline_names.issubset(final_set):
        raise SystemExit(f'Final archive verification failed: crc={bad_member!r}, env_entries={len(env_named)}')
    if len(final_names) != manifest_data['file_count_including_manifest']:
        raise SystemExit('Final archive count does not match the manifest.')

    print(f'Created {OUT}')
    print(f'Files: {len(final_names)} | Bytes: {OUT.stat().st_size} | SHA-256: {sha256(OUT)}')
    print(f'V78 baseline: {len(baseline_names)} paths | missing: {len(baseline_names - final_set)}')
    print(f'Changed baseline paths: {len(changed)} | New paths including manifest: {len(new_paths) + 1}')
    print(f'ZIP CRC: PASS | .env/.env.* entries: {len(env_named)}')


if __name__ == '__main__':
    main()
