#!/usr/bin/env python3
"""Build and verify cumulative Codivara V80 checkpoint without opening env files."""
from __future__ import annotations
import hashlib
import json
import os
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT.parent / 'Codivara-Session1-Checkpoint-2026-11-16-V80-API-SECURITY-HEADERS.zip'
MANIFEST = ROOT / 'docs' / 'V80_CHECKPOINT_MANIFEST.json'
V79 = Path('/mnt/data/Codivara-Session1-Checkpoint-2026-11-16-V79-AUTH-REGISTRATION-HARDENING.zip')
EXPECTED_CHANGED = {
    '.github/workflows/ci.yml',
    'backend/src/main/java/com/backendatlas/config/SecurityConfig.java',
    'docs/RELEASE_GATE_MATRIX.md',
}
EXPECTED_NEW = {
    'docs/SESSION_PROGRESS_V80.md',
    'docs/SESSION_HANDOFF_2026-11-16_V80.md',
    'scripts/validate_security_headers_contracts_v80.py',
    'scripts/build_codivara_v80_checkpoint.py',
}

def forbidden_env_path(relative: Path) -> bool:
    # Filename/path-only check; matching paths are skipped before any file read.
    return any(part.lower() == '.env' or part.lower().startswith('.env.') for part in relative.parts)

def excluded(relative: Path) -> bool:
    parts = {part.lower() for part in relative.parts}
    generated = {'.git', '__pycache__', '.pytest_cache', '.mypy_cache', 'node_modules', 'target', 'dist', 'build'}
    sensitive = {'.ssh', 'secrets', 'credentials'}
    return bool(parts & (generated | sensitive)) or relative.suffix.lower() in {'.pyc', '.pyo', '.class', '.pem', '.key', '.p12', '.pfx', '.crt', '.cer'}

def archive_names(path: Path) -> set[str]:
    with zipfile.ZipFile(path) as archive:
        return {n for n in archive.namelist() if not n.endswith('/') and not forbidden_env_path(Path(n))}

def digest(path: Path) -> str:
    h = hashlib.sha256()
    with path.open('rb') as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b''):
            h.update(chunk)
    return h.hexdigest()

def main() -> None:
    if not V79.is_file():
        raise SystemExit(f'V79 baseline archive unavailable: {V79}')
    paths = []
    for path in ROOT.rglob('*'):
        rel = path.relative_to(ROOT)
        if forbidden_env_path(rel) or excluded(rel) or not path.is_file() or path == MANIFEST:
            continue
        paths.append(path)
    paths.sort(key=lambda p: p.relative_to(ROOT).as_posix())
    hashes: dict[str, str] = {}
    content_hash = hashlib.sha256()
    with zipfile.ZipFile(OUT, 'w', compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for path in paths:
            rel = path.relative_to(ROOT).as_posix()
            payload = path.read_bytes()
            file_hash = hashlib.sha256(payload).hexdigest()
            hashes[rel] = file_hash
            content_hash.update(rel.encode() + b'\0' + bytes.fromhex(file_hash))
            archive.writestr(rel, payload)
    baseline = archive_names(V79)
    current = archive_names(OUT)
    missing = sorted(baseline - current)
    if missing:
        raise SystemExit(f'V79 path preservation failed: {missing[:20]}')
    changed = []
    with zipfile.ZipFile(V79) as old:
        for name in sorted(baseline & current):
            if hashlib.sha256(old.read(name)).hexdigest() != hashes[name]:
                changed.append(name)
    if set(changed) != EXPECTED_CHANGED:
        raise SystemExit(f'Unexpected changed paths: {changed}; expected {sorted(EXPECTED_CHANGED)}')
    new_paths = sorted(current - baseline)
    if set(new_paths) != EXPECTED_NEW:
        raise SystemExit(f'Unexpected new paths: {new_paths}; expected {sorted(EXPECTED_NEW)}')
    manifest = {
        'project': 'Codivara', 'checkpoint': 'V80 API security response-header hardening',
        'baseline': 'V79 cumulative authentication registration hardening', 'created_on': '2026-11-16',
        'archive': OUT.name, 'source_file_count_excluding_manifest': len(paths),
        'file_count_including_manifest': len(current) + 1,
        'source_tree_content_digest_before_manifest': content_hash.hexdigest(),
        'v79_baseline_path_count': len(baseline), 'v79_missing_paths': missing,
        'v79_changed_existing_paths': changed, 'new_paths_since_v79_excluding_manifest': new_paths,
        'new_paths_since_v79_including_manifest': sorted(new_paths + [MANIFEST.relative_to(ROOT).as_posix()]),
        'zip_crc_test': 'PENDING_FINAL_CHECK', 'forbidden_env_entries': 0,
        'environment_file_handling': 'Excluded by filename/path only; never opened, read, printed, inspected or modified.',
        'verification': 'See docs/SESSION_PROGRESS_V80.md'
    }
    MANIFEST.write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf-8')
    with zipfile.ZipFile(OUT, 'a', compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        archive.write(MANIFEST, MANIFEST.relative_to(ROOT).as_posix())
    with zipfile.ZipFile(OUT) as archive:
        bad = archive.testzip()
        names = [n for n in archive.namelist() if not n.endswith('/')]
        env = [n for n in names if forbidden_env_path(Path(n))]
    if bad or env or not baseline.issubset(set(names)):
        raise SystemExit(f'Archive verification failed: crc={bad!r}, env_entries={len(env)}')
    manifest['zip_crc_test'] = 'PASS'
    manifest['file_count_including_manifest'] = len(names)
    MANIFEST.write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf-8')
    temp = OUT.with_suffix('.tmp.zip')
    with zipfile.ZipFile(OUT) as source, zipfile.ZipFile(temp, 'w', compression=zipfile.ZIP_DEFLATED, compresslevel=9) as target:
        for item in source.infolist():
            if item.filename == MANIFEST.relative_to(ROOT).as_posix():
                target.write(MANIFEST, item.filename)
            else:
                target.writestr(item, source.read(item.filename))
    os.replace(temp, OUT)
    with zipfile.ZipFile(OUT) as archive:
        bad = archive.testzip()
        names = [n for n in archive.namelist() if not n.endswith('/')]
        env = [n for n in names if forbidden_env_path(Path(n))]
    if bad or env or not baseline.issubset(set(names)) or len(names) != manifest['file_count_including_manifest']:
        raise SystemExit(f'Final archive verification failed: crc={bad!r}, env_entries={len(env)}')
    print(f'Created {OUT}')
    print(f'Files: {len(names)} | Bytes: {OUT.stat().st_size} | SHA-256: {digest(OUT)}')
    print(f'V79 baseline paths: {len(baseline)} | missing: {len(baseline - set(names))}')
    print(f'Changed existing: {len(changed)} | New incl. manifest: {len(new_paths) + 1}')
    print(f'ZIP CRC: PASS | .env/.env.* entries: {len(env)}')

if __name__ == '__main__':
    main()
