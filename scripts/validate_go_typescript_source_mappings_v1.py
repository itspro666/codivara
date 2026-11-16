#!/usr/bin/env python3
"""Validate the V39 Go/TypeScript source-section mapping metadata.

This is a deterministic file/metadata consistency check. It does not re-fetch
sources, approve editorial accuracy, execute examples, or authorize publication.
No environment files are read.
"""
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOGUE = ROOT / "content/source-catalogue.json"
EXPECTED = {
    "go": {"checked": 12, "partial": 0},
    "typescript": {"checked": 12, "partial": 0},
}


def fail(message: str) -> None:
    raise SystemExit(f"FAIL: {message}")


def main() -> None:
    data = json.loads(CATALOGUE.read_text(encoding="utf-8"))
    languages = {item["slug"]: item for item in data["languages"]}
    checked = partial = files = 0
    for language, counts in EXPECTED.items():
        entry = languages.get(language)
        if not entry or len(entry.get("topics", [])) != 12:
            fail(f"{language}: expected exactly 12 source-catalogue topics")
        lang_checked = lang_partial = 0
        for topic in entry["topics"]:
            review = topic.get("sourceReview", {})
            status = review.get("status")
            refs = review.get("references", [])
            if status not in ("SOURCE_SECTIONS_CHECKED_EDITORIAL_REVIEW_PENDING", "PARTIAL_SOURCE_MAPPING_REVIEW_PENDING"):
                fail(f"{language}/{topic['slug']}: unexpected source status {status!r}")
            if not refs or any(not r.get("title") or not r.get("url", "").startswith("https://") or not r.get("section") for r in refs):
                fail(f"{language}/{topic['slug']}: incomplete source reference")
            if review.get("accessedOn") != "2026-11-15":
                fail(f"{language}/{topic['slug']}: missing research access date")
            if status == "SOURCE_SECTIONS_CHECKED_EDITORIAL_REVIEW_PENDING":
                lang_checked += 1
                checked += 1
            else:
                lang_partial += 1
                partial += 1
                if language != "typescript" or topic["slug"] != "javascript-interoperability-and-runtime-validation":
                    fail(f"unexpected partial source mapping: {language}/{topic['slug']}")
                if "Runtime validation" not in review.get("notes", ""):
                    fail("partial source map must explain that runtime validation is not covered")
            folder = ROOT / "content/library" / language / topic["slug"]
            for kind in ("reference", "tutorial", "interview"):
                path = folder / f"{kind}.md"
                if not path.is_file():
                    fail(f"missing content record: {path.relative_to(ROOT)}")
                text = path.read_text(encoding="utf-8")
                if "Status: DRAFT" not in text or "PENDING_INDEPENDENT_REVIEW" not in text:
                    fail(f"draft/editorial gate changed: {path.relative_to(ROOT)}")
                if "## Source sections checked" not in text:
                    fail(f"source evidence block missing: {path.relative_to(ROOT)}")
                for ref in refs:
                    if ref["url"] not in text or ref["section"] not in text:
                        fail(f"source reference not mirrored in {path.relative_to(ROOT)}: {ref['title']}")
                files += 1
        if (lang_checked, lang_partial) != (counts["checked"], counts["partial"]):
            fail(f"{language}: expected {counts}, got checked={lang_checked}, partial={lang_partial}")
    if (checked, partial, files) != (24, 0, 72):
        fail(f"expected 24 checked + 0 partial topics and 72 records; got {checked}, {partial}, {files}")
    print("PASS V56 source mappings: Go 12/12 checked; TypeScript 12/12 checked")
    print("PASS Markdown evidence consistency: 72/72 records contain matching official source references")
    print("PASS publication safety: all 72 records remain DRAFT; independent editorial review remains pending")
    print("NOTE: this validator does not independently re-check the web sources or certify content correctness.")


if __name__ == "__main__":
    main()
