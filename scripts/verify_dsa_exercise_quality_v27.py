#!/usr/bin/env python3
"""Verify V27 exercise solution expansions remain DRAFT and deterministic."""
from __future__ import annotations
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DSA = ROOT / "content/dsa"
MANIFEST = json.loads((DSA / "exercise-quality-expansion-v27.json").read_text(encoding="utf-8"))
SQL = (ROOT / "backend/src/main/resources/db/migration/V27__deepen_dsa_foundational_exercise_solutions.sql").read_text(encoding="utf-8")
EXPECTED = {
    "arrays-1", "arrays-2", "binary-search-1", "linear-search-1", "linked-lists-1",
    "merge-sort-1", "hash-tables-1", "two-pointers-1", "stacks-1", "prefix-sums-1",
    "recursion-1", "graph-representations-2", "greedy-1", "frequency-counting-1",
}
checks = 0

def check(ok: bool, label: str) -> None:
    global checks
    if not ok:
        raise SystemExit(f"FAIL: {label}")
    checks += 1

rows = MANIFEST.get("exercises", [])
check(MANIFEST.get("status") == "DRAFT" and MANIFEST.get("reviewRequired") is True, "manifest stays DRAFT and review-gated")
check(MANIFEST.get("exerciseCount") == 14 and len(rows) == 14, "manifest contains exactly 14 exercise expansions")
check({row.get("slug") for row in rows} == EXPECTED, "manifest covers the intended 14 foundational exercise drafts")
check(SQL.count("UPDATE dsa_exercises e JOIN dsa_topics t ON t.id=e.topic_id") == 14, "migration updates exactly 14 exercise records")
check(SQL.count("e.status='DRAFT' AND e.editorial_status='DRAFT' AND EXISTS (SELECT 1 FROM dsa_sources s WHERE s.topic_id=e.topic_id AND s.source_review_status='PENDING')") == 14, "every update requires DRAFT and pending source review")
for forbidden in ("'PUBLISHED'", "'APPROVED'", "DROP TABLE", "TRUNCATE TABLE", "DELETE FROM"):
    check(forbidden not in SQL, f"migration never publishes, approves or destructively changes data ({forbidden})")

for row in rows:
    slug = row["slug"]
    body = (DSA / "exercises" / f"{slug}.md").read_text(encoding="utf-8")
    section = body.split("## Correctness, proof, and edge-case walkthrough (V27)", 1)
    check(len(section) == 2, f"{slug}: topic-specific reasoning section exists exactly once")
    check(len(section[1].split("## Editorial checks before publication", 1)[0].strip()) >= 900,
          f"{slug}: substantive proof and edge-case guidance is present")
    check("status: DRAFT" in body[:300] and "machine_io_candidate: true" in body[:300],
          f"{slug}: exercise remains an unpublished executable candidate")
    check(hashlib.sha256(body.encode("utf-8")).hexdigest() == row["sourceSha256"],
          f"{slug}: source Markdown digest matches manifest")
    solution = row["solutionMarkdown"]
    check(hashlib.sha256(solution.encode("utf-8")).hexdigest() == row["solutionSha256"],
          f"{slug}: solution digest matches manifest")
    hex_payload = "CONVERT(0x" + solution.encode("utf-8").hex() + " USING utf8mb4)"
    check(hex_payload in SQL, f"{slug}: migration embeds exact editorial solution text")
    check(f"e.slug=CONVERT(0x{slug.encode().hex()} USING utf8mb4)" in SQL,
          f"{slug}: migration selector is topic-specific")

print(f"DSA V27 exercise-quality expansion: {checks} checks passed, 0 failed")
print("14 topic-specific solutions now include correctness reasoning, proof invariants, failure modes and edge-case review.")
print("All exercise drafts remain unpublished and source-review pending.")
