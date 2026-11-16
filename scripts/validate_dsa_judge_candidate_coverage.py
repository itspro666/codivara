#!/usr/bin/env python3
"""Validate draft-only judge scaffolding for executable DSA exercise candidates."""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXERCISES = ROOT / "content/dsa/exercises"
MANIFEST = ROOT / "content/dsa/judge-candidates.json"
MIGRATION = ROOT / "backend/src/main/resources/db/migration/V14__seed_dsa_judge_draft_candidates.sql"
checks = 0


def check(condition: bool, message: str) -> None:
    global checks
    if not condition:
        raise SystemExit(f"FAIL: {message}")
    checks += 1


files = sorted(EXERCISES.glob("*.md"))
candidates = {p.stem for p in files if "machine_io_candidate: true" in p.read_text(encoding="utf-8")}
non_candidates = {p.stem for p in files} - candidates
payload = json.loads(MANIFEST.read_text(encoding="utf-8"))
entries = payload.get("candidates", [])
by_slug = {item.get("slug"): item for item in entries}

check(len(files) == 72, "the curriculum still contains 72 exercise drafts")
check(len(candidates) == 70, "exactly 70 exercises are explicitly machine-I/O candidates")
check(len(non_candidates) == 2, "the two explanation-only algorithm-analysis exercises remain outside code judging")
check(payload.get("status") == "DRAFT", "candidate manifest is draft-only")
check(payload.get("candidateCount") == 70 and len(entries) == 70, "manifest count matches 70 candidates")
check(set(by_slug) == candidates, "manifest candidate slugs exactly match exercise metadata")

for slug, item in by_slug.items():
    check(item.get("status") == "DRAFT", f"{slug} remains DRAFT")
    check(item.get("reviewRequired") is True, f"{slug} requires manual review")
    check(bool(item.get("inputContract", "").strip()), f"{slug} has an input contract draft")
    check(bool(item.get("outputContract", "").strip()), f"{slug} has an output contract draft")
    sample = item.get("sample", {})
    check(sample.get("status") == "DRAFT", f"{slug} sample testcase remains DRAFT")
    check(sample.get("hidden") is False, f"{slug} sample is visible draft data")
    check(isinstance(sample.get("stdin"), str) and isinstance(sample.get("expectedStdout"), str), f"{slug} sample I/O is represented as text")

sql = MIGRATION.read_text(encoding="utf-8")
check(sql.count("INSERT INTO dsa_exercise_judge_configs") == 70, "V14 seeds one config candidate per executable exercise")
check(sql.count("INSERT INTO dsa_exercise_test_cases") == 70, "V14 seeds one sample testcase per executable exercise")
check(sql.count("'DRAFT'") >= 96, "V14 inserts judge configs and testcases as DRAFT")
for forbidden in ("'APPROVED'", "'READY'", "'PUBLISHED'", "DROP TABLE", "TRUNCATE TABLE", "DELETE FROM"):
    check(forbidden not in sql, f"V14 does not contain {forbidden}")
for slug in sorted(candidates):
    encoded = "0x" + slug.encode("utf-8").hex()
    check(encoded in sql, f"V14 includes candidate {slug}")
for slug in sorted(non_candidates):
    encoded = "0x" + slug.encode("utf-8").hex()
    check(encoded not in sql, f"V14 excludes explanation-only exercise {slug}")

# Bulk-import endpoint policy: bounded, atomic, and draft-only.
service_path = "backend/src/main/java/com/backendatlas/dsa/DsaJudgeService.java"
service = (ROOT / service_path).read_text(encoding="utf-8")
for fragment in (
    "bulkImportTestCases", "@Transactional", "existing + drafts.size() > MAX_TEST_CASES",
    "totalBytes > 256 * 1024", "VALUES(?,?,?,?,?,?,'DRAFT')", "invalidateConfigApproval(exerciseId)",
):
    check(fragment in service, f"bulk import service enforces {fragment}")
controller = (ROOT / "backend/src/main/java/com/backendatlas/dsa/DsaJudgeAdminController.java").read_text(encoding="utf-8")
check('@RequestMapping("/api/admin/dsa/exercises/{exerciseId}/judge")' in controller, "bulk import remains under ADMIN-only API namespace")
check('@PostMapping("/test-cases/import")' in controller, "bulk import endpoint exists")
dtos = (ROOT / "backend/src/main/java/com/backendatlas/dsa/DsaJudgeDtos.java").read_text(encoding="utf-8")
check("@NotEmpty @Size(max = 50) List<@jakarta.validation.Valid TestCaseRequest>" in dtos, "bulk import request validates batch size and cascades testcase validation")
check("existing.exercise_id=e.id) < 50" in sql, "V14 respects the existing 50-case cap")
test = (ROOT / "backend/src/test/java/com/backendatlas/dsa/DsaJudgeBulkImportValidationTest.java").read_text(encoding="utf-8")
for method in ("acceptsBoundedNonEmptyDraftBatch", "rejectsEmptyBatch", "rejectsMoreThanFiftyCases", "cascadesValidationToEveryImportedCase"):
    check(method in test, f"bulk import validation test {method} exists")
frontend = (ROOT / "frontend/src/components/DsaJudgeAdminPanel.tsx").read_text(encoding="utf-8")
for fragment in ("Bulk import draft testcases", "JSON.parse(bulkJson)", "/test-cases/import", "Import as DRAFT"):
    check(fragment in frontend, f"admin UI includes {fragment}")

print(f"Codivara DSA judge candidate coverage: {checks} checks passed, 0 failed")
print("70 executable candidates have draft-only judge scaffolds; the 2 explanation-only algorithm-analysis exercises are excluded.")
print("Every imported or seeded testcase still requires independent administrator review; no config is READY.")
