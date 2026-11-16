#!/usr/bin/env python3
"""Validate the draft hidden boundary suite against independent reference oracles."""
from __future__ import annotations
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def load_oracle():
    spec = importlib.util.spec_from_file_location("dsa_judge_oracle", ROOT / "scripts/verify_dsa_judge_samples.py")
    if spec is None or spec.loader is None:
        raise RuntimeError("Unable to load reference oracle module")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

def main() -> None:
    oracle = load_oracle()
    manifest = json.loads((ROOT / "content/dsa/judge-candidates.json").read_text(encoding="utf-8"))
    suite = json.loads((ROOT / "content/dsa/judge-boundary-cases.json").read_text(encoding="utf-8"))
    candidates = {x["slug"]: x for x in manifest["candidates"]}
    cases = suite.get("cases", [])
    if suite.get("status") != "DRAFT" or suite.get("caseCount") != 70 or len(cases) != 70:
        raise SystemExit("FAIL: boundary suite must contain exactly 70 DRAFT cases")
    if {x.get("slug") for x in cases} != set(candidates):
        raise SystemExit("FAIL: boundary suite slugs differ from the 70 executable candidates")
    passed = 0
    for case in cases:
        slug = case["slug"]
        if case.get("status") != "DRAFT" or case.get("hidden") is not True or case.get("reviewRequired") is not True:
            raise SystemExit(f"FAIL: {slug} must remain hidden, DRAFT and review-gated")
        actual = oracle.run(slug, case["stdin"])
        if oracle.norm(actual) != oracle.norm(case["expectedStdout"]):
            raise SystemExit(f"FAIL: {slug} boundary oracle mismatch: {actual!r} != {case['expectedStdout']!r}")
        passed += 1
    print(f"DSA judge boundary suite: {passed}/70 passed against independent Python reference oracles")
    print("All 70 additional cases are hidden DRAFT records requiring administrator review.")

if __name__ == "__main__":
    main()
