#!/usr/bin/env python3
"""Validate additive DSA judge and implementation migrations remain unpublished."""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "content/dsa/judge-candidates.json"
SUITE = ROOT / "content/dsa/judge-boundary-cases.json"
IMPL_MANIFEST = ROOT / "content/dsa/implementation-expansion.json"
V16 = ROOT / "backend/src/main/resources/db/migration/V16__add_dsa_judge_boundary_cases.sql"
V17 = ROOT / "backend/src/main/resources/db/migration/V17__expand_dsa_language_implementations.sql"
IMPL_MANIFEST_V18 = ROOT / "content/dsa/implementation-expansion-v18.json"
V18 = ROOT / "backend/src/main/resources/db/migration/V18__expand_dsa_language_implementations_batch_2.sql"
IMPL_MANIFEST_V22 = ROOT / "content/dsa/implementation-expansion-v22.json"
V22 = ROOT / "backend/src/main/resources/db/migration/V22__expand_dsa_language_implementations_batch_3.sql"
V19 = ROOT / "backend/src/main/resources/db/migration/V19__clarify_binary_tree_input_contracts.sql"
STRESS_SUITE = ROOT / "content/dsa/judge-stress-cases.json"
V20 = ROOT / "backend/src/main/resources/db/migration/V20__add_dsa_judge_stress_cases.sql"
EDGE_SUITE = ROOT / "content/dsa/judge-edge-cases.json"
CONTRACT_CLARIFICATIONS = ROOT / "content/dsa/judge-contract-clarifications.json"
V21 = ROOT / "backend/src/main/resources/db/migration/V21__add_dsa_judge_edge_cases.sql"
checks = 0


def check(ok: bool, message: str) -> None:
    global checks
    if not ok:
        raise SystemExit(f"FAIL: {message}")
    checks += 1


def hex_text(value: str) -> str:
    return "''" if value == "" else "0x" + value.encode("utf-8").hex()


def forbid_release_mutations(sql: str, label: str) -> None:
    for token in ("'APPROVED'", "'READY'", "'PUBLISHED'", "DROP TABLE", "TRUNCATE TABLE", "DELETE FROM"):
        check(token not in sql, f"{label} contains no {token}")


manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
suite = json.loads(SUITE.read_text(encoding="utf-8"))
candidates = {item["slug"]: item for item in manifest["candidates"]}
cases = {item["slug"]: item for item in suite["cases"]}
check(len(candidates) == 70, "judge manifest contains 70 executable candidates")
check(len(cases) == 70 and set(cases) == set(candidates), "boundary suite maps exactly to all executable candidates")
check(manifest.get("status") == suite.get("status") == "DRAFT", "candidate and testcase source manifests remain DRAFT")
for slug, case in cases.items():
    check(case.get("status") == "DRAFT" and case.get("hidden") is True and case.get("reviewRequired") is True, f"{slug} boundary testcase is hidden DRAFT and review-gated")

v16 = V16.read_text(encoding="utf-8")
check(v16.count("INSERT INTO dsa_exercise_test_cases") == 70, "V16 inserts exactly 70 boundary testcases")
check(v16.count("TRUE,1,'DRAFT'") == 70, "V16 marks every new boundary testcase hidden and DRAFT")
for slug in sorted(candidates):
    check(hex_text(slug) in v16, f"V16 contains candidate slug {slug}")
for title in ("every distinct subset exactly once", "Pairwise-distinct edge weights are sufficient"):
    check(title.lower() in v16.lower() or title.encode("utf-8").hex() in v16, f"V16 documents the {title} draft corrections")
check("CONVERT(0x USING utf8mb4)" not in v16, "V16 encodes empty strings as valid SQL literals")
forbid_release_mutations(v16, "V16")
check("AND e.status='DRAFT'" in v16, "V16 only mutates DRAFT exercise rows")
check("AND c.status='DRAFT'" in v16, "V16 only mutates DRAFT judge configurations")
check("AND t.status='DRAFT'" in v16, "V16 only mutates DRAFT sample cases")
check("< 50" in v16, "V16 respects the per-exercise testcase cap")
check("NOT EXISTS" in v16, "V16 testcase inserts are idempotent")

