#!/usr/bin/env python3
"""Generate the additive, idempotent V20 DRAFT stress-suite migration."""
from __future__ import annotations
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "content/dsa/judge-candidates.json"
SUITE = ROOT / "content/dsa/judge-stress-cases.json"
OUTPUT = ROOT / "backend/src/main/resources/db/migration/V20__add_dsa_judge_stress_cases.sql"


def hx(text: str) -> str:
    return "0x" + text.encode("utf-8").hex()


def load_oracle():
    spec = importlib.util.spec_from_file_location("dsa_judge_oracle", ROOT / "scripts/verify_dsa_judge_samples.py")
    if spec is None or spec.loader is None:
        raise RuntimeError("Cannot load independent DSA reference oracle")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main() -> None:
    oracle = load_oracle()
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    suite = json.loads(SUITE.read_text(encoding="utf-8"))
    candidates = {item["slug"] for item in manifest["candidates"]}
    cases = suite.get("cases", [])
    if suite.get("status") != "DRAFT" or len(cases) != 70 or suite.get("caseCount") != 70:
        raise SystemExit("Stress suite must contain exactly 70 DRAFT cases")
    if {case.get("slug") for case in cases} != candidates:
        raise SystemExit("Stress suite must map exactly to all executable candidates")

    chunks = [
        "-- V20 adds a second independent hidden stress/regression case for each executable DSA candidate.",
        "-- Every testcase stays DRAFT and requires administrator review; this migration never approves or publishes data.",
        "-- Together with one public sample and one hidden boundary case, each candidate has a draft set of at least three.",
        "-- The inserts are idempotent, require the exercise and judge config to remain DRAFT, and enforce the 50-case cap.",
        "",
    ]
    for case in cases:
        slug = case["slug"]
        if case.get("status") != "DRAFT" or case.get("hidden") is not True or case.get("reviewRequired") is not True:
            raise SystemExit(f"{slug}: stress case must remain hidden DRAFT and review-gated")
        expected = oracle.run(slug, case["stdin"])
        if oracle.norm(expected) != oracle.norm(case["expectedStdout"]):
            raise SystemExit(f"{slug}: expected output does not match independent oracle")
        title = case["title"]
        query = f"""INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT({hx(title)} USING utf8mb4),
  CONVERT({hx(case['stdin'])} USING utf8mb4),
  CONVERT({hx(case['expectedStdout'])} USING utf8mb4),
  TRUE,2,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT({hx(slug)} USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT({hx(title)} USING utf8mb4));"""
        chunks.append(query)
        chunks.append("")
    OUTPUT.write_text("\n".join(chunks).rstrip() + "\n", encoding="utf-8")
    print(f"Generated {OUTPUT.relative_to(ROOT)} with {len(cases)} hidden DRAFT testcase inserts")


if __name__ == "__main__":
    main()
