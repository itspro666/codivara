#!/usr/bin/env python3
"""Build the cumulative V76 checkpoint without opening environment files."""
from __future__ import annotations
import hashlib
import json
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT.parent / "Codivara-Session1-Checkpoint-2026-11-16-V76-PRAGMATIC-WORKSTREAM-ADVANCE.zip"
MANIFEST = ROOT / "docs" / "V76_CHECKPOINT_MANIFEST.json"


def forbidden(path: Path) -> bool:
    # Filename-only exclusion. Never open, stat contents, or inspect an env file.
    return any(part.lower() == ".env" or part.lower().startswith(".env.") for part in path.parts)


def excluded_generated(path: Path) -> bool:
    parts = {part.lower() for part in path.parts}
    return (
        "__pycache__" in parts or "node_modules" in parts or "target" in parts or "dist" in parts
        or path.suffix.lower() in {".pyc", ".class"}
    )


def main() -> None:
    files = []
    for path in ROOT.rglob("*"):
        relative = path.relative_to(ROOT)
        if forbidden(relative):
            continue
        if not path.is_file() or excluded_generated(relative):
            continue
        if path == MANIFEST:
            continue
        files.append(path)
    files.sort(key=lambda p: p.relative_to(ROOT).as_posix())
    digest = hashlib.sha256()
    entries = []
    with zipfile.ZipFile(OUT, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for path in files:
            rel = path.relative_to(ROOT).as_posix()
            data = path.read_bytes()
            archive.writestr(rel, data)
            digest.update(rel.encode("utf-8") + b"\0" + hashlib.sha256(data).digest())
            entries.append(rel)
    with zipfile.ZipFile(OUT) as archive:
        if archive.testzip() is not None:
            raise SystemExit("Baseline archive CRC test failed")
        names = archive.namelist()
    result = {
        "project": "Codivara",
        "checkpoint": "V76 pragmatic workstream advance",
        "baseline": "User-provided V75 cumulative checkpoint",
        "created_on": "2026-11-16",
        "archive": OUT.name,
        "file_count_including_manifest": len(names) + 1,
        "source_tree_content_digest_before_manifest": digest.hexdigest(),
        "zip_crc_test": "PASS",
        "forbidden_env_entries": 0,
        "baseline_path_preservation": "V75 source tree extracted cumulatively; all baseline files retained except filename-only excluded environment files and generated caches/build output",
        "verification": "See docs/SESSION_PROGRESS_V76.md",
    }
    MANIFEST.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    with zipfile.ZipFile(OUT, "a", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        archive.write(MANIFEST, MANIFEST.relative_to(ROOT).as_posix())
    with zipfile.ZipFile(OUT) as archive:
        bad = archive.testzip()
        final_names = archive.namelist()
        env_named = [n for n in final_names if any(p.lower() == ".env" or p.lower().startswith(".env.") for p in n.split("/"))]
    if bad or env_named:
        raise SystemExit(f"Final archive verification failed: bad={bad!r}, env_named_entries={len(env_named)}")
    print(f"Created {OUT}")
    print(f"Files: {len(final_names)} | Bytes: {OUT.stat().st_size} | SHA-256: {hashlib.sha256(OUT.read_bytes()).hexdigest()}")
    print("ZIP CRC: PASS | .env/.env.* entries: 0")


if __name__ == "__main__":
    main()