impl_manifest = json.loads(IMPL_MANIFEST.read_text(encoding="utf-8"))
check(impl_manifest.get("status") == "DRAFT" and impl_manifest.get("reviewRequired") is True, "implementation expansion manifest is draft-only and review-gated")
check(impl_manifest.get("topicCount") == 6 and len(impl_manifest.get("topics", [])) == 6, "implementation expansion covers six additional DSA topics")
check(impl_manifest.get("implementationCount") == 24, "implementation expansion contains 24 language examples")
for topic in impl_manifest["topics"]:
    check(topic.get("status") == "DRAFT", f"{topic['slug']} implementation topic remains DRAFT")
    check(set(topic.get("languages", [])) == {"python", "java", "cpp", "javascript"}, f"{topic['slug']} has all four planned language examples")

v17 = V17.read_text(encoding="utf-8")
check(v17.count("INSERT INTO dsa_implementations") == 24, "V17 inserts exactly 24 implementations")
check(v17.count(hex_text("DRAFT")) == 24, "V17 keeps all added implementations DRAFT")
check(v17.count(hex_text("PENDING")) == 24, "V17 leaves verification pending until CI toolchains run")
forbid_release_mutations(v17, "V17")
check(v17.count("NOT EXISTS (SELECT 1 FROM dsa_implementations") == 24, "V17 inserts are idempotent and never overwrite existing examples")
for topic in ("two-pointers", "sliding-window", "prefix-sums", "hash-tables", "breadth-first-search", "depth-first-search"):
    check(hex_text(topic) in v17, f"V17 references topic {topic}")

# Validate the second implementation expansion is also additive and draft-only.
impl_manifest_v18 = json.loads(IMPL_MANIFEST_V18.read_text(encoding="utf-8"))
check(impl_manifest_v18.get("status") == "DRAFT" and impl_manifest_v18.get("reviewRequired") is True, "V18 implementation manifest is draft-only and review-gated")
check(impl_manifest_v18.get("topicCount") == 6 and impl_manifest_v18.get("implementationCount") == 24, "V18 adds six topics and 24 language examples")
for topic in impl_manifest_v18["topics"]:
    check(topic.get("status") == "DRAFT", f"V18 {topic['slug']} remains DRAFT")
    check(set(topic.get("languages", [])) == {"python", "java", "cpp", "javascript"}, f"V18 {topic['slug']} has all four languages")

v18 = V18.read_text(encoding="utf-8")
check(v18.count("INSERT INTO dsa_implementations") == 24, "V18 inserts exactly 24 additional implementations")
check(v18.count(hex_text("DRAFT")) == 24, "V18 keeps all added implementations DRAFT")
check(v18.count(hex_text("PENDING")) == 24, "V18 leaves verification pending until CI toolchains run")
forbid_release_mutations(v18, "V18")
check(v18.count("NOT EXISTS (SELECT 1 FROM dsa_implementations") == 24, "V18 is idempotent and never overwrites existing examples")
for topic in ("recursion", "merge-sort", "quicksort", "bit-manipulation", "dynamic-programming", "heaps-and-priority-queues"):
    check(hex_text(topic) in v18, f"V18 references topic {topic}")

# Validate V22 adds implementations for the 18 remaining DSA topics.
impl_manifest_v22 = json.loads(IMPL_MANIFEST_V22.read_text(encoding="utf-8"))
check(impl_manifest_v22.get("status") == "DRAFT" and impl_manifest_v22.get("reviewRequired") is True, "V22 implementation manifest remains DRAFT/review-gated")
check(impl_manifest_v22.get("topicCount") == 18 and impl_manifest_v22.get("implementationCount") == 72, "V22 adds 18 topics and 72 implementations")
for topic in impl_manifest_v22["topics"]:
    check(topic.get("status") == "DRAFT", f"V22 {topic['slug']} remains DRAFT")
    check(set(topic.get("languages", [])) == {"python", "java", "cpp", "javascript"}, f"V22 {topic['slug']} includes all four languages")
v22 = V22.read_text(encoding="utf-8")
check(v22.count("INSERT INTO dsa_implementations") == 72, "V22 inserts exactly 72 implementations")
check(v22.count(hex_text("DRAFT")) == 72, "V22 keeps all added implementations DRAFT")
check(v22.count(hex_text("PENDING")) == 72, "V22 leaves all added implementations pending verification")
check(v22.count("NOT EXISTS (SELECT 1 FROM dsa_implementations") == 72, "V22 inserts are idempotent and do not overwrite previous implementations")
forbid_release_mutations(v22, "V22")
for topic in sorted(item["slug"] for item in impl_manifest_v22["topics"]):
    check(hex_text(topic) in v22, f"V22 references topic {topic}")

