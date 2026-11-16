#!/usr/bin/env python3
"""Generate the additive V21 DRAFT edge-suite migration."""
from __future__ import annotations
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "content/dsa/judge-candidates.json"
SUITE = ROOT / "content/dsa/judge-edge-cases.json"
CLARIFICATIONS = ROOT / "content/dsa/judge-contract-clarifications.json"
OUTPUT = ROOT / "backend/src/main/resources/db/migration/V21__add_dsa_judge_edge_cases.sql"


def hx(value: str) -> str:
    return "0x" + value.encode("utf-8").hex()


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
    clarification_data = json.loads(CLARIFICATIONS.read_text(encoding="utf-8"))
    candidates = {item["slug"] for item in manifest["candidates"]}
    cases = suite.get("cases", [])
    if suite.get("status") != "DRAFT" or len(cases) != 70 or suite.get("caseCount") != 70:
        raise SystemExit("Edge suite must contain exactly 70 DRAFT cases")
    if {case.get("slug") for case in cases} != candidates:
        raise SystemExit("Edge suite must map exactly to all executable candidates")
    clarifications = clarification_data.get("clarifications", [])
    if clarification_data.get("status") != "DRAFT" or clarification_data.get("clarificationCount") != len(clarifications):
        raise SystemExit("Contract clarification manifest must remain internally consistent and DRAFT")
    if any(item.get("status") != "DRAFT" or item.get("reviewRequired") is not True for item in clarifications):
        raise SystemExit("Every contract clarification must remain DRAFT and review-gated")

    chunks = [
        "-- V21 clarifies 18 DRAFT contracts and adds one additional distinct hidden edge testcase for every executable DSA exercise.",
        "-- Every testcase remains DRAFT and requires explicit administrator review; no approval or publication occurs.",
        "-- Inserts are idempotent, only target DRAFT exercises/configs, and retain the per-exercise 50-case ceiling.",
        "-- A guarded repair corrects the V16 bit-manipulation-2 DRAFT boundary example, but never changes reviewed data.",
        "",
        "UPDATE dsa_exercise_test_cases t",
        "JOIN dsa_exercises e ON e.id=t.exercise_id",
        "SET t.stdin_data=CONVERT(" + hx("5\n7 -2147483648 7 3 3\n") + " USING utf8mb4),",
        "    t.expected_stdout=CONVERT(" + hx("-2147483648\n") + " USING utf8mb4)",
        "WHERE e.slug=CONVERT(" + hx("bit-manipulation-2") + " USING utf8mb4)",
        "  AND e.status='DRAFT'",
        "  AND t.title=CONVERT(" + hx("Draft boundary — bit-manipulation-2") + " USING utf8mb4)",
        "  AND t.status='DRAFT' AND t.is_hidden=TRUE;",
        "",
    ]

    for item in clarifications:
        slug = item["slug"]
        chunks.append(f"""UPDATE dsa_exercise_judge_configs cfg
JOIN dsa_exercises e ON e.id=cfg.exercise_id
SET cfg.input_contract=CONVERT({hx(item['inputContract'])} USING utf8mb4),
    cfg.output_contract=CONVERT({hx(item['outputContract'])} USING utf8mb4)
WHERE e.slug=CONVERT({hx(slug)} USING utf8mb4)
  AND e.status='DRAFT' AND cfg.status='DRAFT';""")
        chunks.append("")

    previous_cases = {}
    for filename in ("judge-candidates.json", "judge-boundary-cases.json", "judge-stress-cases.json"):
        data = json.loads((ROOT / "content/dsa" / filename).read_text(encoding="utf-8"))
        if filename == "judge-candidates.json":
            previous_cases = {item["slug"]: {item["sample"]["stdin"]} for item in data["candidates"]}
        else:
            for item in data["cases"]:
                previous_cases[item["slug"]].add(item["stdin"])

    for case in cases:
        slug = case["slug"]
        if case.get("status") != "DRAFT" or case.get("hidden") is not True or case.get("reviewRequired") is not True:
            raise SystemExit(f"{slug}: edge case must remain hidden DRAFT and review-gated")
        if case.get("category") != "EDGE_CASE" or case.get("sortOrder") != 3:
            raise SystemExit(f"{slug}: unexpected edge case category/order")
        if case["stdin"] in previous_cases[slug]:
            raise SystemExit(f"{slug}: edge input duplicates sample/boundary/stress data")
        actual = oracle.run(slug, case["stdin"])
        if oracle.norm(actual) != oracle.norm(case["expectedStdout"]):
            raise SystemExit(f"{slug}: expected output does not match independent oracle")
        title = case["title"]
        chunks.append(f"""INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT({hx(title)} USING utf8mb4),
  CONVERT({hx(case['stdin'])} USING utf8mb4),
  CONVERT({hx(case['expectedStdout'])} USING utf8mb4),
  TRUE,3,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT({hx(slug)} USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT({hx(title)} USING utf8mb4));""")
        chunks.append("")
    OUTPUT.write_text("\n".join(chunks).rstrip() + "\n", encoding="utf-8")
    print(f"Generated {OUTPUT.relative_to(ROOT)} with {len(clarifications)} DRAFT contract clarifications and {len(cases)} hidden DRAFT edge testcase inserts")


if __name__ == "__main__":
    main()
