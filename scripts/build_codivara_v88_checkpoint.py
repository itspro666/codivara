#!/usr/bin/env python3
"""Build and verify cumulative Codivara V88 checkpoint; never open environment files."""
from __future__ import annotations
import hashlib
import json
import os
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT.parent / "Codivara-Session1-Checkpoint-2026-11-16-V88-PRODUCTION-NETWORK-EXPOSURE.zip"
MANIFEST = ROOT / "docs" / "V88_CHECKPOINT_MANIFEST.json"
V87 = Path("/mnt/data/files/Codivara-Session1-Checkpoint-2026-11-16-V87-PRODUCTION-COMPOSE-OVERLAY.zip")
EXPECTED_CHANGED = {
    ".github/workflows/ci.yml",
    "docker-compose.production.yml",
    "docs/RELEASE_GATE_MATRIX.md",
    "scripts/validate_production_compose_overlay_v87.py",
}
EXPECTED_NEW = {
    "docs/SESSION_PROGRESS_V88.md",
    "docs/SESSION_HANDOFF_2026-11-16_V88.md",
    "scripts/validate_production_compose_network_v88.py",
    "scripts/build_codivara_v88_checkpoint.py",
}


def forbidden(path: Path) -> bool:
    return any(part.lower() == ".env" or part.lower().startswith(".env.") for part in path.parts)


def excluded(path: Path) -> bool:
    parts = {part.lower() for part in path.parts}
    return bool(parts & {".git", "__pycache__", ".pytest_cache", ".mypy_cache", "node_modules", "target", "dist", "build", ".ssh", "secrets", "credentials"}) or path.suffix.lower() in {".pyc", ".pyo", ".class", ".pem", ".key", ".p12", ".pfx", ".crt", ".cer"}


def archive_names(path: Path) -> set[str]:
    with zipfile.ZipFile(path) as archive:
        return {name for name in archive.namelist() if not name.endswith("/") and not forbidden(Path(name))}


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> None:
    if not V87.is_file():
        raise SystemExit(f"V87 baseline unavailable: {V87}")
    source_files = sorted(
        (path for path in ROOT.rglob("*") if path.is_file() and path != MANIFEST
         and not forbidden(path.relative_to(ROOT)) and not excluded(path.relative_to(ROOT))),
        key=lambda path: path.relative_to(ROOT).as_posix(),
    )
    hashes: dict[str, str] = {}
    tree = hashlib.sha256()
    with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for path in source_files:
            name = path.relative_to(ROOT).as_posix()
            data = path.read_bytes()
            digest = hashlib.sha256(data).hexdigest()
            hashes[name] = digest
            tree.update(name.encode("utf-8") + b"\0" + bytes.fromhex(digest))
            archive.writestr(name, data)

    baseline = archive_names(V87)
    current = archive_names(OUT)
    missing = sorted(baseline - current)
    if missing:
        raise SystemExit(f"V87 paths missing: {missing[:20]}")
    changed = []
    with zipfile.ZipFile(V87) as old:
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
        "checkpoint": "V88 production Compose network exposure hardening",
        "baseline": "V87 fail-closed production Compose overlay",
        "created_on": "2026-11-16",
        "archive": OUT.name,
        "source_file_count_excluding_manifest": len(source_files),
        "file_count_including_manifest": len(current) + 1,
        "source_tree_content_digest_before_manifest": tree.hexdigest(),
        "v87_baseline_path_count": len(baseline),
        "v87_missing_paths": missing,
        "v87_changed_existing_paths": changed,
        "new_paths_since_v87_excluding_manifest": added,
        "new_paths_since_v87_including_manifest": sorted(added + [MANIFEST.relative_to(ROOT).as_posix()]),
        "zip_crc_test": "PENDING_FINAL_CHECK",
        "forbidden_env_entries": 0,
        "environment_file_handling": "Excluded by filename/path only; never opened, read, printed, inspected or modified.",
        "verification": "See docs/SESSION_PROGRESS_V88.md",
    }
    MANIFEST.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    with zipfile.ZipFile(OUT, "a", zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        archive.write(MANIFEST, MANIFEST.relative_to(ROOT).as_posix())

    with zipfile.ZipFile(OUT) as archive:
        bad = archive.testzip()
        names = [name for name in archive.namelist() if not name.endswith("/")]
        env = [name for name in names if forbidden(Path(name))]
    if bad or env or not baseline.issubset(set(names)):
        raise SystemExit(f"Archive check failed: crc={bad}, env={len(env)}")

    manifest["zip_crc_test"] = "PASS"
    manifest["file_count_including_manifest"] = len(names)
    MANIFEST.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    temp = OUT.with_suffix(".tmp.zip")
    with zipfile.ZipFile(OUT) as source, zipfile.ZipFile(temp, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as target:
        for item in source.infolist():
            target.write(MANIFEST, item.filename) if item.filename == MANIFEST.relative_to(ROOT).as_posix() else target.writestr(item, source.read(item.filename))
    os.replace(temp, OUT)

    with zipfile.ZipFile(OUT) as archive:
        bad = archive.testzip()
        names = [name for name in archive.namelist() if not name.endswith("/")]
        env = [name for name in names if forbidden(Path(name))]
    if bad or env or not baseline.issubset(set(names)) or len(names) != manifest["file_count_including_manifest"]:
        raise SystemExit("Final checkpoint verification failed")
    print(f"Created {OUT}\nFiles: {len(names)} | Bytes: {OUT.stat().st_size} | SHA-256: {sha256(OUT)}")
    print(f"V87 baseline: {len(baseline)} | missing: {len(baseline-set(names))} | changed: {len(changed)} | new incl. manifest: {len(added)+1}")
    print(f"ZIP CRC: PASS | .env/.env.* entries: {len(env)}")


if __name__ == "__main__":
    main()