# Confirm V17/V18 digests and source bytes correspond to exact source fixtures.
for language in ("python", "java", "cpp", "javascript"):
    folder = ROOT / "content/dsa/implementations" / language
    check(folder.is_dir(), f"{language} implementation source folder exists")
for migration, filenames in (
    (v17, (
        "two_pointers.py", "TwoPointersDemo.java", "two_pointers.cpp", "two_pointers.js",
        "sliding_window.py", "SlidingWindowDemo.java", "sliding_window.cpp", "sliding_window.js",
        "prefix_sums.py", "PrefixSumsDemo.java", "prefix_sums.cpp", "prefix_sums.js",
        "hash_tables.py", "HashTablesDemo.java", "hash_tables.cpp", "hash_tables.js",
        "breadth_first_search.py", "BreadthFirstSearchDemo.java", "breadth_first_search.cpp", "breadth_first_search.js",
        "depth_first_search.py", "DepthFirstSearchDemo.java", "depth_first_search.cpp", "depth_first_search.js",
    )),
    (v18, (
        "recursion_sum.py", "RecursionSumDemo.java", "recursion_sum.cpp", "recursion_sum.js",
        "merge_sort.py", "MergeSortDemo.java", "merge_sort.cpp", "merge_sort.js",
        "quick_sort.py", "QuickSortDemo.java", "quick_sort.cpp", "quick_sort.js",
        "count_set_bits.py", "CountSetBitsDemo.java", "count_set_bits.cpp", "count_set_bits.js",
        "minimum_coins.py", "MinimumCoinsDemo.java", "minimum_coins.cpp", "minimum_coins.js",
        "k_largest.py", "KLargestDemo.java", "k_largest.cpp", "k_largest.js",
    )),
):
    for filename in filenames:
        matching = list((ROOT / "content/dsa/implementations").glob(f"*/{filename}"))
        check(len(matching) == 1, f"implementation fixture {filename} exists exactly once")
        source = matching[0].read_text(encoding="utf-8")
        digest = __import__("hashlib").sha256(source.encode("utf-8")).hexdigest()
        check(hex_text(digest) in migration, f"migration digest matches {filename}")

v19 = V19.read_text(encoding="utf-8")
check(v19.count("UPDATE dsa_exercises SET problem_statement=") == 5, "V19 updates exactly five binary-tree draft exercise contracts")
check(v19.count("AND status='DRAFT'") == 5, "V19 is restricted to DRAFT exercise rows")
forbid_release_mutations(v19, "V19")
for slug in ("binary-search-trees-1", "binary-trees-1", "binary-trees-2", "tree-traversals-1", "tree-traversals-2"):
    check(hex_text(slug) in v19, f"V19 references tree exercise {slug}")
    check("including # markers" in json.loads(MANIFEST.read_text(encoding="utf-8"))["candidates"][[x["slug"] for x in json.loads(MANIFEST.read_text(encoding="utf-8"))["candidates"]].index(slug)]["inputContract"], f"{slug} manifest documents token-count serialization")

# Validate the second, distinct hidden stress/regression case for every candidate.
stress_suite = json.loads(STRESS_SUITE.read_text(encoding="utf-8"))
stress_cases = {item["slug"]: item for item in stress_suite.get("cases", [])}
check(stress_suite.get("status") == "DRAFT", "stress testcase source manifest remains DRAFT")
check(stress_suite.get("caseCount") == 70 and len(stress_cases) == 70, "stress suite contains 70 cases")
check(set(stress_cases) == set(candidates), "stress suite covers the 70 executable candidates exactly")
for slug, case in stress_cases.items():
    check(case.get("status") == "DRAFT" and case.get("hidden") is True and case.get("reviewRequired") is True, f"{slug} stress testcase is hidden DRAFT and review-gated")
    check(case.get("category") == "STRESS_OR_REGRESSION", f"{slug} is classified as stress/regression")
    check(case.get("stdin") != cases[slug].get("stdin"), f"{slug} stress input differs from its boundary input")

