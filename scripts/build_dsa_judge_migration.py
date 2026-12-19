#!/usr/bin/env python3
"""Build the additive V16 migration from the DRAFT judge-candidate fixtures."""
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "content/dsa/judge-candidates.json"
SUITE = ROOT / "content/dsa/judge-boundary-cases.json"
OUT = ROOT / "backend/src/main/resources/db/migration/V16__add_dsa_judge_boundary_cases.sql"

def sql_text(value: str) -> str:
    if value == "":
        return "''"
    return "CONVERT(0x" + value.encode("utf-8").hex() + " USING utf8mb4)"

def main() -> None:
    manifest=json.loads(MANIFEST.read_text(encoding="utf-8"))
    suite=json.loads(SUITE.read_text(encoding="utf-8"))
    candidates={x["slug"]:x for x in manifest["candidates"]}
    cases={x["slug"]:x for x in suite["cases"]}
    if len(candidates)!=70 or set(candidates)!=set(cases):
        raise SystemExit("Expected exactly 70 candidate/case pairs")
    if manifest.get("status")!="DRAFT" or suite.get("status")!="DRAFT":
        raise SystemExit("Source candidate data and new testcase fixtures must remain DRAFT")

    back=candidates["backtracking-1"]
    back_problem=(
        "Given a multiset of integers, produce every distinct subset exactly once. "
        "Sort values within each subset and order subset lines lexicographically by their value sequences. "
        "Print a single hyphen (-) for the empty subset.\n\n"
        "Input format: n followed by n integers.\n"
        "Output format: one canonical subset per line; '-' represents the empty subset."
    )
    back_solution=(
        "Sort the values and compress equal values into value/count pairs. Recursively choose a count "
        "from zero through the available frequency for each distinct value. This visits every distinct "
        "multiset subset once. Emit the selected values in ascending order; emit '-' for the empty subset. "
        "The output is canonical and deterministic. With n <= 12, exponential output is expected. "
        "Time is O(2^n * n) as a simple upper bound including output construction; recursion/path space is O(n)."
    )
    lines=[
        "-- V16 adds one independently authored boundary/edge candidate per executable DSA exercise.",
        "-- All added cases remain hidden DRAFT data and require manual administrator review.",
        "-- This migration also repairs two draft contract/sample inconsistencies without approving them.",
        "",
        "UPDATE dsa_exercises",
        f"SET problem_statement={sql_text(back_problem)},",
        f"    sample_output_description={sql_text(back['outputContract'])},",
        f"    solution_markdown={sql_text(back_solution)}",
        f"WHERE slug={sql_text('backtracking-1')} AND status='DRAFT';",
        "",
        "UPDATE dsa_exercise_judge_configs c",
        "JOIN dsa_exercises e ON e.id=c.exercise_id",
        f"SET c.output_contract={sql_text(back['outputContract'])}",
        f"WHERE e.slug={sql_text('backtracking-1')} AND e.status='DRAFT' AND c.status='DRAFT';",
        "",
        "UPDATE dsa_exercise_test_cases t",
        "JOIN dsa_exercises e ON e.id=t.exercise_id",
        f"SET t.expected_stdout={sql_text(back['sample']['expectedStdout'])}",
        f"WHERE e.slug={sql_text('backtracking-1')} AND e.status='DRAFT'",
        f"  AND t.title={sql_text(back['sample']['title'])} AND t.status='DRAFT' AND t.is_hidden=FALSE;",
        "",
        "UPDATE dsa_exercises",
        f"SET title={sql_text('Check the distinct-edge-weight condition for MST uniqueness')},",
        f"    problem_statement={sql_text('For a connected undirected graph, determine whether every edge has a distinct weight. Pairwise-distinct edge weights are sufficient for an MST to be unique. Repeated weights do not prove that the MST is non-unique; this exercise reports only whether the sufficient condition holds.\\n\\nInput: n m followed by m undirected weighted edges u v w.\\nOutput: DISTINCT_WEIGHTS if every edge weight is pairwise distinct, otherwise REPEATED_WEIGHTS.')}",
        f"WHERE slug={sql_text('minimum-spanning-trees-2')} AND status='DRAFT';",
        "",
        "-- Additional DRAFT cases. Hidden data is never returned by learner-facing endpoints.",
    ]
    for slug in sorted(cases):
        c=cases[slug]
        if c.get("hidden") is not True or c.get("status")!="DRAFT" or c.get("reviewRequired") is not True:
            raise SystemExit(f"Unsafe testcase publication state for {slug}")
        lines += [
            "INSERT INTO dsa_exercise_test_cases",
            "  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)",
            "SELECT e.id,",
            f"  {sql_text(c['title'])},",
            f"  {sql_text(c['stdin'])},",
            f"  {sql_text(c['expectedStdout'])},",
            "  TRUE,1,'DRAFT'",
            "FROM dsa_exercises e",
            f"WHERE e.slug={sql_text(slug)} AND e.status='DRAFT'",
            "  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')",
            "  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50",
            f"  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title={sql_text(c['title'])});",
            "",
        ]
    OUT.write_text("\n".join(lines),encoding="utf-8",newline="\n")
    print(f"Generated {OUT.relative_to(ROOT)} with {len(cases)} hidden DRAFT boundary cases")

if __name__=="__main__":main()
