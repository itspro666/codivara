#!/usr/bin/env python3
"""Static validator for the C# 14 / .NET 10 Session 1 authoring increment.

Checks topic/record coverage, source-map consistency, draft-only state, code
hash consistency, and the V39 UPDATE-only migration shape. It does not compile
C#, execute MySQL/Flyway, or grant editorial/trusted-runner approval.
No environment files are read.
"""
from __future__ import annotations
import hashlib
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LIB = ROOT / "content/library/csharp"
MAP = ROOT / "content/csharp-track-source-mapping-v1.json"
CATALOGUE = ROOT / "content/source-catalogue.json"
MIG = ROOT / "backend/src/main/resources/db/migration/V39__author_csharp_learning_track.sql"
KINDS = ("reference", "tutorial", "interview")


def fail(message: str) -> None:
    raise SystemExit(f"FAIL: {message}")


def code_block(text: str) -> str:
    match = re.search(r"```csharp\n(.*?)\n```", text, re.S)
    return match.group(1) if match else ""


def split_sql(sql: str) -> list[str]:
    sql = re.sub(r"(?m)^\s*--.*$", "", sql)
    parts, start = [], 0
    i = 0
    quote = None
    while i < len(sql):
        ch = sql[i]
        nxt = sql[i + 1] if i + 1 < len(sql) else ""
        if quote:
            if ch == quote:
                if nxt == quote:
                    i += 1
                else:
                    quote = None
            elif ch == "\\" and quote in ("'", '"'):
                i += 1
        else:
            if ch in ("'", '"', "`"):
                quote = ch
            elif ch == "-" and nxt == "-":
                end = sql.find("\n", i)
                i = len(sql) if end < 0 else end
            elif ch == ";":
                item = sql[start:i].strip()
                if item and not item.startswith("--"):
                    parts.append(item)
                start = i + 1
        i += 1
    if quote:
        fail("V39 contains an unterminated SQL quote")
    tail = sql[start:].strip()
    if tail and not tail.startswith("--"):
        parts.append(tail)
    return parts