v20 = V20.read_text(encoding="utf-8")
check(v20.count("INSERT INTO dsa_exercise_test_cases") == 70, "V20 inserts exactly 70 stress testcases")
check(v20.count("TRUE,2,'DRAFT'") == 70, "V20 marks every stress testcase hidden and DRAFT")
check(v20.count("< 50") == 70, "V20 enforces the per-exercise 50-testcase cap")
check(v20.count("NOT EXISTS") == 70, "V20 testcase inserts are idempotent")
check(v20.count("AND e.status='DRAFT'") == 70, "V20 only inserts for DRAFT exercises")
check(v20.count("cfg.status='DRAFT'") == 70, "V20 only inserts for DRAFT judge configs")
for slug, case in stress_cases.items():
    check(hex_text(slug) in v20, f"V20 references stress candidate {slug}")
    check(hex_text(case["stdin"]) in v20, f"V20 stores stress input bytes for {slug}")
    check(hex_text(case["expectedStdout"]) in v20, f"V20 stores stress expected output for {slug}")
forbid_release_mutations(v20, "V20")

# Validate the third distinct hidden testcase and guarded contract clarifications.
edge_suite = json.loads(EDGE_SUITE.read_text(encoding="utf-8"))
edge_cases = {item["slug"]: item for item in edge_suite.get("cases", [])}
check(edge_suite.get("status") == "DRAFT", "edge testcase source manifest remains DRAFT")
check(edge_suite.get("caseCount") == 70 and len(edge_cases) == 70, "edge suite contains 70 cases")
check(set(edge_cases) == set(candidates), "edge suite covers the 70 executable candidates exactly")
for slug, case in edge_cases.items():
    check(case.get("status") == "DRAFT" and case.get("hidden") is True and case.get("reviewRequired") is True, f"{slug} edge testcase is hidden DRAFT and review-gated")
    check(case.get("category") == "EDGE_CASE" and case.get("sortOrder") == 3, f"{slug} edge testcase has correct classification/order")
    check(case.get("stdin") not in {candidates[slug]["sample"]["stdin"], cases[slug]["stdin"], stress_cases[slug]["stdin"]}, f"{slug} edge input differs from sample, boundary and stress inputs")

clarification_data = json.loads(CONTRACT_CLARIFICATIONS.read_text(encoding="utf-8"))
clarifications = clarification_data.get("clarifications", [])
check(clarification_data.get("status") == "DRAFT" and clarification_data.get("clarificationCount") == len(clarifications), "contract clarification manifest is consistent and remains DRAFT")
check(len(clarifications) == 18, "18 DSA judge contracts are clarified")
clarification_slugs = {item["slug"] for item in clarifications}
check(len(clarification_slugs) == len(clarifications) and clarification_slugs.issubset(candidates), "contract clarifications target unique executable exercises")
for item in clarifications:
    check(item.get("status") == "DRAFT" and item.get("reviewRequired") is True, f"{item['slug']} contract clarification is DRAFT and review-gated")
    check(item["inputContract"] == candidates[item["slug"]]["inputContract"], f"{item['slug']} manifest input contract matches clarification")
    check(item["outputContract"] == candidates[item["slug"]]["outputContract"], f"{item['slug']} manifest output contract matches clarification")
    check((ROOT / item["sourceFile"]).is_file(), f"{item['slug']} clarification has an existing source exercise")

