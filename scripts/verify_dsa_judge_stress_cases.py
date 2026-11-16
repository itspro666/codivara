#!/usr/bin/env python3
"""Verify the independent DSA stress/regression cases against reference oracles."""
from __future__ import annotations
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load_oracle():
    spec = importlib.util.spec_from_file_location("dsa_judge_oracle", ROOT / "scripts/verify_dsa_judge_samples.py")
    if spec is None or spec.loader is None:
        raise RuntimeError("Unable to load independent DSA reference oracle")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main() -> None:
    oracle = load_oracle()
    manifest = json.loads((ROOT / "content/dsa/judge-candidates.json").read_text(encoding="utf-8"))
    boundaries = json.loads((ROOT / "content/dsa/judge-boundary-cases.json").read_text(encoding="utf-8"))
    suite = json.loads((ROOT / "content/dsa/judge-stress-cases.json").read_text(encoding="utf-8"))
    candidates = {item["slug"]: item for item in manifest["candidates"]}
    boundary_by_slug = {item["slug"]: item for item in boundaries["cases"]}
    stress = suite.get("cases", [])
    if suite.get("status") != "DRAFT" or suite.get("caseCount") != 70 or len(stress) != 70:
        raise SystemExit("FAIL: expected exactly 70 DRAFT stress cases")
    if {item.get("slug") for item in stress} != set(candidates):
        raise SystemExit("FAIL: stress suite does not cover exactly the 70 executable candidates")

    passed = 0
    for case in stress:
        slug = case["slug"]
        sample = candidates[slug]["sample"]["stdin"]
        boundary = boundary_by_slug[slug]["stdin"]
        if case.get("status") != "DRAFT" or case.get("hidden") is not True or case.get("reviewRequired") is not True:
            raise SystemExit(f"FAIL: {slug} stress case must remain hidden DRAFT and review-gated")
        if case.get("category") != "STRESS_OR_REGRESSION":
            raise SystemExit(f"FAIL: {slug} stress case has an incorrect category")
        if case["stdin"] in {sample, boundary}:
            raise SystemExit(f"FAIL: {slug} stress input duplicates its sample or boundary input")
        actual = oracle.run(slug, case["stdin"])
        if oracle.norm(actual) != oracle.norm(case["expectedStdout"]):
            raise SystemExit(f"FAIL: {slug} stress oracle mismatch: {actual!r} != {case['expectedStdout']!r}")
        passed += 1

    print(f"DSA judge stress/regression suite: {passed}/70 passed against independent Python reference oracles")
    print("Each executable exercise now has a sample plus two additional distinct draft cases; the two added cases remain hidden and review-gated.")


if __name__ == "__main__":
    main()
