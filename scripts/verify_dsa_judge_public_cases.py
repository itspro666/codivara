#!/usr/bin/env python3
"""Verify the additional visible DSA judge candidates remain distinct DRAFT data."""
from __future__ import annotations

import hashlib
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DSA = ROOT / "content/dsa"


def load_oracle():
    spec = importlib.util.spec_from_file_location(
        "dsa_judge_public_oracle", ROOT / "scripts/verify_dsa_judge_samples.py"
    )
    if spec is None or spec.loader is None:
        raise RuntimeError("Unable to load DSA reference oracle")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main() -> None:
    oracle = load_oracle()
    candidate_doc = json.loads((DSA / "judge-candidates.json").read_text(encoding="utf-8"))
    suite_doc = json.loads((DSA / "judge-public-samples-v26.json").read_text(encoding="utf-8"))
    hidden_suites = [
        json.loads((DSA / filename).read_text(encoding="utf-8"))
        for filename in (
            "judge-boundary-cases.json",
            "judge-stress-cases.json",
            "judge-edge-cases.json",
        )
    ]
    candidates = {item["slug"]: item for item in candidate_doc["candidates"]}
    cases = suite_doc.get("cases", [])
    if candidate_doc.get("status") != "DRAFT":
        raise SystemExit("FAIL: base candidate manifest must remain DRAFT")
    if suite_doc.get("status") != "DRAFT" or suite_doc.get("reviewRequired") is not True:
        raise SystemExit("FAIL: additional public sample manifest must remain DRAFT/review-gated")
    if suite_doc.get("hidden") is not False or suite_doc.get("caseCount") != 70 or len(cases) != 70:
        raise SystemExit("FAIL: V26 public sample manifest must contain exactly 70 visible DRAFT cases")
    if {item.get("slug") for item in cases} != set(candidates):
        raise SystemExit("FAIL: V26 public sample suite must cover exactly the 70 executable candidates")

    hidden_by_slug = []
    for suite in hidden_suites:
        if suite.get("status") != "DRAFT" or len(suite.get("cases", [])) != 70:
            raise SystemExit("FAIL: existing hidden suite is incomplete or not DRAFT")
        hidden_by_slug.append({item["slug"]: item for item in suite["cases"]})

    passed = 0
    for case in cases:
        slug = case["slug"]
        if case.get("status") != "DRAFT" or case.get("hidden") is not False or case.get("reviewRequired") is not True:
            raise SystemExit(f"FAIL: {slug} V26 sample must remain visible DRAFT and review-gated")
        if case.get("sortOrder") != 4:
            raise SystemExit(f"FAIL: {slug} V26 sample has an unexpected sort order")
        occupied = {candidates[slug]["sample"]["stdin"]}
        occupied.update(suite[slug]["stdin"] for suite in hidden_by_slug)
        if case["stdin"] in occupied:
            raise SystemExit(f"FAIL: {slug} V26 stdin duplicates an existing sample/hidden case")
        actual = oracle.run(slug, case["stdin"])
        if oracle.norm(actual) != oracle.norm(case["expectedStdout"]):
            raise SystemExit(f"FAIL: {slug} V26 oracle mismatch: {actual!r} != {case['expectedStdout']!r}")
        digest = hashlib.sha256(case["expectedStdout"].encode("utf-8")).hexdigest()
        if case.get("expectedSha256") != digest:
            raise SystemExit(f"FAIL: {slug} V26 expected-output digest mismatch")
        passed += 1

    migration_path = ROOT / "backend/src/main/resources/db/migration/V26__add_dsa_public_sample_cases.sql"
    migration = migration_path.read_text(encoding="utf-8")
    if migration.count("INSERT INTO dsa_exercise_test_cases") != 70:
        raise SystemExit("FAIL: V26 migration must contain exactly 70 inserts")
    if migration.count("FALSE,4,'DRAFT'") != 70:
        raise SystemExit("FAIL: V26 migration must add visible DRAFT cases only")
    forbidden = ("'APPROVED'", "'READY'", "'PUBLISHED'", "DROP TABLE", "TRUNCATE TABLE", "DELETE FROM")
    if any(token in migration for token in forbidden):
        raise SystemExit("FAIL: V26 migration contains approval/publication or destructive SQL")
    if migration.count("AND e.status='DRAFT'") != 70:
        raise SystemExit("FAIL: V26 migration must guard every insert on a DRAFT exercise")
    if migration.count("cfg.status='DRAFT'") != 70:
        raise SystemExit("FAIL: V26 migration must guard every insert on a DRAFT judge config")
    if migration.count("< 50") != 70 or migration.count("NOT EXISTS") != 70:
        raise SystemExit("FAIL: V26 migration must enforce per-exercise cap and idempotence")
    for case in cases:
        for value in (case["slug"], case["title"], case["stdin"], case["expectedStdout"]):
            marker = "0x" + value.encode("utf-8").hex()
            if marker not in migration:
                raise SystemExit(f"FAIL: V26 migration is missing a payload for {case['slug']}")

    print(f"DSA judge additional public suite: {passed}/70 oracle and metadata checks passed")
    print("V26 contributes 70 distinct visible DRAFT cases; manual administrator review remains mandatory.")


if __name__ == "__main__":
    main()