v21 = V21.read_text(encoding="utf-8")
check(v21.count("INSERT INTO dsa_exercise_test_cases") == 70, "V21 inserts exactly 70 edge testcases")
check(v21.count("TRUE,3,'DRAFT'") == 70, "V21 marks every edge testcase hidden and DRAFT")
check(v21.count("< 50") == 70, "V21 enforces the per-exercise 50-testcase cap")
check(v21.count("NOT EXISTS") == 70, "V21 edge testcase inserts are idempotent")
check(v21.count("AND e.status='DRAFT'") == 89, "V21 inserts/clarifications/guarded repair only target DRAFT exercises")
check(v21.count("cfg.status='DRAFT'") == 88, "V21 inserts and contract updates only target DRAFT judge configs")
check(v21.count("UPDATE dsa_exercise_judge_configs cfg") == 18, "V21 clarifies exactly 18 judge-config contracts")
check(v21.count("AND e.status='DRAFT' AND cfg.status='DRAFT'") == 18, "V21 contract updates are restricted to DRAFT exercises and configs")
check("Draft boundary — bit-manipulation-2" in v21 or hex_text("Draft boundary — bit-manipulation-2") in v21, "V21 has an exact guarded DRAFT repair for the V16 bit-manipulation boundary testcase")
check("AND t.status='DRAFT' AND t.is_hidden=TRUE" in v21, "V21 repair cannot alter a reviewed or visible testcase")
for item in clarifications:
    check(hex_text(item["slug"]) in v21, f"V21 targets clarified contract {item['slug']}")
    check(hex_text(item["inputContract"]) in v21 and hex_text(item["outputContract"]) in v21, f"V21 stores both contract fields for {item['slug']}")
for slug, case in edge_cases.items():
    check(hex_text(slug) in v21, f"V21 references edge candidate {slug}")
    check(hex_text(case["stdin"]) in v21, f"V21 stores edge input bytes for {slug}")
    check(hex_text(case["expectedStdout"]) in v21, f"V21 stores edge expected output for {slug}")
forbid_release_mutations(v21, "V21")

# V32 adds an additional hidden regression candidate for every executable exercise.
V32_SUITE = ROOT / "content/dsa/judge-regression-cases-v32.json"
V32 = ROOT / "backend/src/main/resources/db/migration/V32__add_dsa_judge_regression_cases.sql"
v32_suite = json.loads(V32_SUITE.read_text(encoding="utf-8"))
v32_cases = {item["slug"]: item for item in v32_suite.get("cases", [])}
check(v32_suite.get("status") == "DRAFT" and v32_suite.get("hidden") is True and v32_suite.get("reviewRequired") is True,
      "V32 regression suite remains hidden DRAFT and review-gated")
check(v32_suite.get("caseCount") == 70 and len(v32_cases) == 70 and set(v32_cases) == set(candidates),
      "V32 regression suite covers exactly all 70 executable candidates")
for slug, case in v32_cases.items():
    check(case.get("status") == "DRAFT" and case.get("hidden") is True and case.get("reviewRequired") is True,
          f"{slug} V32 regression case is hidden DRAFT/review-gated")
    check(case.get("category") == "REGRESSION" and case.get("sortOrder") == 5,
          f"{slug} V32 regression case has the expected category/order")
    check(case["stdin"] not in {candidates[slug]["sample"]["stdin"], cases[slug]["stdin"],
                                stress_cases[slug]["stdin"], edge_cases[slug]["stdin"]},
          f"{slug} V32 regression input differs from prior sample/hidden suites")
v32 = V32.read_text(encoding="utf-8")
check(v32.count("INSERT INTO dsa_exercise_test_cases") == 70, "V32 inserts exactly 70 regression testcases")
check(v32.count("TRUE,5,'DRAFT'") == 70, "V32 marks every regression testcase hidden and DRAFT")
check(v32.count("< 50") == 70 and v32.count("NOT EXISTS") == 70,
      "V32 enforces testcase cap and idempotent title guard for all inserts")
check(v32.count("AND e.status='DRAFT'") == 70 and v32.count("cfg.status='DRAFT'") == 70,
      "V32 inserts only for DRAFT exercises and DRAFT judge configurations")
for slug, case in v32_cases.items():
    check(hex_text(slug) in v32, f"V32 references regression candidate {slug}")
    check(hex_text(case["stdin"]) in v32, f"V32 stores exact regression input bytes for {slug}")
    check(hex_text(case["expectedStdout"]) in v32, f"V32 stores exact regression output bytes for {slug}")
forbid_release_mutations(v32, "V32")

print(f"Codivara DSA judge migration validation: {checks} checks passed, 0 failed")
print("V16: 70 hidden DRAFT boundary cases; V17/V18: 48 DRAFT/PENDING four-language implementations; V19: five clarified DRAFT tree contracts; V20: 70 hidden DRAFT stress cases; V21: 70 hidden DRAFT edge cases plus 18 DRAFT contract clarifications; V22: 72 additional DRAFT/PENDING four-language implementations; V32: 70 additional hidden DRAFT regression cases; no approval or publication actions.")
