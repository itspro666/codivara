#!/usr/bin/env python3
"""Build and verify cumulative Codivara V83 checkpoint; never open environment files."""
from __future__ import annotations
import hashlib
import json
import os
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT.parent / "Codivara-Session1-Checkpoint-2026-11-16-V83-PRODUCTION-CORS-STRICTNESS.zip"
MANIFEST = ROOT / "docs" / "V83_CHECKPOINT_MANIFEST.json"
V82 = Path("/mnt/data/Codivara-Session1-Checkpoint-2026-11-16-V82-PRODUCTION-STARTUP-SECURITY.zip")
EXPECTED_CHANGED = {
    ".github/workflows/ci.yml",
    "backend/src/main/java/com/backendatlas/config/ProductionSecurityGuard.java",
    "backend/src/test/java/com/backendatlas/config/ProductionSecurityGuardTest.java",
    "docs/RELEASE_GATE_MATRIX.md",
    "scripts/validate_production_security_guard_v82.py",
}
EXPECTED_NEW = {
    "docs/SESSION_PROGRESS_V83.md",
    "docs/SESSION_HANDOFF_2026-11-16_V83.md",
    "scripts/validate_production_cors_origin_contracts_v83.py",
    "scripts/build_codivara_v83_checkpoint.py",
}


def forbidden(relative: Path) -> bool:
    return any(part.lower() == ".env" or part.lower().startswith(".env.") for part in relative.parts)


def excluded(relative: Path) -> bool:
    parts = {part.lower() for part in relative.parts}
    return bool(parts & {".git", "__pycache__", ".pytest_cache", ".mypy_cache", "node_modules", "target", "dist", "build", ".ssh", "secrets", "credentials"}) or relative.suffix.lower() in {".pyc", ".pyo", ".class", ".pem", ".key", ".p12", ".pfx", ".crt", ".cer"}


def archive_names(path: Path) -> set[str]:
    with zipfile.ZipFile(path) as archive:
        return {name for name in archive.namelist() if not name.endswith("/") and not forbidden(Path(name))}


def sha(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> None:
    if not V82.is_file():
        raise SystemExit(f"V82 baseline unavailable: {V82}")
    source_files = []
    for path in ROOT.rglob("*"):
        relative = path.relative_to(ROOT)
        if forbidden(relative) or excluded(relative) or not path.is_file() or path == MANIFEST:
            continue
        source_files.append(path)
    source_files.sort(key=lambda item: item.relative_to(ROOT).as_posix())

    hashes = {}
    tree = hashlib.sha256()
    with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for path in source_files:
            relative = path.relative_to(ROOT).as_posix()
            data = path.read_bytes()
            digest = hashlib.sha256(data).hexdigest()
            hashes[relative] = digest
            tree.update(relative.encode() + b"\0" + bytes.fromhex(digest))
            archive.writestr(relative, data)

    baseline = archive_names(V82)
    current = archive_names(OUT)
    missing = sorted(baseline - current)
    if missing:
        raise SystemExit(f"V82 paths missing: {missing[:20]}")
    changed = []
    with zipfile.ZipFile(V82) as old:
        for name in sorted(baseline & current):
            if hashlib.sha256(old.read(name)).hexdigest() != hashes[name]:
                changed.append(name)
    if set(changed) != EXPECTED_CHANGED:
        raise SystemExit(f"Unexpected changed paths: {changed}")
    added = sorted(current - baseline)
    if set(added) != EXPECTED_NEW:
        raise SystemExit(f"Unexpected new paths: {added}")

    manifest = {
        "project": "Codivara",
        "checkpoint": "V83 production CORS origin strictness",
        "baseline": "V82 production startup security",
        "created_on": "2026-11-16",
        "archive": OUT.name,
        "source_file_count_excluding_manifest": len(source_files),
        "file_count_including_manifest": len(current) + 1,
        "source_tree_content_digest_before_manifest": tree.hexdigest(),
        "v82_baseline_path_count": len(baseline),
        "v82_missing_paths": missing,
        "v82_changed_existing_paths": changed,
        "new_paths_since_v82_excluding_manifest": added,
        "new_paths_since_v82_including_manifest": sorted(added + [MANIFEST.relative_to(ROOT).as_posix()]),
        "zip_crc_test": "PENDING_FINAL_CHECK",
        "forbidden_env_entries": 0,
        "environment_file_handling": "Excluded by filename/path only; never opened, read, printed, inspected or modified.",
        "verification": "See docs/SESSION_PROGRESS_V83.md",
    }
    MANIFEST.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    with zipfile.ZipFile(OUT, "a", zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        archive.write(MANIFEST, MANIFEST.relative_to(ROOT).as_posix())

    with zipfile.ZipFile(OUT) as archive:
        bad = archive.testzip()
        final_names = [name for name in archive.namelist() if not name.endswith("/")]
        env_entries = [name for name in final_names if forbidden(Path(name))]
    if bad or env_entries or not baseline.issubset(set(final_names)):
        raise SystemExit(f"Archive check failed: crc={bad}, env_entries={len(env_entries)}")

    manifest["zip_crc_test"] = "PASS"
    manifest["file_count_including_manifest"] = len(final_names)
    MANIFEST.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    temporary = OUT.with_suffix(".tmp.zip")
    with zipfile.ZipFile(OUT) as source, zipfile.ZipFile(temporary, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as destination:
        for item in source.infolist():
            if item.filename == MANIFEST.relative_to(ROOT).as_posix():
                destination.write(MANIFEST, item.filename)
            else:
                destination.writestr(item, source.read(item.filename))
    os.replace(temporary, OUT)

    with zipfile.ZipFile(OUT) as archive:
        bad = archive.testzip()
        final_names = [name for name in archive.namelist() if not name.endswith("/")]
        env_entries = [name for name in final_names if forbidden(Path(name))]
    if bad or env_entries or not baseline.issubset(set(final_names)) or len(final_names) != manifest["file_count_including_manifest"]:
        raise SystemExit("Final checkpoint verification failed")
    print(f"Created {OUT}")
    print(f"Files: {len(final_names)} | Bytes: {OUT.stat().st_size} | SHA-256: {sha(OUT)}")
    print(f"V82 baseline: {len(baseline)} | missing: {len(baseline-set(final_names))} | changed: {len(changed)} | new incl. manifest: {len(added)+1}")
    print(f"ZIP CRC: PASS | .env/.env.* entries: {len(env_entries)}")


if __name__ == "__main__":
    main()
