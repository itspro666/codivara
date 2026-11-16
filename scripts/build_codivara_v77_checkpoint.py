#!/usr/bin/env python3
"""Build and verify the cumulative V77 checkpoint without opening env files."""
from __future__ import annotations

import hashlib
import json
import os
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT.parent / "Codivara-Session1-Checkpoint-2026-11-16-V77-BACKEND-SECURITY-PROGRESS.zip"
MANIFEST = ROOT / "docs" / "V77_CHECKPOINT_MANIFEST.json"
V75 = Path("/mnt/data/files/Codivara-Session1-Checkpoint-2026-11-16-V75-COMPLETE-180-TOPIC-CLAIM-TO-SOURCE-REVIEW(1).zip")
V76 = Path("/mnt/data/Codivara-Session1-Checkpoint-2026-11-16-V76-PRAGMATIC-WORKSTREAM-ADVANCE.zip")


def forbidden_env_path(relative: Path) -> bool:
    # Filename/path-only check. Do not stat, open or inspect a matching path.
    return any(part.lower() == ".env" or part.lower().startswith(".env.") for part in relative.parts)


def excluded_generated(relative: Path) -> bool:
    parts = {part.lower() for part in relative.parts}
    return (
        bool(parts & {".git", "__pycache__", ".pytest_cache", ".mypy_cache", "node_modules", "target", "dist", "build"})
        or relative.suffix.lower() in {".pyc", ".pyo", ".class"}
    )


def excluded_sensitive(relative: Path) -> bool:
    parts = {part.lower() for part in relative.parts}
    return bool(parts & {".ssh", "secrets", "credentials"}) or relative.suffix.lower() in {
        ".pem", ".key", ".p12", ".pfx", ".crt", ".cer"
    }


def zip_file_names(path: Path) -> set[str]:
    if not path.is_file():
        return set()
    with zipfile.ZipFile(path) as archive:
        return {name for name in archive.namelist() if not name.endswith("/") and not forbidden_env_path(Path(name))}


def main() -> None:
    files: list[Path] = []
    for path in ROOT.rglob("*"):
        relative = path.relative_to(ROOT)
        if forbidden_env_path(relative):
            continue
        if excluded_generated(relative) or excluded_sensitive(relative):
            continue
        if not path.is_file() or path == MANIFEST:
            continue
        files.append(path)
    files.sort(key=lambda item: item.relative_to(ROOT).as_posix())

    content_digest = hashlib.sha256()
    file_hashes: dict[str, str] = {}
    with zipfile.ZipFile(OUT, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for path in files:
            relative = path.relative_to(ROOT).as_posix()
            payload = path.read_bytes()
            archive.writestr(relative, payload)
            file_hashes[relative] = hashlib.sha256(payload).hexdigest()
            content_digest.update(relative.encode("utf-8") + b"\0" + bytes.fromhex(file_hashes[relative]))

    final_names_before_manifest = set(zip_file_names(OUT))
    baseline_names = zip_file_names(V75)
    v76_names = zip_file_names(V76)
    missing_baseline = sorted(baseline_names - final_names_before_manifest) if baseline_names else []
    if baseline_names and missing_baseline:
        raise SystemExit(f"V75 baseline path preservation failed: {len(missing_baseline)} missing paths")

    changed_baseline: list[str] = []
    if V75.is_file():
        with zipfile.ZipFile(V75) as baseline_zip:
            for name in sorted(baseline_names & final_names_before_manifest):
                current_path = ROOT / name
                # V75 contains no .env members; matching names were filtered above before any read.
                if current_path.is_file() and hashlib.sha256(baseline_zip.read(name)).hexdigest() != file_hashes.get(name):
                    changed_baseline.append(name)

    new_since_v76 = sorted(final_names_before_manifest - v76_names) if v76_names else []
    manifest = {
        "project": "Codivara",
        "checkpoint": "V77 backend security and CI progress",
        "baseline": "User-provided V75 cumulative checkpoint continued through V76",
        "created_on": "2026-11-16",
        "archive": OUT.name,
        "source_file_count_excluding_manifest": len(files),
        "file_count_including_manifest": len(final_names_before_manifest) + 1,
        "source_tree_content_digest_before_manifest": content_digest.hexdigest(),
        "v75_baseline_path_count": len(baseline_names),
        "v75_missing_paths": missing_baseline,
        "v75_changed_existing_paths": changed_baseline,
        "new_paths_since_v76_excluding_manifest": new_since_v76,
        "new_paths_since_v76_including_manifest": sorted(new_since_v76 + [MANIFEST.relative_to(ROOT).as_posix()]),
        "zip_crc_test": "PENDING_FINAL_CHECK",
        "forbidden_env_entries": 0,
        "environment_file_handling": "Excluded by filename/path only; never opened, read, printed, inspected or modified.",
        "verification": "See docs/SESSION_PROGRESS_V77.md",
    }
    MANIFEST.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    with zipfile.ZipFile(OUT, "a", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        archive.write(MANIFEST, MANIFEST.relative_to(ROOT).as_posix())

    with zipfile.ZipFile(OUT) as archive:
        bad_member = archive.testzip()
        final_names = [name for name in archive.namelist() if not name.endswith("/")]
        env_named = [name for name in final_names if forbidden_env_path(Path(name))]
    if bad_member or env_named:
        raise SystemExit(f"Final archive integrity failed: crc={bad_member!r}, env_entries={len(env_named)}")
    if baseline_names and not baseline_names.issubset(set(final_names)):
        raise SystemExit("Final archive does not preserve every V75 baseline path")

    manifest_data = json.loads(MANIFEST.read_text(encoding="utf-8"))
    manifest_data["zip_crc_test"] = "PASS"
    manifest_data["file_count_including_manifest"] = len(final_names)
    MANIFEST.write_text(json.dumps(manifest_data, indent=2) + "\n", encoding="utf-8")
    # Replace the just-written manifest member with the final verified manifest.
    temp = OUT.with_suffix(".tmp.zip")
    with zipfile.ZipFile(OUT, "r") as source, zipfile.ZipFile(temp, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as target:
        for item in source.infolist():
            if item.filename == MANIFEST.relative_to(ROOT).as_posix():
                target.write(MANIFEST, item.filename)
            else:
                target.writestr(item, source.read(item.filename))
    os.replace(temp, OUT)

    with zipfile.ZipFile(OUT) as archive:
        bad_member = archive.testzip()
        final_names = [name for name in archive.namelist() if not name.endswith("/")]
        env_named = [name for name in final_names if forbidden_env_path(Path(name))]
    if bad_member or env_named:
        raise SystemExit(f"Final replacement archive failed: crc={bad_member!r}, env_entries={len(env_named)}")

    digest = hashlib.sha256(OUT.read_bytes()).hexdigest()
    print(f"Created {OUT}")
    print(f"Files: {len(final_names)} | Bytes: {OUT.stat().st_size} | SHA-256: {digest}")
    print(f"V75 baseline: {len(baseline_names)} paths | missing: {len(baseline_names - set(final_names))}")
    print(f"New paths since V76: {len(new_since_v76) + 1} | Changed V75 paths: {len(changed_baseline)}")
    print(f"ZIP CRC: PASS | .env/.env.* entries: {len(env_named)}")


if __name__ == "__main__":
    main()
