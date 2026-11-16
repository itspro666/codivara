#!/usr/bin/env python3
"""Build one additional independent, hidden DSA judge regression case per executable exercise.

All generated testcase rows are authoring candidates and remain DRAFT. Expected outputs
come from the project's independent Python reference-oracle module; they are not approval.
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DSA = ROOT / "content/dsa"
MIGRATION = ROOT / "backend/src/main/resources/db/migration/V32__add_dsa_judge_regression_cases.sql"
SUITE = DSA / "judge-regression-cases-v32.json"

# Deliberately different from the sample/boundary/stress/edge cases. The cases exercise
# empty inputs, duplicate handling, disconnected graphs, negative values, Unicode,
# stable ordering, malformed logical outcomes and failure-path semantics.
INPUTS = {
    "arrays-1": "5\n-9 -9 0 99 -1\n",
    "arrays-2": "0\n",
    "backtracking-1": "2\n-1 -1\n",
    "backtracking-2": "7\n",
    "binary-search-1": "6 4\n1 2 4 4 4 8\n",
    "binary-search-2": "5 3\n7 1 2 3 4\n",
    "binary-search-trees-1": "3\n5 5 7\n",
    "binary-search-trees-2": "5 1\n10 -10 0 15 2\n",
    "binary-trees-1": "3\n8 # #\n",
    "binary-trees-2": "6\n1 2 # 3 # 4\n",
    "bit-manipulation-1": "5\n0 1 2 3 4611686018427387904\n",
    "bit-manipulation-2": "5\n7 -3 7 10 10\n",
    "breadth-first-search-1": "5 3\n0 1\n1 2\n3 4\n3\n",
    "breadth-first-search-2": "5 0 0 1 2\n",
    "counting-radix-sort-1": "6 10\n9 0 5 5 10 1\n",
    "counting-radix-sort-2": "5\n1000000000 0 999999999 0 1\n",
    "depth-first-search-1": "5 3\n0 1\n1 2\n3 4\n",
    "depth-first-search-2": "3 2\n0 1\n2 2\n",
    "dynamic-programming-1": "2 7\n4 6\n",
    "dynamic-programming-2": "abac\nbaca\n",
    "frequency-counting-1": "zxyx\n",
    "frequency-counting-2": "6 3\n5 5 -1 -1 2 2\n",
    "graph-representations-1": "3 4\n0 1\n0 1\n1 1\n2 0\n",
    "graph-representations-2": "1000000000 0\n",
    "greedy-1": "4\n1 4\n4 5\n5 6\n2 3\n",
    "greedy-2": "3\n900 900 1000\n1000 1100 1000\n",
    "hash-tables-1": "2 6\n3 3\n",
    "hash-tables-2": "2\nlisten\nsilent\n",
    "heaps-and-priority-queues-1": "5 3\n4 1 4 2 4\n",
    "heaps-and-priority-queues-2": "2\n0\n0\n",
    "linear-search-1": "5 7\n1 2 3 4 5\n",
    "linear-search-2": "2\n2 2\n",
    "linked-lists-1": "3\n1 2 3\n",
    "linked-lists-2": "5 4\n",
    "merge-sort-1": "5\n5 4 3 2 1\n",
    "merge-sort-2": "0 3\n\n-2 0 4\n",
    "minimum-spanning-trees-1": "3 3\n0 1 0\n1 2 0\n0 2 5\n",
    "minimum-spanning-trees-2": "4 3\n0 1 1\n1 2 3\n2 3 5\n",
    "monotonic-stack-1": "4\n5 5 4 6\n",
    "monotonic-stack-2": "4 1\n-5 -1 -3 -8\n",
    "prefix-sums-1": "3 2\n-5 10 2\n0 2\n1 1\n",
    "prefix-sums-2": "0 0\n",
    "problem-solving-patterns-1": "dvdf\n",
    "problem-solving-patterns-2": "4 0\n-2 -1 0 2\n",
    "queues-and-deques-1": "1 6\nENQ 7\nENQ 8\nFRONT\nDEQ\nDEQ\nEMPTY\n",
    "queues-and-deques-2": "aabbcc\n",
    "quicksort-1": "0\n",
    "quicksort-2": "5\n3 3 -1 8 0\n",
    "recursion-1": "3\n-2 0 5\n",
    "recursion-2": "2\n1 -1\n",
    "shortest-paths-1": "4 2\n0 1 7\n1 2 2\n0\n",
    "shortest-paths-2": "3 2\n0 1 1\n2 2 -1\n0\n",
    "sliding-window-1": "3 2\n-5 -1 -3\n",
    "sliding-window-2": "a😀aé\n",
    "sorting-fundamentals-1": "5\n7 7 7 7 7\n",
    "sorting-fundamentals-2": "4\n10 alpha\n10 beta\n5 gamma\n10 delta\n",
    "stacks-1": "([{}])abc\n",
    "stacks-2": "3\n2 2 3\n",
    "strings-1": "Was it a rat I saw?\n",
    "strings-2": "aabbcc\n",
    "topological-sort-1": "4 2\n0 1\n2 3\n",
    "topological-sort-2": "3 3\n0 1\n1 2\n2 0\n",
    "tree-traversals-1": "3\n3 1 2\n",
    "tree-traversals-2": "6\n1 2 # 3 # 4\n",
    "tries-1": "3 3\napp\napple\ncat\napp\napt\nz\n",
    "tries-2": "6\nINSERT apple\nSEARCH apple\nSEARCH app\nPREFIX app\nINSERT app\nSEARCH app\n",
    "two-pointers-1": "4 0\n-3 -1 1 2\n",
    "two-pointers-2": "4 9\n1 9 9 2\n",
    "union-find-1": "3 6\nUNION 0 1\nUNION 0 1\nSAME 0 1\nSAME 1 2\nUNION 1 2\nSAME 0 2\n",
    "union-find-2": "3 2\n1 1\n0 2\n",
}


def load_oracle():
    spec = importlib.util.spec_from_file_location("dsa_judge_oracle_v32", ROOT / "scripts/verify_dsa_judge_samples.py")
    if spec is None or spec.loader is None:
        raise RuntimeError("Unable to load the DSA reference oracle")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def sql_hex(value: str) -> str:
    return "CONVERT(0x" + value.encode("utf-8").hex() + " USING utf8mb4)"


def build() -> None:
    oracle = load_oracle()
    candidates_doc = json.loads((DSA / "judge-candidates.json").read_text(encoding="utf-8"))
    candidates = {item["slug"]: item for item in candidates_doc["candidates"]}
    if candidates_doc.get("status") != "DRAFT" or set(INPUTS) != set(candidates):
        raise SystemExit("V32 input inventory must match all 70 DRAFT executable candidates")

    old_suites = [
        candidates_doc,
        json.loads((DSA / "judge-boundary-cases.json").read_text(encoding="utf-8")),
        json.loads((DSA / "judge-stress-cases.json").read_text(encoding="utf-8")),
        json.loads((DSA / "judge-edge-cases.json").read_text(encoding="utf-8")),
        json.loads((DSA / "judge-public-samples-v26.json").read_text(encoding="utf-8")),
    ]
    old_by_slug = []
    for suite in old_suites:
        rows = suite.get("candidates", suite.get("cases", []))
        old_by_slug.append({row["slug"]: row for row in rows})

    cases = []
    statements = []
    for slug in sorted(candidates):
        stdin = INPUTS[slug]
        for index, old in enumerate(old_by_slug):
            prior = old.get(slug)
            if prior:
                prior_input = prior.get("stdin") or prior.get("sample", {}).get("stdin")
                if prior_input == stdin:
                    raise SystemExit(f"V32 input duplicates an existing sample/case for {slug}")
        expected = oracle.run(slug, stdin)
        title = f"Draft regression — {slug}"
        case = {
            "slug": slug,
            "title": title,
            "category": "REGRESSION",
            "stdin": stdin,
            "expectedStdout": expected,
            "expectedSha256": hashlib.sha256(expected.encode("utf-8")).hexdigest(),
            "hidden": True,
            "sortOrder": 5,
            "status": "DRAFT",
            "reviewRequired": True,
        }
        cases.append(case)
        statements.append(
            "INSERT INTO dsa_exercise_test_cases "
            "(exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status) "
            f"SELECT e.id,{sql_hex(title)},{sql_hex(stdin)},{sql_hex(expected)},TRUE,5,'DRAFT' "
            f"FROM dsa_exercises e WHERE e.slug={sql_hex(slug)} AND e.status='DRAFT' "
            "AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg "
            "WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT') "
            "AND (SELECT COUNT(*) FROM dsa_exercise_test_cases existing "
            "WHERE existing.exercise_id=e.id) < 50 "
            f"AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases t "
            f"WHERE t.exercise_id=e.id AND t.title={sql_hex(title)});"
        )

    suite_doc = {
        "schemaVersion": 1,
        "status": "DRAFT",
        "reviewRequired": True,
        "caseCount": len(cases),
        "hidden": True,
        "description": (
            "One additional independently selected regression input for each of the 70 "
            "executable DSA candidates. Expected outputs are generated by the offline "
            "reference-oracle harness. These cases are hidden DRAFT authoring candidates, "
            "not administrator-approved judge data."
        ),
        "sourceOracle": "scripts/verify_dsa_judge_samples.py",
        "cases": cases,
    }
    SUITE.write_text(json.dumps(suite_doc, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    header = (
        "-- V32 adds one additional hidden regression candidate for each executable DSA exercise.\n"
        "-- All rows remain DRAFT, are gated on DRAFT exercise/config state, and require review.\n"
        "-- The 50-case cap and title-based idempotence guard are checked per exercise.\n"
    )
    MIGRATION.write_text(header + "\n".join(statements) + "\n", encoding="utf-8")
    print(f"V32 regression authoring artifacts generated: {len(cases)} DRAFT cases")


if __name__ == "__main__":
    build()
