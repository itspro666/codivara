#!/usr/bin/env python3
"""Audit Codivara language-learning content inventory and Session 1 progress.

This is a static inventory/template audit. It does not certify factual accuracy,
independent editorial approval, trusted-runner execution, or MySQL migration success.
No environment files are read.
"""
from __future__ import annotations

import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LIBRARY = ROOT / "content/library"
EXPECTED_LANGUAGES = {
    "python", "javascript", "java", "c", "cpp", "csharp", "typescript", "php",
    "go", "rust", "kotlin", "swift", "ruby", "dart", "sql",
}
KINDS = ("reference", "tutorial", "interview")


def fail(message: str) -> None:
    raise SystemExit(f"FAIL: {message}")


def first_code_block(text: str) -> str:
    match = re.search(r"```[^\n]*\n(.*?)\n```", text, re.DOTALL)
    return match.group(1).strip() if match else ""


def main() -> None:
    manifest = json.loads((ROOT / "content/library-manifest.json").read_text(encoding="utf-8"))
    catalogue = json.loads((ROOT / "content/source-catalogue.json").read_text(encoding="utf-8"))
    python_revision = json.loads((ROOT / "content/python-track-revision-v1.json").read_text(encoding="utf-8"))
    evidence = json.loads((ROOT / "content/python-track-execution-evidence-v1.json").read_text(encoding="utf-8"))
    go_evidence = json.loads((ROOT / "content/go-track-execution-evidence-v1.json").read_text(encoding="utf-8"))
    go_v55_evidence = json.loads((ROOT / "content/go-track-execution-evidence-v55.json").read_text(encoding="utf-8"))

    language_dirs = {p.name for p in LIBRARY.iterdir() if p.is_dir()}
    if language_dirs != EXPECTED_LANGUAGES:
        fail(f"language folders differ: missing={sorted(EXPECTED_LANGUAGES-language_dirs)}, extra={sorted(language_dirs-EXPECTED_LANGUAGES)}")

    counts = Counter()
    generic_interviews = Counter()
    generic_tutorials = Counter()
    duplicate_examples = Counter()
    scaffold_records = Counter()
    source_reviewed_topics = 0
    markdown_files = list(LIBRARY.rglob("*.md"))
    if len(markdown_files) != 540:
        fail(f"expected 540 Markdown files, found {len(markdown_files)}")

    for language in sorted(EXPECTED_LANGUAGES):
        topic_dirs = sorted(p for p in (LIBRARY / language).iterdir() if p.is_dir())
        if len(topic_dirs) != 12:
            fail(f"{language}: expected 12 topic folders, found {len(topic_dirs)}")
        examples = []
        for topic_dir in topic_dirs:
            for kind in KINDS:
                path = topic_dir / f"{kind}.md"
                if not path.is_file():
                    fail(f"missing {path.relative_to(ROOT)}")
                text = path.read_text(encoding="utf-8")
                if "Status: DRAFT" not in text:
                    fail(f"non-DRAFT state in {path.relative_to(ROOT)}")
                if len(text.split()) < 90:
                    fail(f"short content record: {path.relative_to(ROOT)}")
                counts[(language, kind)] += 1
                if kind == "reference":
                    examples.append(first_code_block(text))
                    if "Before treating this example as a complete treatment" in text:
                        scaffold_records["reference"] += 1
                elif kind == "tutorial":
                    if "Identify the syntax and the values involved." in text:
                        generic_tutorials[language] += 1
                    if "Demonstrate the central contract of" in text:
                        scaffold_records["tutorial"] += 1
                elif kind == "interview":
                    if "A strong answer defines" in text:
                        generic_interviews[language] += 1
                    if "A technically strong answer distinguishes" in text and "Use the companion lab as a starting point" in text:
                        scaffold_records["interview"] += 1
        duplicate_examples[language] = len(examples) - len(set(examples))

    for kind in KINDS:
        total = sum(counts[(language, kind)] for language in EXPECTED_LANGUAGES)
        if total != 180:
            fail(f"{kind}: expected 180 records, found {total}")

    catalogue_languages = {x["slug"]: x for x in catalogue["languages"]}
    if set(catalogue_languages) != EXPECTED_LANGUAGES:
        fail("source catalogue language set differs from content folders")
    source_counts = Counter()
    for language in EXPECTED_LANGUAGES:
        for topic in catalogue_languages[language]["topics"]:
            review = topic.get("sourceReview", {})
            status = review.get("status", "MISSING")
            source_counts[status] += 1
            if status in ("SOURCE_SECTIONS_CHECKED_EDITORIAL_REVIEW_PENDING", "EXACT_OFFICIAL_SECTIONS_IDENTIFIED_AND_OPENED_EDITORIAL_REVIEW_PENDING", "PARTIAL_SOURCE_MAPPING_REVIEW_PENDING", "TOPIC_SPECIFIC_SECTION_URLS_MAPPED_EDITORIAL_REVIEW_PENDING"):
                refs = review.get("references", [])
                if not refs or any(not x.get("url") or not x.get("section") for x in refs):
                    fail(f"source metadata incomplete for {language}/{topic.get('slug')}")
                if not review.get("accessedOn"):
                    fail(f"source access date missing for {language}/{topic.get('slug')}")
    if source_counts["SOURCE_SECTIONS_CHECKED_EDITORIAL_REVIEW_PENDING"] != 84:
        fail(f"expected 84 source maps from Python/Go/TypeScript/C#/JavaScript/Java/C, found {source_counts['SOURCE_SECTIONS_CHECKED_EDITORIAL_REVIEW_PENDING']}")
    if source_counts["EXACT_OFFICIAL_SECTIONS_IDENTIFIED_AND_OPENED_EDITORIAL_REVIEW_PENDING"] != 12:
        fail(f"expected 12 SQL source maps, found {source_counts['EXACT_OFFICIAL_SECTIONS_IDENTIFIED_AND_OPENED_EDITORIAL_REVIEW_PENDING']}")
    if source_counts["PARTIAL_SOURCE_MAPPING_REVIEW_PENDING"] != 0:
        fail(f"expected 0 partial source maps, found {source_counts['PARTIAL_SOURCE_MAPPING_REVIEW_PENDING']}")
    if source_counts["EXACT_SECTION_NOT_YET_VERIFIED"] != 0:
        fail(f"expected 0 unmapped topics after V59, found {source_counts['EXACT_SECTION_NOT_YET_VERIFIED']}")
    if source_counts["TOPIC_SPECIFIC_SECTION_URLS_MAPPED_EDITORIAL_REVIEW_PENDING"] != 72:
        fail(f"expected 72 topic-specific mapped source sets in this status, found {source_counts['TOPIC_SPECIFIC_SECTION_URLS_MAPPED_EDITORIAL_REVIEW_PENDING']}")
    if source_counts["TOPIC_SPECIFIC_SECTION_URLS_MAPPED_CLAIM_REVIEW_PENDING"] != 12:
        fail(f"expected 12 Swift topic-specific maps awaiting claim review, found {source_counts['TOPIC_SPECIFIC_SECTION_URLS_MAPPED_CLAIM_REVIEW_PENDING']}")

    if python_revision.get("topicCount") != 12 or python_revision.get("contentRecordsUpdated") != 36:
        fail("Python revision manifest does not match 12 topics / 36 draft records")
    if python_revision.get("contentStatus") != "DRAFT":
        fail("Python revision manifest must remain DRAFT")
    if evidence.get("publicationEligible") is not False or evidence.get("status") != "LOCAL_EXECUTION_EVIDENCE_ONLY":
        fail("Python local execution evidence must not be treated as publication eligible")
    if len(evidence.get("results", {})) != 12:
        fail("expected 12 local Python example execution records")
    if any(item.get("executionStatus") != "PASSED_LOCAL_ONLY" or item.get("evidenceOrigin") != "LOCAL_SUBPROCESS_NOT_TRUSTED_RUNNER" for item in evidence["results"].values()):
        fail("Python evidence contains a failure or incorrectly claims trusted-runner provenance")

    if go_evidence.get("status") != "LOCAL_EXECUTION_EVIDENCE_ONLY" or go_evidence.get("publicationEligible") is not False:
        fail("Go local execution evidence must not be treated as publication eligible")
    if go_evidence.get("toolchain") != "go1.23.2 linux/amd64" or len(go_evidence.get("results", {})) != 12:
        fail("expected 12 Go local execution records on the pinned Go 1.23.2 environment")
    for slug, item in go_evidence["results"].items():
        if item.get("executionStatus") != "PASSED_LOCAL_ONLY" or item.get("evidenceOrigin") != "LOCAL_EXECUTION_NOT_TRUSTED_RUNNER":
            fail(f"Go local evidence failed or has incorrect provenance for {slug}")
        for relative, expected_hash in item.get("files", {}).items():
            sample = ROOT / "content/examples/go" / slug / relative
            if not sample.is_file():
                fail(f"Go example file missing: {sample.relative_to(ROOT)}")
            actual_hash = __import__("hashlib").sha256(sample.read_bytes()).hexdigest()
            if actual_hash != expected_hash:
                fail(f"Go example hash mismatch: {sample.relative_to(ROOT)}")
        ref = (LIBRARY / "go" / slug / "reference.md").read_text(encoding="utf-8")
        if "PASSED_LOCAL_ONLY_GO_1_23_2" not in ref or "PENDING_TRUSTED_RUNNER_GO_1_27" not in ref:
            fail(f"Go reference does not preserve local-only/trusted-runner distinction: {slug}")

    if go_v55_evidence.get("publicationEligible") is not False or len(go_v55_evidence.get("results", {})) != 12:
        fail("Go V55 rerun evidence must contain 12 local-only results and remain publication-ineligible")
    if any(x.get("status") != "PASS_LOCAL_ONLY" for x in go_v55_evidence["results"].values()):
        fail("Go V55 local rerun evidence contains a failed example")
    if manifest.get("language_count") != 15 or manifest.get("topic_count") != 180 or manifest.get("content_records") != 540:
        fail("library manifest inventory mismatch")
    if manifest.get("source_records") != 630:
        fail("manifest should include the 54 additional Python source rows expected from V37")
    if manifest.get("all_records_status") != "DRAFT":
        fail("global learning library state must remain DRAFT")
    if "all 180 topics" not in manifest.get("source_review_status", "") or "claim-to-source" not in manifest.get("source_review_status", "") or "remain pending" not in manifest.get("source_review_status", ""):
        fail("library manifest source-review summary is stale")
    csharp_revision = json.loads((ROOT / "content/csharp-track-revision-v1.json").read_text(encoding="utf-8"))
    if csharp_revision.get("topicCount") != 12 or csharp_revision.get("contentRecordsAuthored") != 36:
        fail("C# revision manifest does not match 12 topics / 36 draft records")
    if csharp_revision.get("contentStatus") != "DRAFT" or csharp_revision.get("publicationStatus") != "NOT_PUBLISHED":
        fail("C# revision manifest must remain draft-only")
    js_revision = json.loads((ROOT / "content/javascript-track-revision-v1.json").read_text(encoding="utf-8"))
    js_evidence = json.loads((ROOT / "content/javascript-track-execution-evidence-v1.json").read_text(encoding="utf-8"))
    if js_revision.get("topicCount") != 12 or js_revision.get("contentRecordsAuthored") != 36:
        fail("JavaScript revision manifest does not match 12 topics / 36 draft records")
    if js_revision.get("contentStatus") != "DRAFT" or js_revision.get("publicationStatus") != "NOT_PUBLISHED":
        fail("JavaScript revision manifest must remain draft-only")
    if js_evidence.get("publicationEligible") is not False or len(js_evidence.get("results", {})) != 12:
        fail("JavaScript local execution evidence must not be treated as publication eligible")
    if js_evidence.get("passedLocalNode") != 11 or js_evidence.get("passedLocalMockedDomOnly") != 1:
        fail("JavaScript execution evidence classification is inconsistent")

    print("Codivara Session 1 — Learning Content static audit")
    print(f"Languages: {len(EXPECTED_LANGUAGES)}; topics: 180; content records: {len(markdown_files)}")
    print("Content types: 180 Reference + 180 Tutorial + 180 Interview")
    print("Publication state: 540/540 DRAFT; 0 published")
    java_revision = json.loads((ROOT / "content/java-track-revision-v1.json").read_text(encoding="utf-8"))
    java_evidence = json.loads((ROOT / "content/java-track-execution-evidence-v1.json").read_text(encoding="utf-8"))
    if java_revision.get("topicCount") != 12 or java_revision.get("contentRecordsAuthored") != 36 or java_revision.get("contentStatus") != "DRAFT" or java_revision.get("publicationStatus") != "NOT_PUBLISHED":
        fail("Java revision manifest must remain 12-topic / 36-record DRAFT-only")
    if java_evidence.get("publicationEligible") is not False or java_evidence.get("passedLocalExamples") != 12 or len(java_evidence.get("results", {})) != 12:
        fail("Java local evidence must show 12 local passes and remain ineligible for publication")
    print("Topic-level source candidates: 180/180 topics mapped; independent source/claim review and edition reconciliation remain pending")
    print("Python: 36 topic-specific draft records; 12 local sample executions passed; trusted-runner 0/12")
    go_revision = json.loads((ROOT / "content/go-tutorial-interview-revision-v1.json").read_text(encoding="utf-8"))
    if go_revision.get("topicsRevised") != 12 or go_revision.get("contentRecordsRevised") != 24 or go_revision.get("publicationStatus") != "DRAFT":
        fail("Go V55 tutorial/interview revision must remain 12-topic / 24-record DRAFT-only")
    print("Go: 12 reference examples re-executed locally on Go 1.23.2; 12/12 passed; 12 tutorials + 12 interview guides now topic-specific DRAFTs; trusted-runner and editorial gates remain pending")
    print(f"Other tracks: legacy generic interview template marker={sum(generic_interviews.values())}/168")
    print(f"Other tracks: legacy generic tutorial step marker={sum(generic_tutorials.values())}/168")
    print(f"Non-Python topic-specific authoring scaffolds still present: reference={scaffold_records['reference']}/168; tutorial={scaffold_records['tutorial']}/168; interview={scaffold_records['interview']}/168")
    print(f"Repeated reference-example assignments across tracks: {sum(duplicate_examples.values())}/168 non-Python topics")
    print("C#: 36 topic-specific DRAFT records; 31 exact official source sections; not compiled/executed (no .NET SDK).")
    print("JavaScript: 36 topic-specific DRAFT records; 30 exact source sections; 11/12 Node 22.16.0 local runs + 1/12 mocked-DOM contract run; trusted browser/runner gates pending.")
    print("Java: 36 topic-specific DRAFT records; 30 exact Java SE 21 source sections; 12/12 local OpenJDK 21 compile/run passes; trusted-runner gate pending.")
    sql_revision = json.loads((ROOT / "content/sql-track-revision-v2.json").read_text(encoding="utf-8"))
    if sql_revision.get("topicCount") != 12 or sql_revision.get("substantiveTopicDrafts") != 12 or sql_revision.get("contentRecordsAuthored") != 30:
        fail("SQL revision manifest must report 12 substantive topics and 30 records authored in V42")
    if sql_revision.get("contentStatus") != "DRAFT" or sql_revision.get("publicationStatus") != "NOT_PUBLISHED" or sql_revision.get("editorialReviewStatus") != "PENDING_INDEPENDENT_REVIEW":
        fail("SQL content must remain draft-only and independently unreviewed")
    if sql_revision.get("migrationEvidence", {}).get("statementCount") != 73 or sql_revision.get("migrationEvidence", {}).get("publicationEligible") is not False:
        fail("SQL V42 static migration evidence is inconsistent or overstated")
    print("SQL: 12/12 substantive MySQL 8.4 topic draft sets; 36 DRAFT records; V42 72 UPDATE statements statically checked; MySQL execution and trusted-runner verification pending.")
    print("MySQL/Flyway execution: NOT TESTED by this static audit")
    print("Independent editorial review: PENDING for all 540 records")
    print("NOTE: static audit only; it does not certify lesson correctness or publication readiness.")


if __name__ == "__main__":
    main()
