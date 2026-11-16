#!/usr/bin/env python3
"""Generate a second visible-sample candidate for every executable DSA task.

The expected output is produced by the separately maintained Python oracle. All
rows remain DRAFT and review-gated; no public learner API can see them before
an administrator explicitly approves them.
"""
from __future__ import annotations
import hashlib
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DSA = ROOT / "content/dsa"
MIGRATION = ROOT / "backend/src/main/resources/db/migration/V26__add_dsa_public_sample_cases.sql"
MANIFEST = DSA / "judge-public-samples-v26.json"

INPUTS = {
    "arrays-1": "4\n-9 -4 -7 -12\n",
    "arrays-2": "6\n-3 -3 -1 0 0 8\n",
    "backtracking-1": "1\n7\n",
    "backtracking-2": "6\n",
    "binary-search-1": "5 0\n0 1 2 3 4\n",
    "binary-search-2": "7 4\n6 7 0 1 2 4 5\n",
    "binary-search-trees-1": "7\n5 3 7 2 4 6 8\n",
    "binary-search-trees-2": "7 1\n8 3 10 1 6 9 14\n",
    "binary-trees-1": "5\n1 2 3 4 5\n",
    "binary-trees-2": "7\n1 2 # 3 # 4 #\n",
    "bit-manipulation-1": "5\n1 3 255 1024 4095\n",
    "bit-manipulation-2": "6\n4 1 2 1 2 4\n",
    "breadth-first-search-1": "6 3\n0 1\n1 2\n3 4\n3\n",
    "breadth-first-search-2": "5 2 2 4 4\n",
    "counting-radix-sort-1": "6 10\n0 10 5 5 1 0\n",
    "counting-radix-sort-2": "7\n100000 0 999 10 100 1 100000\n",
    "depth-first-search-1": "6 4\n0 1\n1 2\n3 4\n4 5\n",
    "depth-first-search-2": "5 4\n0 1\n1 2\n0 3\n3 4\n",
    "dynamic-programming-1": "2 7\n3 4\n",
    "dynamic-programming-2": "banana\nbandana\n",
    "frequency-counting-1": "aabbcd\n",
    "frequency-counting-2": "7 4\n5 5 2 2 9 9 1\n",
    "graph-representations-1": "5 5\n0 1\n0 1\n1 3\n3 4\n2 4\n",
    "graph-representations-2": "6 7\n",
    "greedy-1": "5\n1 2\n2 3\n1 4\n4 6\n6 8\n",
    "greedy-2": "4\n900 930 1000 1030\n930 1000 1030 1100\n",
    "hash-tables-1": "5 13\n8 1 7 6 12\n",
    "hash-tables-2": "5\nlisten\nsilent\nenlist\ngoogle\ngoogol\n",
    "heaps-and-priority-queues-1": "6 1\n-8 -3 -10 -1 -4 -6\n",
    "heaps-and-priority-queues-2": "3\n0\n2 1 3\n1 2\n",
    "linear-search-1": "5 99\n2 4 6 8 10\n",
    "linear-search-2": "1\n-2147483648\n",
    "linked-lists-1": "0\n",
    "linked-lists-2": "1 -1\n42\n",
    "merge-sort-1": "6\n1 2 3 4 5 6\n",
    "merge-sort-2": "0 3\n\n1 2 3\n",
    "minimum-spanning-trees-1": "3 3\n0 1 2\n1 2 1\n0 2 8\n",
    "minimum-spanning-trees-2": "4 4\n0 1 1\n1 2 2\n2 3 2\n0 3 4\n",
    "monotonic-stack-1": "5\n1 2 3 4 5\n",
    "monotonic-stack-2": "5 2\n-9 -2 -7 -1 -8\n",
    "prefix-sums-1": "1 2\n-7\n0 0\n0 0\n",
    "prefix-sums-2": "6 -2\n-1 1 -1 1 -2 -2\n",
    "problem-solving-patterns-1": "abba\n",
    "problem-solving-patterns-2": "5 100\n1 2 3 4 5\n",
    "queues-and-deques-1": "2 6\nDEQ\nENQ 4\nENQ 5\nENQ 6\nFRONT\nEMPTY\n",
    "queues-and-deques-2": "aabcddbe\n",
    "quicksort-1": "1\n42\n",
    "quicksort-2": "0\n",
    "recursion-1": "0\n",
    "recursion-2": "1\n9\n",
    "shortest-paths-1": "5 4\n0 1 0\n1 2 2\n0 2 8\n3 4 1\n0\n",
    "shortest-paths-2": "4 3\n0 1 4\n1 2 -2\n2 3 3\n0\n",
    "sliding-window-1": "5 2\n-8 -3 -6 -2 -9\n",
    "sliding-window-2": "a🙂a🙂\n",
    "sorting-fundamentals-1": "7\n4 4 -1 0 4 -1 2\n",
    "sorting-fundamentals-2": "5\n70 A\n90 B\n70 C\n80 D\n90 E\n",
    "stacks-1": "((()))\n",
    "stacks-2": "5\n5 4 3 2 1\n",
    "strings-1": "OpenAI\n",
    "strings-2": "abcdef\n",
    "topological-sort-1": "5 4\n0 2\n1 2\n2 3\n1 4\n",
    "topological-sort-2": "5 2\n3 4\n1 2\n",
    "tree-traversals-1": "7\n1 2 # 3 # 4 #\n",
    "tree-traversals-2": "5\n1 2 3 4 5\n",
    "tries-1": "3 4\ncar\ncat\ndog\nca\nc\nd\ndo\n",
    "tries-2": "6\nINSERT alpha\nSEARCH alpha\nSEARCH alp\nPREFIX alp\nINSERT alpine\nPREFIX alpin\n",
    "two-pointers-1": "5 100\n1 2 3 4 5\n",
    "two-pointers-2": "6 5\n1 2 3 4 6 7\n",
    "union-find-1": "4 5\nUNION 0 1\nUNION 2 3\nSAME 0 3\nUNION 1 2\nSAME 0 3\n",
    "union-find-2": "5 4\n0 1\n1 2\n3 4\n2 0\n",
}


