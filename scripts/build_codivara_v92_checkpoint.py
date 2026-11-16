#!/usr/bin/env python3
"""Build the cumulative V92 checkpoint with V91 path preservation.

Environment files are excluded by path only and are never opened.
"""
from __future__ import annotations
import hashlib
import json
import os
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT.parent / "Codivara-Session1-Checkpoint-2026-11-16-V92-CI-SOURCE-TRACEABILITY-GATE.zip"
MANIFEST = ROOT / "docs" / "V92_CHECKPOINT_MANIFEST.json"
V91 = Path("/mnt/data/Codivara-Session1-Checkpoint-2026-11-16-V91-SESSION1-IMPLEMENTATION-CLOSURE.zip")
EXPECTED_CHANGED = {
    ".github/workflows/ci.yml",
    "scripts/validate_ci_workflow_contracts_v78.py",
    "docs/RELEASE_GATE_MATRIX.md",
}
EXPECTED_NEW = {
    "docs/SESSION_1_CI_SOURCE_REVIEW_GATE_V92.md",
    "docs/SESSION_HANDOFF_2026-11-16_V92.md",
    "scripts/build_codivara_v92_checkpoint.py",
}

def forbidden(name: str) -> bool:
    return any(p.lower() == ".env" or p.lower().startswith(".env.") for p in name.replace("\\", "/").split("/"))

def excluded(name: str) -> bool:
    parts = {p.lower() for p in name.replace("\\", "/").split("/")}
    return bool(parts & {".git", "__pycache__", ".pytest_cache", ".mypy_cache", "node_modules", "target", "dist", "build", ".ssh", "secrets", "credentials"}) or Path(name).suffix.lower() in {".pyc", ".pyo", ".class", ".pem", ".key", ".p12", ".pfx", ".crt", ".cer"}

def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def baseline_names() -> set[str]:
    with zipfile.ZipFile(V91) as z:
        return {n for n in z.namelist() if not n.endswith("/") and not forbidden(n)}

def main() -> None:
    if not V91.is_file():
        raise SystemExit(f"V91 baseline unavailable: {V91}")
    files = sorted((p for p in ROOT.rglob("*") if p.is_file()
                    and p != MANIFEST
                    and not forbidden(p.relative_to(ROOT).as_posix())
                    and not excluded(p.relative_to(ROOT).as_posix())),
                   key=lambda p: p.relative_to(ROOT).as_posix())
    digests = {}
    tree = hashlib.sha256()
    with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for p in files:
            name = p.relative_to(ROOT).as_posix()
            data = p.read_bytes()
            digest = hashlib.sha256(data).hexdigest()
            digests[name] = digest
            tree.update(name.encode() + b"\0" + bytes.fromhex(digest))
            z.writestr(name, data)
    base = baseline_names()
    current = set(digests)
    missing = sorted(base - current)
    if missing:
        raise SystemExit(f"V91 baseline paths missing: {missing[:20]}")
    changed = []
    with zipfile.ZipFile(V91) as old:
        for name in sorted(base & current):
            if hashlib.sha256(old.read(name)).hexdigest() != digests[name]:
                changed.append(name)
    added = sorted(current - base)
    if set(changed) != EXPECTED_CHANGED:
        raise SystemExit(f"Unexpected changed paths: {changed}")
    if set(added) != EXPECTED_NEW:
        raise SystemExit(f"Unexpected new paths: {added}")
    manifest = {
        "project": "Codivara",
        "checkpoint": "V92 CI enforcement of Session 1 source traceability and draft-only publication state",
        "baseline": "V91 Session 1 implementation closure",
        "created_on": "2026-11-16",
        "archive": OUT.name,
        "source_file_count_excluding_manifest": len(files),
        "v91_baseline_path_count": len(base),
        "v91_missing_paths": missing,
        "v91_changed_existing_paths": changed,
        "new_paths_since_v91_excluding_manifest": added,
        "source_tree_content_digest_before_manifest": tree.hexdigest(),
        "forbidden_env_entries": 0,
        "environment_file_handling": "Excluded by filename/path only; never opened, read, printed, inspected or modified.",
        "zip_crc_test": "PENDING_FINAL_CHECK",
        "verification": "See docs/SESSION_1_CI_SOURCE_REVIEW_GATE_V92.md",
    }
    MANIFEST.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    with zipfile.ZipFile(OUT, "a", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        z.write(MANIFEST, MANIFEST.relative_to(ROOT).as_posix())
    with zipfile.ZipFile(OUT) as z:
        crc = z.testzip()
        names = [n for n in z.namelist() if not n.endswith("/")]
        env = [n for n in names if forbidden(n)]
    if crc or env or not base.issubset(set(names)):
        raise SystemExit(f"Initial archive verification failed: crc={crc}, env={len(env)}")
    manifest["zip_crc_test"] = "PASS"
    manifest["file_count_including_manifest"] = len(names)
    manifest["archive_size_bytes_before_manifest_rewrite"] = OUT.stat().st_size
    MANIFEST.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    tmp = OUT.with_suffix(".tmp.zip")
    with zipfile.ZipFile(OUT) as src, zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as dst:
        for item in src.infolist():
            if item.filename == MANIFEST.relative_to(ROOT).as_posix():
                dst.write(MANIFEST, item.filename)
            else:
                dst.writestr(item, src.read(item.filename))
    os.replace(tmp, OUT)
    with zipfile.ZipFile(OUT) as z:
        crc = z.testzip()
        names = [n for n in z.namelist() if not n.endswith("/")]
        env = [n for n in names if forbidden(n)]
    if crc or env or not base.issubset(set(names)) or len(names) != manifest["file_count_including_manifest"]:
        raise SystemExit(f"Final archive verification failed: crc={crc}, env={len(env)}")
    print(f"Created: {OUT}")
    print(f"Files: {len(names)} | Bytes: {OUT.stat().st_size} | SHA-256: {sha256(OUT)}")
    print(f"V91 baseline: {len(base)} | missing: {len(base-set(names))} | changed: {len(changed)} | new incl. manifest: {len(added)+1}")
    print(f"ZIP CRC: PASS | .env/.env.* entries: {len(env)}")

if __name__ == "__main__":
    main()
