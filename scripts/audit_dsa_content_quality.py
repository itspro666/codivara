#!/usr/bin/env python3
"""Structural editorial-quality gates for the DSA learning drafts.

This is a completeness audit, not a substitute for expert/source review.
All records remain DRAFT regardless of the audit result.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DSA = ROOT / "content/dsa"
INVENTORY = json.loads((DSA / "inventory.json").read_text(encoding="utf-8"))
checks = 0

def check(condition: bool, message: str) -> None:
    global checks
    if not condition:
        raise SystemExit(f"FAIL: {message}")
    checks += 1

def read_group(name: str) -> list[tuple[Path, str]]:
    return [(p, p.read_text(encoding="utf-8")) for p in sorted((DSA / name).glob("*.md"))]

lessons = read_group("lessons")
exercises = read_group("exercises")
interviews = read_group("interviews")

check(len(lessons) == 36, "all 36 DSA lesson drafts exist")
check(len(exercises) == 72, "all 72 DSA exercise drafts exist")
check(len(interviews) == 36, "all 36 DSA interview prompts exist")
check(INVENTORY.get("lessonDraftCount") == 36 and INVENTORY.get("publishedLessonCount") == 0,
      "inventory accurately records draft-only lessons")

for path, body in lessons:
    slug = path.stem
    check("status: DRAFT" in body[:250], f"{slug}: lesson remains DRAFT")
    check("Primary source candidate:" in body, f"{slug}: source candidate is recorded")
    check("Section to verify:" in body, f"{slug}: exact source section remains explicit for review")
    check(len(body) >= 1000, f"{slug}: lesson has substantive explanatory content")
    check("## " in body and len(re.findall(r"(?m)^## ", body)) >= 4,
          f"{slug}: lesson has multiple structured teaching sections")
    check(any(term in body.lower() for term in ("complexity", "invariant", "trade-off", "edge case", "boundary", "operations", "practice")),
          f"{slug}: lesson addresses reasoning or limitations")

candidate_count = 0
for path, body in exercises:
    slug = path.stem
    check("status: DRAFT" in body[:300], f"{slug}: exercise remains DRAFT")
    check("## Constraints" in body, f"{slug}: constraints are stated")
    check("## Hints" in body, f"{slug}: hints are present")
    check("## Guided solution (DRAFT)" in body, f"{slug}: solution outline remains clearly draft")
    check(len(body) >= 500, f"{slug}: exercise has a substantive statement/solution")
    if "machine_io_candidate: true" in body:
        candidate_count += 1
        for heading in ("## Input format", "## Output format", "## Sample input", "## Expected sample output", "## Editorial checks before publication"):
            check(heading in body, f"{slug}: executable candidate includes {heading}")
        check("independent public and hidden testcases" in body,
              f"{slug}: publication checklist requires independent test coverage")
    else:
        check("algorithm-analysis" in slug, f"{slug}: only intended explanation-only exercises are excluded")
check(candidate_count == 70, "exactly 70 exercises remain executable candidates")

for path, body in interviews:
    slug = path.stem
    check("status: DRAFT" in body[:250], f"{slug}: interview prompt remains DRAFT")
    check(len(body) >= 1100, f"{slug}: interview guide has substantive depth")
    for heading in ("## Short answer", "## Detailed discussion", "## Follow-up prompts"):
        check(heading in body, f"{slug}: interview guide includes {heading}")
    check("**Common mistake:**" in body or "Trade-offs and limits:" in body,
          f"{slug}: interview guide identifies a limitation or misconception")
    check(any(term in body.lower() for term in ("complexity", "invariant", "o(n)", "o(1)", "trade-off", "tradeoffs", "amortized", "assumption", "code unit", "unicode", "sorting", "array")),
          f"{slug}: interview guide includes reasoning/assumptions")

# V15 mirrors the expanded interview guides into the existing DRAFT database records.
v15 = (ROOT / "backend/src/main/resources/db/migration/V15__expand_dsa_interview_guides.sql").read_text(encoding="utf-8")
check(v15.count("UPDATE dsa_interview_questions q JOIN dsa_topics t") == 12,
      "V15 updates exactly the 12 previously short interview guides")
check(v15.count("q.status='DRAFT' AND q.editorial_status='DRAFT'") == 12,
      "V15 only updates records that remain DRAFT")
for slug in ("algorithm-analysis", "arrays", "binary-search", "hash-tables", "linked-lists",
             "queues-and-deques", "recursion", "sliding-window", "sorting-fundamentals",
             "stacks", "strings", "two-pointers"):
    check("0x" + slug.encode("utf-8").hex() in v15, f"V15 includes {slug}")
for forbidden in ("'PUBLISHED'", "'APPROVED'", "DROP TABLE", "TRUNCATE TABLE", "DELETE FROM"):
    check(forbidden not in v15, f"V15 does not publish, approve, or destructively alter data ({forbidden})")

# V23 adds a deeper worked-reasoning workshop to the 12 original foundational lessons.
v23_manifest = json.loads((DSA / "lesson-quality-expansion-v23.json").read_text(encoding="utf-8"))
v23_sql = (ROOT / "backend/src/main/resources/db/migration/V23__deepen_dsa_foundation_lessons.sql").read_text(encoding="utf-8")
v23_slugs = {"algorithm-analysis", "arrays", "binary-search", "hash-tables", "linked-lists", "queues-and-deques", "recursion", "sliding-window", "sorting-fundamentals", "stacks", "strings", "two-pointers"}
check(v23_manifest.get("status") == "DRAFT" and v23_manifest.get("reviewRequired") is True, "V23 manifest remains DRAFT/review-gated")
check(v23_manifest.get("lessonCount") == 12 and {item.get("slug") for item in v23_manifest.get("lessons", [])} == v23_slugs, "V23 covers exactly the 12 original foundational lesson drafts")
check(v23_sql.count("UPDATE dsa_lessons l JOIN dsa_topics t") == 12, "V23 updates exactly 12 existing lesson rows")
check(v23_sql.count("l.status='DRAFT' AND l.editorial_status='DRAFT' AND l.source_review_status='PENDING'") == 12, "V23 only updates lessons that remain unpublished and pending source review")
manifest_rows = {item["slug"]: item for item in v23_manifest["lessons"]}
for slug in v23_slugs:
    body = (DSA / "lessons" / f"{slug}.md").read_text(encoding="utf-8")
    check("## Advanced reasoning workshop (V23)" in body, f"{slug}: V23 reasoning workshop is present")
    check(len(body) >= 1900, f"{slug}: foundational lesson has the extended depth target")
    check(manifest_rows[slug]["contentSha256"] == __import__("hashlib").sha256(body.encode("utf-8")).hexdigest(), f"{slug}: V23 manifest content digest matches Markdown")
    check("0x" + body.encode("utf-8").hex() + " USING utf8mb4)" in v23_sql, f"V23 migration embeds the exact {slug} Markdown body")
for forbidden in ("'PUBLISHED'", "'APPROVED'", "DROP TABLE", "TRUNCATE TABLE", "DELETE FROM"):
    check(forbidden not in v23_sql, f"V23 does not publish, approve or destructively alter data ({forbidden})")

# V24 adds topic-specific reasoning workshops to the second batch of 12 lesson drafts.
v24_manifest = json.loads((DSA / "lesson-quality-expansion-v24.json").read_text(encoding="utf-8"))
v24_sql = (ROOT / "backend/src/main/resources/db/migration/V24__deepen_dsa_intermediate_lessons.sql").read_text(encoding="utf-8")
v24_slugs = {"backtracking", "binary-search-trees", "binary-trees", "bit-manipulation", "breadth-first-search", "counting-radix-sort", "depth-first-search", "dynamic-programming", "frequency-counting", "graph-representations", "greedy", "heaps-and-priority-queues"}
check(v24_manifest.get("status") == "DRAFT" and v24_manifest.get("reviewRequired") is True, "V24 manifest remains DRAFT/review-gated")
check(v24_manifest.get("lessonCount") == 12 and {item.get("slug") for item in v24_manifest.get("lessons", [])} == v24_slugs, "V24 covers exactly the second batch of 12 lesson drafts")
check(v24_sql.count("UPDATE dsa_lessons l JOIN dsa_topics t") == 12, "V24 updates exactly 12 existing lesson rows")
check(v24_sql.count("l.status='DRAFT' AND l.editorial_status='DRAFT' AND l.source_review_status='PENDING'") == 12, "V24 only updates lessons that remain unpublished and pending source review")
v24_rows = {item["slug"]: item for item in v24_manifest["lessons"]}
for slug in v24_slugs:
    body = (DSA / "lessons" / f"{slug}.md").read_text(encoding="utf-8")
    section = body.split("## Advanced reasoning workshop (V24)", 1)[-1] if "## Advanced reasoning workshop (V24)" in body else ""
    check("## Advanced reasoning workshop (V24)" in body, f"{slug}: V24 reasoning workshop is present")
    check(len(section.strip()) >= 1300, f"{slug}: V24 workshop meets the topic-depth target")
    check(v24_rows[slug]["contentSha256"] == __import__("hashlib").sha256(body.encode("utf-8")).hexdigest(), f"{slug}: V24 manifest content digest matches Markdown")
    check("0x" + body.encode("utf-8").hex() + " USING utf8mb4)" in v24_sql, f"V24 migration embeds the exact {slug} Markdown body")
for forbidden in ("'PUBLISHED'", "'APPROVED'", "DROP TABLE", "TRUNCATE TABLE", "DELETE FROM"):
    check(forbidden not in v24_sql, f"V24 does not publish, approve or destructively alter data ({forbidden})")

# V25 adds topic-specific reasoning workshops to the final batch of 12 lesson drafts.
v25_manifest = json.loads((DSA / "lesson-quality-expansion-v25.json").read_text(encoding="utf-8"))
v25_sql = (ROOT / "backend/src/main/resources/db/migration/V25__deepen_dsa_advanced_lessons.sql").read_text(encoding="utf-8")
v25_slugs = {"linear-search", "merge-sort", "minimum-spanning-trees", "monotonic-stack", "prefix-sums", "problem-solving-patterns", "quicksort", "shortest-paths", "topological-sort", "tree-traversals", "tries", "union-find"}
check(v25_manifest.get("status") == "DRAFT" and v25_manifest.get("reviewRequired") is True, "V25 manifest remains DRAFT/review-gated")
check(v25_manifest.get("lessonCount") == 12 and {item.get("slug") for item in v25_manifest.get("lessons", [])} == v25_slugs, "V25 covers exactly the final batch of 12 lesson drafts")
check(v25_sql.count("UPDATE dsa_lessons l JOIN dsa_topics t") == 12, "V25 updates exactly 12 existing lesson rows")
check(v25_sql.count("l.status='DRAFT' AND l.editorial_status='DRAFT' AND l.source_review_status='PENDING'") == 12, "V25 only updates lessons that remain unpublished and pending source review")
v25_rows = {item["slug"]: item for item in v25_manifest["lessons"]}
for slug in v25_slugs:
    body = (DSA / "lessons" / f"{slug}.md").read_text(encoding="utf-8")
    section = body.split("## Advanced reasoning workshop (V25)", 1)[-1] if "## Advanced reasoning workshop (V25)" in body else ""
    check("## Advanced reasoning workshop (V25)" in body, f"{slug}: V25 reasoning workshop is present")
    check(len(section.strip()) >= 1300, f"{slug}: V25 workshop meets the topic-depth target")
    check(v25_rows[slug]["contentSha256"] == __import__("hashlib").sha256(body.encode("utf-8")).hexdigest(), f"{slug}: V25 manifest content digest matches Markdown")
    check("0x" + body.encode("utf-8").hex() + " USING utf8mb4)" in v25_sql, f"V25 migration embeds the exact {slug} Markdown body")
for forbidden in ("'PUBLISHED'", "'APPROVED'", "DROP TABLE", "TRUNCATE TABLE", "DELETE FROM"):
    check(forbidden not in v25_sql, f"V25 does not publish, approve or destructively alter data ({forbidden})")

print(f"DSA content quality structure: {checks} checks passed, 0 failed")
print("Coverage: 36 lessons (all 36 now have V23/V24/V25 reasoning expansions), 72 exercises (70 machine-I/O candidates; 2 explanation-only), 36 expanded interview guides.")
print("This is a structural/editorial completeness audit only; sources and every technical claim still require human review. All records remain DRAFT.")