def load_oracle():
    spec = importlib.util.spec_from_file_location("dsa_public_sample_oracle", ROOT / "scripts/verify_dsa_judge_samples.py")
    if spec is None or spec.loader is None:
        raise RuntimeError("Unable to load independent judge reference oracle")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def hx(value: str) -> str:
    return "CONVERT(0x" + value.encode("utf-8").hex() + " USING utf8mb4)"


def main() -> None:
    oracle = load_oracle()
    source = json.loads((DSA / "judge-candidates.json").read_text(encoding="utf-8"))
    boundaries = json.loads((DSA / "judge-boundary-cases.json").read_text(encoding="utf-8"))
    stresses = json.loads((DSA / "judge-stress-cases.json").read_text(encoding="utf-8"))
    edges = json.loads((DSA / "judge-edge-cases.json").read_text(encoding="utf-8"))
    candidates = {item["slug"]: item for item in source["candidates"]}
    if set(INPUTS) != set(candidates):
        missing = sorted(set(candidates) - set(INPUTS))
        extra = sorted(set(INPUTS) - set(candidates))
        raise SystemExit(f"V26 input map mismatch; missing={missing}; extra={extra}")
    occupied = {slug: {candidates[slug]["sample"]["stdin"]} for slug in candidates}
    for suite in (boundaries, stresses, edges):
        for item in suite["cases"]:
            occupied[item["slug"]].add(item["stdin"])

    rows = []
    for slug in sorted(INPUTS):
        stdin = INPUTS[slug]
        if stdin in occupied[slug]:
            raise SystemExit(f"{slug}: V26 public sample duplicates an existing case")
        expected = oracle.run(slug, stdin)
        if not isinstance(expected, str):
            raise SystemExit(f"{slug}: oracle returned non-text output")
        rows.append({
            "slug": slug,
            "title": f"Additional public sample — {slug}",
            "stdin": stdin,
            "expectedStdout": expected,
            "hidden": False,
            "sortOrder": 4,
            "status": "DRAFT",
            "reviewRequired": True,
            "expectedSha256": hashlib.sha256(expected.encode("utf-8")).hexdigest(),
        })

    manifest = {
        "schemaVersion": 1,
        "status": "DRAFT",
        "reviewRequired": True,
        "caseCount": len(rows),
        "hidden": False,
        "note": "Second visible sample candidates from independent Python reference oracles; all require administrator review.",
        "cases": rows,
    }
    MANIFEST.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    sql = [
        "-- V26 adds a second visible-sample candidate for each executable DSA exercise.",
        "-- All rows stay DRAFT and require administrator review; no learner can see them yet.",
        "-- Insert only for DRAFT exercises and DRAFT judge configs; respect the 50-case cap.",
    ]
    for row in rows:
        slug = row["slug"]
        sql.append(
            "INSERT INTO dsa_exercise_test_cases (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status) "
            f"SELECT e.id,{hx(row['title'])},{hx(row['stdin'])},{hx(row['expectedStdout'])},FALSE,4,'DRAFT' "
            "FROM dsa_exercises e "
            f"WHERE e.slug={hx(slug)} AND e.status='DRAFT' "
            "AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT') "
            "AND (SELECT COUNT(*) FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id) < 50 "
            f"AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases t WHERE t.exercise_id=e.id AND t.title={hx(row['title'])});"
        )
    MIGRATION.write_text("\n".join(sql) + "\n", encoding="utf-8")
    print(f"V26 public sample suite generated: {len(rows)} additional visible DRAFT cases")


if __name__ == "__main__":
    main()
