#!/usr/bin/env python3
"""Build the cumulative Codivara V72 checkpoint and integrity manifest.

This script enumerates filenames only for secret exclusion. It never opens .env or .env.* files.
"""
from pathlib import Path, PurePosixPath
import argparse, hashlib, json, zipfile


def is_env_path(name: str) -> bool:
    parts = PurePosixPath(name).parts
    return any(part == '.env' or part.startswith('.env.') for part in parts)


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--source', default=str(Path(__file__).resolve().parents[1]))
    ap.add_argument('--baseline-zip', required=True)
    ap.add_argument('--output-zip', required=True)
    ap.add_argument('--output-manifest', required=True)
    args = ap.parse_args()
    source = Path(args.source).resolve()
    baseline = Path(args.baseline_zip).resolve()
    out_zip = Path(args.output_zip).resolve()
    out_manifest = Path(args.output_manifest).resolve()

    files = sorted(p for p in source.rglob('*') if p.is_file())
    env_paths = [p.relative_to(source).as_posix() for p in files if is_env_path(p.relative_to(source).as_posix())]
    if env_paths:
        raise SystemExit('Refusing to package: .env-like paths exist; no such file was opened.')

    with zipfile.ZipFile(baseline, 'r') as bz:
        baseline_names = [n for n in bz.namelist() if not n.endswith('/')]
        if any(is_env_path(n) for n in baseline_names):
            raise SystemExit('Refusing baseline archive containing .env-like paths.')
        baseline_data = {n: bz.read(n) for n in baseline_names}

    current = {}
    for p in files:
        rel = p.relative_to(source).as_posix()
        if is_env_path(rel):
            continue
        current[rel] = p.read_bytes()

    missing = sorted(set(baseline_data) - set(current))
    if missing:
        raise SystemExit(f'Baseline paths were removed: {missing[:10]}')
    added = sorted(set(current) - set(baseline_data))
    modified = sorted(n for n in baseline_data if current[n] != baseline_data[n])

    out_zip.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(out_zip, 'w', compression=zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for name in sorted(current):
            z.writestr(name, current[name])
    with zipfile.ZipFile(out_zip, 'r') as z:
        bad = z.testzip()
        if bad:
            raise SystemExit(f'ZIP CRC failure at {bad}')
        names = [n for n in z.namelist() if not n.endswith('/')]
        if any(is_env_path(n) for n in names):
            raise SystemExit('Output archive contains .env-like paths')
    archive_bytes = out_zip.read_bytes()
    manifest = {
        'artifact': 'Codivara Session 1 cumulative checkpoint V72',
        'generated_on': '2026-11-16',
        'baseline_archive': baseline.name,
        'archive': out_zip.name,
        'archive_size_bytes': len(archive_bytes),
        'archive_sha256': sha256_bytes(archive_bytes),
        'archive_entries': len(current),
        'baseline_entries': len(baseline_data),
        'baseline_entries_preserved': len(set(baseline_data) & set(current)),
        'added_paths': added,
        'modified_paths': modified,
        'removed_paths': missing,
        'env_like_entries_in_archive': 0,
        'env_files_read': False,
        'zip_crc_test': 'PASS',
        'file_manifest': [{'path': n, 'size_bytes': len(current[n]), 'sha256': sha256_bytes(current[n])} for n in sorted(current)],
    }
    out_manifest.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + '\n')
    print(json.dumps({k: manifest[k] for k in ('archive', 'archive_size_bytes', 'archive_sha256', 'archive_entries', 'baseline_entries', 'baseline_entries_preserved', 'added_paths', 'modified_paths', 'env_like_entries_in_archive', 'zip_crc_test')}, indent=2))

if __name__ == '__main__':
    main()
