#!/usr/bin/env python3
"""Validate unique hidden DRAFT edge cases against independent DSA oracles."""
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
    suites = {
        name: json.loads((ROOT / "content/dsa" / name).read_text(encoding="utf-8"))
        for name in ("judge-boundary-cases.json", "judge-stress-cases.json", "judge-edge-cases.json")
    }
    candidates = {item["slug"]: item for item in manifest["candidates"]}
    by_slug = {}
    for filename, suite in suites.items():
        if suite.get("status") != "DRAFT" or suite.get("caseCount") != 70 or len(suite.get("cases", [])) != 70:
            raise SystemExit(f"FAIL: {filename} must contain exactly 70 DRAFT cases")
        by_slug[filename] = {item["slug"]: item for item in suite["cases"]}
        if set(by_slug[filename]) != set(candidates):
            raise SystemExit(f"FAIL: {filename} does not map exactly to executable candidates")

    passed = 0
    for slug, candidate in candidates.items():
        sample = candidate["sample"]["stdin"]
        seen = {sample}
        for filename, expected_category in (
            ("judge-boundary-cases.json", "BOUNDARY_OR_EDGE"),
            ("judge-stress-cases.json", "STRESS_OR_REGRESSION"),
            ("judge-edge-cases.json", "EDGE_CASE"),
        ):
            case = by_slug[filename][slug]
            if case.get("status") != "DRAFT" or case.get("hidden") is not True or case.get("reviewRequired") is not True:
                raise SystemExit(f"FAIL: {slug} in {filename} is not hidden DRAFT/review-gated")
            if case.get("category") != expected_category:
                raise SystemExit(f"FAIL: {slug} in {filename} has unexpected category")
            if case["stdin"] in seen:
                raise SystemExit(f"FAIL: {slug} contains duplicate sample/boundary/stress/edge input")
            seen.add(case["stdin"])
            actual = oracle.run(slug, case["stdin"])
            if oracle.norm(actual) != oracle.norm(case["expectedStdout"]):
                raise SystemExit(f"FAIL: {slug} {expected_category} output mismatch: {actual!r} != {case['expectedStdout']!r}")
        passed += 1

    print(f"DSA judge edge-suite verification: {passed}/70 candidates passed")
    print("Each executable candidate has one sample and three distinct hidden DRAFT cases; all require administrator review.")


if __name__ == "__main__":
    main()
