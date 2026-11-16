#!/usr/bin/env python3
"""Static validator for the JavaScript/Node.js Session 1 increment.

Validates source-map consistency, 36 draft records, example hashes, local-only
execution classification, and the V40 UPDATE-only migration. Does not claim
trusted-runner or real-browser execution, nor run MySQL/Flyway. No .env access.
"""
from __future__ import annotations
import hashlib, json, re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LIB = ROOT / "content/library/javascript"
EXAMPLES = ROOT / "content/examples/javascript"
MAP = ROOT / "content/javascript-track-source-mapping-v1.json"
EVIDENCE = ROOT / "content/javascript-track-execution-evidence-v1.json"
CATALOGUE = ROOT / "content/source-catalogue.json"
MIG = ROOT / "backend/src/main/resources/db/migration/V40__author_javascript_learning_track.sql"
KINDS = ("reference", "tutorial", "interview")
BROWSER = "browser-apis-and-dom-host-environment"

def fail(message: str) -> None:
    raise SystemExit(f"FAIL: {message}")

def code_block(text: str) -> str:
    m = re.search(r"```javascript\n(.*?)\n```", text, re.S)
    return m.group(1) if m else ""

def split_sql(sql: str) -> list[str]:
    sql = re.sub(r"(?m)^\s*--.*$", "", sql)
    parts, start, i, quote = [], 0, 0, None
    while i < len(sql):
        ch = sql[i]
        nxt = sql[i+1] if i+1 < len(sql) else ""
        if quote:
            if ch == quote:
                if nxt == quote: i += 1
                else: quote = None
            elif ch == "\\" and quote in ("'", '"'): i += 1
        else:
            if ch in ("'", '"', '`'): quote = ch
            elif ch == ";":
                item = sql[start:i].strip()
                if item: parts.append(item)
                start = i + 1
        i += 1
    if quote: fail("V40 contains an unterminated SQL quote")
    tail = sql[start:].strip()
    if tail: parts.append(tail)
    return parts

