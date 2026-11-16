#!/usr/bin/env python3
"""Verify V32 regression cases against reference oracles and draft-only migration policy."""
from __future__ import annotations

import hashlib
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DSA = ROOT / "content/dsa"


def load_oracle():
    spec = importlib.util.spec_from_file_location("dsa_judge_regression_oracle_v32", ROOT / "scripts/verify_dsa_judge_samples.py")
    if spec is None or spec.loader is None:
        raise RuntimeError("Unable to load the independent DSA reference oracle")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def require(condition: bool, message: str) -> None:
    if not condition:
        raise SystemExit("FAIL: " + message)


def main() -> None:
    oracle = load_oracle()
    candidates_doc = json.loads((DSA / "judge-candidates.json").read_text(encoding="utf-8"))
    suite = json.loads((DSA / "judge-regression-cases-v32.json").read_text(encoding="utf-8"))
    candidates = {item["slug"]: item for item in candidates_doc["candidates"]}
    cases = suite.get("cases", [])

    require(candidates_doc.get("status") == "DRAFT", "base candidate manifest must remain DRAFT")
    require(suite.get("status") == "DRAFT" and suite.get("reviewRequired") is True and suite.get("hidden") is True,
            "V32 suite must remain hidden DRAFT and review-gated")
    require(suite.get("caseCount") == 70 and len(cases) == 70, "V32 must contain exactly 70 cases")
    require({case.get("slug") for case in cases} == set(candidates), "V32 slugs must cover exactly the executable candidates")

    prior_suites = [
        candidates_doc,
        json.loads((DSA / "judge-boundary-cases.json").read_text(encoding="utf-8")),
        json.loads((DSA / "judge-stress-cases.json").read_text(encoding="utf-8")),
        json.loads((DSA / "judge-edge-cases.json").read_text(encoding="utf-8")),
        json.loads((DSA / "judge-public-samples-v26.json").read_text(encoding="utf-8")),
    ]
    prior_inputs = {}
    for old_suite in prior_suites:
        rows = old_suite.get("candidates", old_suite.get("cases", []))
        for row in rows:
            slug = row["slug"]
            value = row.get("stdin") or row.get("sample", {}).get("stdin")
            if value is not None:
                prior_inputs.setdefault(slug, set()).add(value)

    passed = 0
    for case in cases:
        slug = case["slug"]
        require(case.get("status") == "DRAFT" and case.get("hidden") is True and case.get("reviewRequired") is True,
                f"{slug} must remain hidden, DRAFT and review-gated")
        require(case.get("category") == "REGRESSION" and case.get("sortOrder") == 5,
                f"{slug} has incorrect regression metadata")
        require(case["stdin"] not in prior_inputs.get(slug, set()), f"{slug} duplicates an earlier sample or suite input")
        expected = oracle.run(slug, case["stdin"])
        require(oracle.norm(expected) == oracle.norm(case["expectedStdout"]), f"{slug} reference-oracle mismatch")
        digest = hashlib.sha256(case["expectedStdout"].encode("utf-8")).hexdigest()
        require(case.get("expectedSha256") == digest, f"{slug} expected-output SHA-256 mismatch")
        passed += 1

    migration_path = ROOT / "backend/src/main/resources/db/migration/V32__add_dsa_judge_regression_cases.sql"
    migration = migration_path.read_text(encoding="utf-8")
    require(migration.count("INSERT INTO dsa_exercise_test_cases") == 70, "V32 must contain exactly 70 inserts")
    require(migration.count("TRUE,5,'DRAFT'") == 70, "all V32 rows must be hidden sort-order-5 DRAFT")
    require(migration.count("AND e.status='DRAFT'") == 70, "every insert must be gated on a DRAFT exercise")
    require(migration.count("cfg.status='DRAFT'") == 70, "every insert must be gated on a DRAFT judge config")
    require(migration.count("< 50") == 70 and migration.count("NOT EXISTS") == 70,
            "every insert must enforce the case cap and title-idempotence guard")
    forbidden = ("'APPROVED'", "'READY'", "'PUBLISHED'", "DROP TABLE", "TRUNCATE TABLE", "DELETE FROM")
    require(not any(value in migration for value in forbidden), "V32 must not approve, publish or destructively modify records")
    for case in cases:
        for value in (case["slug"], case["title"], case["stdin"], case["expectedStdout"]):
            require("0x" + value.encode("utf-8").hex() in migration, f"V32 SQL payload is missing for {case['slug']}")

    print(f"DSA judge V32 regression suite: {passed}/70 cases passed")
    print("All cases remain hidden DRAFT candidates; approval and publication are still blocked by review policy.")


if __name__ == "__main__":
    main()