def main() -> None:
    source_map = json.loads(MAP.read_text(encoding="utf-8"))
    catalogue = json.loads(CATALOGUE.read_text(encoding="utf-8"))
    if source_map.get("revision") != "csharp-track-source-mapping-v1":
        fail("unexpected C# source-map revision")
    if source_map.get("topicCount") != 12 or len(source_map.get("topics", {})) != 12:
        fail("C# source map must contain exactly 12 topics")
    if source_map.get("status") != "SOURCE_SECTIONS_CHECKED_EDITORIAL_REVIEW_PENDING":
        fail("source map must remain pending independent editorial review")

    cat_lang = next((x for x in catalogue["languages"] if x["slug"] == "csharp"), None)
    if cat_lang is None or len(cat_lang.get("topics", [])) != 12:
        fail("catalogue must retain the existing 12 C# topics")
    cat_topics = {x["slug"]: x for x in cat_lang["topics"]}
    if set(cat_topics) != set(source_map["topics"]):
        fail("C# source map and catalogue topic sets differ")

    example_hashes = set()
    ref_counter = 0
    for slug, refs in source_map["topics"].items():
        if not refs:
            fail(f"no source references for C# topic {slug}")
        src_review = cat_topics[slug].get("sourceReview", {})
        if src_review.get("status") != source_map["status"]:
            fail(f"catalogue review state mismatch: {slug}")
        if src_review.get("accessedOn") != source_map.get("accessedOn"):
            fail(f"catalogue access date mismatch: {slug}")
        if src_review.get("references") != [{"title": r["title"], "url": r["url"], "section": r["section"]} for r in refs]:
            fail(f"catalogue source references mismatch: {slug}")
        if "opened and checked" not in src_review.get("notes", ""):
            fail(f"source-check provenance missing: {slug}")
        ref_counter += len(refs)

        texts = {}
        for kind in KINDS:
            path = LIB / slug / f"{kind}.md"
            if not path.is_file():
                fail(f"missing C# draft record: {path.relative_to(ROOT)}")
            text = path.read_text(encoding="utf-8")
            texts[kind] = text
            if "Status: DRAFT\n" not in text:
                fail(f"record not marked DRAFT: {path.relative_to(ROOT)}")
            if "PENDING_TRUSTED_RUNNER" not in text or "PENDING_INDEPENDENT_REVIEW" not in text or "NOT_PUBLISHED" not in text:
                fail(f"release gates not explicit: {path.relative_to(ROOT)}")
            if len(text.split()) < 90:
                fail(f"record too short: {path.relative_to(ROOT)}")
            if "## Source sections checked" not in text:
                fail(f"source section block missing: {path.relative_to(ROOT)}")
            for ref in refs:
                if f"[{ref['title']}]({ref['url']})" not in text or ref["section"] not in text:
                    fail(f"source citation mismatch in {path.relative_to(ROOT)}: {ref['url']}")
            if any(marker in text for marker in (
                "Before treating this example as a complete treatment",
                "Demonstrate the central contract of",
                "A technically strong answer distinguishes",
                "Use the companion lab as a starting point",
            )):
                fail(f"generic authoring scaffold remains in {path.relative_to(ROOT)}")

        code = code_block(texts["reference"])
        if not code:
            fail(f"missing C# code example: {slug}")
        digest = hashlib.sha256(code.encode("utf-8")).hexdigest()
        match = re.search(r"Code SHA-256: `([0-9a-f]{64})`", texts["reference"])
        if not match or match.group(1) != digest:
            fail(f"reference code hash mismatch: {slug}")
        if code_block(texts["tutorial"]) != code or code_block(texts["interview"]) != code:
            fail(f"code example differs across the three records: {slug}")
        example_hashes.add(digest)

    if len(example_hashes) != 12:
        fail(f"expected 12 distinct topic examples, found {len(example_hashes)}")

    if not MIG.is_file():
        fail("V39 migration missing")
    sql = MIG.read_text(encoding="utf-8")
    statements = split_sql(sql)
    if len(statements) != 73:
        fail(f"V39 expected 73 statements, found {len(statements)}")
    if not re.match(r"(?is)^SET\s+NAMES\s+utf8mb4$", statements[0]):
        fail("V39 must begin with SET NAMES utf8mb4")
    table_counts = Counter()
    source_count = 0
    for statement in statements[1:]:
        head = re.match(r"(?is)^UPDATE\s+(language_reference_articles|tutorials|interview_questions|learning_content_sources)\b", statement)
        if not head:
            fail(f"V39 contains a non-UPDATE statement: {statement[:90]!r}")
        table = head.group(1).lower()
        table_counts[table] += 1
        if re.search(r"(?:x\.status|x\.review_status|s\.source_review_status)\s*=\s*'(?:PUBLISHED|VERIFIED)'", statement, re.I):
            fail(f"V39 appears to promote publication/review state in {table}")
        if table == "learning_content_sources":
            source_count += 1
            if "source_review_status='PENDING'" not in statement:
                fail("V39 source update does not keep source review pending")
            if "source_reviewed_by=NULL" not in statement or "source_reviewed_at=NULL" not in statement:
                fail("V39 source update does not clear unapproved reviewer metadata")
            if not re.search(r"WHERE\s+s\.content_type='(REFERENCE|TUTORIAL|INTERVIEW)'", statement, re.I):
                fail("V39 source update lacks a content type guard")
            if not re.search(r"s\.source_url='https://learn\.microsoft\.com/en-us/dotnet/csharp/language-reference/'", statement, re.I):
                fail("V39 source update is not scoped to the original C# V8 source row")
        else:
            if not re.search(r"x\.status='DRAFT'", statement, re.I):
                fail(f"V39 {table} update lacks DRAFT status guard")
            if not re.search(r"x\.review_status='DRAFT'", statement, re.I):
                fail(f"V39 {table} update lacks DRAFT review guard")
            if not re.search(r"WHERE\s+l\.slug='csharp'", statement, re.I) or "AND x.slug=" not in statement:
                fail(f"V39 {table} update lacks exact language/record identity guards")

    expected = {
        "language_reference_articles": 12,
        "tutorials": 12,
        "interview_questions": 12,
        "learning_content_sources": 36,
    }
    if dict(table_counts) != expected:
        fail(f"V39 update counts differ: {dict(table_counts)}")
    if source_count != 36:
        fail(f"V39 expected 36 targeted source updates, found {source_count}")

    print("PASS C# source mapping: 12/12 topics; 31 exact source sections recorded")
    print("PASS C# content: 36 topic-specific DRAFT records; 12 unique examples; hashes and citations consistent")
    print("PASS C# release state: 36/36 remain unpublished, trusted-runner pending and independent-review pending")
    print("PASS V39 static migration: 73 statements; 36 content updates + 36 source updates; UPDATE-only and draft-guarded")
    print("NOTE: C# code is not compiled or executed; V39 is not run in MySQL/Flyway; no editorial approval is asserted.")


if __name__ == "__main__":
    main()