def main() -> None:
    source_map = json.loads(MAP.read_text(encoding="utf-8"))
    evidence = json.loads(EVIDENCE.read_text(encoding="utf-8"))
    catalogue = json.loads(CATALOGUE.read_text(encoding="utf-8"))
    if source_map.get("revision") != "javascript-track-source-mapping-v1" or source_map.get("topicCount") != 12:
        fail("unexpected JavaScript source map revision or topic count")
    if source_map.get("status") != "SOURCE_SECTIONS_CHECKED_EDITORIAL_REVIEW_PENDING":
        fail("JavaScript source mapping must keep editorial review pending")
    lang = next((x for x in catalogue["languages"] if x["slug"] == "javascript"), None)
    if not lang or len(lang.get("topics", [])) != 12: fail("catalogue JavaScript topic count mismatch")
    topics = {x["slug"]: x for x in lang["topics"]}
    if set(topics) != set(source_map.get("topics", {})): fail("source map/catalogue topic sets differ")

    ref_total, local_node, local_mock = 0, 0, 0
    for slug, refs in source_map["topics"].items():
        if not refs: fail(f"missing source refs for {slug}")
        sr = topics[slug].get("sourceReview", {})
        if sr.get("status") != source_map["status"] or sr.get("accessedOn") != source_map.get("accessedOn"):
            fail(f"catalogue source-review metadata mismatch for {slug}")
        expected_refs = [{"title":r["title"],"url":r["url"],"section":r["section"]} for r in refs]
        if sr.get("references") != expected_refs: fail(f"catalogue refs mismatch for {slug}")
        if "opened and checked" not in sr.get("notes", ""): fail(f"source provenance missing for {slug}")
        ref_total += len(refs)
        texts = {}
        for kind in KINDS:
            path = LIB / slug / f"{kind}.md"
            if not path.is_file(): fail(f"missing {path.relative_to(ROOT)}")
            txt = path.read_text(encoding="utf-8")
            texts[kind] = txt
            if "Status: DRAFT\n" not in txt or "NOT_PUBLISHED" not in txt:
                fail(f"draft/publication state invalid: {path.relative_to(ROOT)}")
            if "PENDING_INDEPENDENT_REVIEW" not in txt or "PENDING_TRUSTED_RUNNER" not in txt:
                fail(f"review/runner gate missing: {path.relative_to(ROOT)}")
            if "## Source sections checked" not in txt or len(txt.split()) < 90:
                fail(f"source block missing or record too short: {path.relative_to(ROOT)}")
            for ref in refs:
                if f"[{ref['title']}]({ref['url']})" not in txt or ref["section"] not in txt:
                    fail(f"source citation missing in {path.relative_to(ROOT)}")
            if any(marker in txt for marker in (
                "Before treating this example as a complete treatment",
                "Demonstrate the central contract of",
                "A technically strong answer distinguishes",
                "Use the companion lab as a starting point",
            )): fail(f"generic scaffold remains in {path.relative_to(ROOT)}")

        code = code_block(texts["reference"])
        if not code: fail(f"reference sample missing: {slug}")
        digest = hashlib.sha256(code.encode()).hexdigest()
        m = re.search(r"Code SHA-256: `([0-9a-f]{64})`", texts["reference"])
        if not m or m.group(1) != digest: fail(f"code hash mismatch: {slug}")
        if code_block(texts["tutorial"]) != code or code_block(texts["interview"]) != code:
            fail(f"samples differ across records: {slug}")
        example_path = EXAMPLES / slug / "index.mjs"
        if not example_path.is_file(): fail(f"standalone sample missing: {slug}")
        example_hash = hashlib.sha256(example_path.read_bytes().rstrip(b"\n")).hexdigest()
        if example_hash != digest: fail(f"standalone example hash mismatch: {slug}")
        result = evidence.get("results", {}).get(slug)
        if not result or result.get("sha256") != digest or result.get("exitCode") != 0 or result.get("syntaxCheck") != "PASSED":
            fail(f"local execution evidence missing/invalid: {slug}")
        if slug == BROWSER:
            if result.get("executionStatus") != "PASSED_LOCAL_MOCKED_DOM_ONLY": fail("browser sample incorrectly classified")
            local_mock += 1
        else:
            if result.get("executionStatus") != "PASSED_LOCAL_NODE_ONLY": fail(f"Node sample incorrectly classified: {slug}")
            local_node += 1

    if ref_total != 30: fail(f"expected 30 official source sections; found {ref_total}")
    if (local_node, local_mock) != (11,1): fail(f"execution classifications expected 11 Node + 1 mock; got {local_node}/{local_mock}")
    if evidence.get("publicationEligible") is not False or evidence.get("trustedRunnerExecution") != "PENDING_FOR_ALL_CODE_BEARING_RECORDS":
        fail("local evidence must not be treated as trusted-runner or publication approval")
    if evidence.get("browserIntegration") != "PENDING_REAL_BROWSER_TESTS":
        fail("real browser integration must remain pending")

    sql = MIG.read_text(encoding="utf-8")
    statements = split_sql(sql)
    if len(statements) != 73: fail(f"V40 expected 73 statements, found {len(statements)}")
    if not re.match(r"(?is)^SET\s+NAMES\s+utf8mb4$", statements[0]): fail("V40 missing connection charset setup")
    counts = Counter()
    for stmt in statements[1:]:
        m = re.match(r"(?is)^UPDATE\s+(language_reference_articles|tutorials|interview_questions|learning_content_sources)\b", stmt)
        if not m: fail(f"V40 contains non-UPDATE SQL: {stmt[:80]!r}")
        table = m.group(1).lower(); counts[table] += 1
        if re.search(r"(?:x\.status|x\.review_status|s\.source_review_status)\s*=\s*'(?:PUBLISHED|VERIFIED)'", stmt, re.I):
            fail("V40 contains publication/review promotion")
        if table == "learning_content_sources":
            if "s.source_review_status='PENDING'" not in stmt or "s.source_reviewed_by=NULL" not in stmt or "s.source_reviewed_at=NULL" not in stmt:
                fail("V40 source rows are not held pending")
            if not re.search(r"WHERE\s+s\.content_type='(REFERENCE|TUTORIAL|INTERVIEW)'", stmt, re.I): fail("V40 source row missing content-type guard")
            if "s.source_url='https://tc39.es/ecma262/'" not in stmt: fail("V40 source row not scoped to original V8 source URL")
        else:
            if "x.status='DRAFT'" not in stmt or "x.review_status='DRAFT'" not in stmt: fail(f"V40 {table} lacks DRAFT guards")
            if not re.search(r"WHERE\s+l\.slug='javascript'", stmt, re.I) or "AND x.slug=" not in stmt:
                fail(f"V40 {table} lacks exact identity guards")
    expected = Counter({"language_reference_articles":12,"tutorials":12,"interview_questions":12,"learning_content_sources":36})
    if counts != expected: fail(f"V40 update counts mismatch: {counts}")

    print("PASS JavaScript source mapping: 12/12 topics; 30 official sections recorded")
    print("PASS JavaScript content: 36 topic-specific DRAFT records; code hashes and citations consistent")
    print("PASS local evidence: 11 Node v22.16.0 executions + 1 Node EventTarget DOM mock; all 12 exit zero")
    print("PASS V40 static migration: 73 statements; 36 content + 36 source updates; UPDATE-only and draft-guarded")
    print("OPEN: trusted runner, real browser integration, independent editorial approval and live MySQL/Flyway")

if __name__ == "__main__": main()
