#!/usr/bin/env python3
"""Codivara Session 1 V73 whole-library structural and traceability audit.

This audit validates inventory, draft/publication controls, Markdown structure,
source-map completeness, and selected known regressions. It does not establish
claim accuracy, independent editorial/legal review, or trusted-runner safety.
No environment files are read.
"""
from __future__ import annotations
import hashlib, json, re
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LIB = ROOT / "content/library"
KINDS = ("reference", "tutorial", "interview")
EXPECTED = {"python", "javascript", "java", "c", "cpp", "csharp", "typescript", "php", "go", "rust", "kotlin", "swift", "ruby", "dart", "sql"}
issues: list[str] = []

def require(condition: bool, message: str) -> None:
    if not condition:
        issues.append(message)

def main() -> None:
    manifest = json.loads((ROOT / "content/library-manifest.json").read_text(encoding="utf-8"))
    catalogue = json.loads((ROOT / "content/source-catalogue.json").read_text(encoding="utf-8"))
    language_dirs = {p.name for p in LIB.iterdir() if p.is_dir()}
    require(language_dirs == EXPECTED, f"language directory mismatch: {sorted(language_dirs ^ EXPECTED)}")
    files = sorted(LIB.glob("*/*/*.md"))
    require(len(files) == 540, f"expected 540 records, found {len(files)}")
    counts = Counter()
    word_counts = []
    duplicate_examples = defaultdict(list)
    for p in files:
        lang, topic, kind = p.parts[-3], p.parts[-2], p.stem
        text = p.read_text(encoding="utf-8")
        counts[(lang, kind)] += 1
        words = len(re.findall(r"\b[\w’'-]+\b", text))
        word_counts.append(words)
        require(kind in KINDS, f"unknown content kind: {p}")
        require(words >= 90, f"record under 90 words: {p} ({words})")
        require("Status: DRAFT" in text, f"missing DRAFT marker: {p}")
        require("Publication: NOT_PUBLISHED" in text, f"missing explicit NOT_PUBLISHED annotation: {p}")
        require(text.count("```") % 2 == 0, f"unbalanced fenced code block: {p}")
        require(bool(re.search(r"^## .*?(source|reading|reference|documentation)", text, re.M | re.I)), f"missing source/documentation heading: {p}")
        if kind == "reference":
            blocks = re.findall(r"```[^\n]*\n(.*?)\n```", text, re.S)
            if blocks:
                digest = hashlib.sha256(blocks[0].strip().encode("utf-8")).hexdigest()
                duplicate_examples[(lang, digest)].append(str(p.relative_to(ROOT)))
    for lang in EXPECTED:
        topic_dirs = [p for p in (LIB / lang).iterdir() if p.is_dir()]
        require(len(topic_dirs) == 12, f"{lang}: expected 12 topic folders, found {len(topic_dirs)}")
        for kind in KINDS:
            require(counts[(lang, kind)] == 12, f"{lang}/{kind}: expected 12 records, found {counts[(lang, kind)]}")
    duplicates = [v for v in duplicate_examples.values() if len(v) > 1]
    require(not duplicates, f"duplicate first reference examples within language: {duplicates[:3]}")

    # Topic-level source candidates: all 180 catalogue entries must resolve to
    # non-empty HTTPS references with a section description and access date.
    languages = {x["slug"]: x for x in catalogue.get("languages", [])}
    require(set(languages) == EXPECTED, "source catalogue language set differs from library")
    topic_total = 0
    ref_total = 0
    source_statuses = Counter()
    for lang, entry in languages.items():
        topics = entry.get("topics", [])
        require(len(topics) == 12, f"source catalogue {lang}: expected 12 topics, found {len(topics)}")
        library_slugs = {p.name for p in (LIB / lang).iterdir() if p.is_dir()}
        catalog_slugs = {t.get("slug") for t in topics}
        require(library_slugs == catalog_slugs, f"{lang}: catalogue/topic folder mismatch")
        for topic in topics:
            topic_total += 1
            review = topic.get("sourceReview", {})
            status = review.get("status", "MISSING")
            source_statuses[status] += 1
            refs = review.get("references", [])
            require(bool(refs), f"no source references: {lang}/{topic.get('slug')}")
            require(bool(review.get("accessedOn")), f"no source access date: {lang}/{topic.get('slug')}")
            for ref in refs:
                ref_total += 1
                require(str(ref.get("url", "")).startswith("https://"), f"non-HTTPS/missing source URL: {lang}/{topic.get('slug')}")
                require(bool(ref.get("section")), f"missing source section: {lang}/{topic.get('slug')}")
    require(topic_total == 180, f"expected 180 catalogue topics, found {topic_total}")

    # Dedicated per-track source maps exist for 14 non-Python tracks; Python's
    # 12 topic mappings are represented in the shared catalogue/evidence.
    map_files = list((ROOT / "content").glob("*-track-source-mapping-v1.json"))
    require(len(map_files) == 14, f"expected 14 dedicated non-Python source maps, found {len(map_files)}")
    map_topics = 0
    for path in map_files:
        data = json.loads(path.read_text(encoding="utf-8"))
        topics = data.get("topics", {})
        map_topics += len(topics)
        require(len(topics) == 12, f"{path.name}: expected 12 topic mappings, found {len(topics)}")
        for slug, refs in topics.items():
            require(bool(refs), f"empty topic map: {path.name}/{slug}")
            for ref in refs:
                require(str(ref.get("url", "")).startswith("https://"), f"invalid URL in {path.name}/{slug}")
                require(bool(ref.get("section")), f"missing section in {path.name}/{slug}")
    require(map_topics == 168, f"expected 168 dedicated non-Python topic maps, found {map_topics}")

    # Targeted V73 editorial regression checks.
    php_interviews = sorted((LIB / "php").glob("*/interview.md"))
    require(len(php_interviews) == 12, f"expected 12 PHP interview guides, found {len(php_interviews)}")
    for p in php_interviews:
        text = p.read_text(encoding="utf-8")
        require(text.count("**Strong-answer points:**") == 3, f"{p}: expected 3 question-specific rubrics")
        require("Explain the relevant PHP contract" not in text, f"{p}: generic repeated answer rubric remains")
    swift = (LIB / "swift/modules-swift-package-manager-and-interoperability/reference.md").read_text(encoding="utf-8")
    phrase = "Swift interoperates with C and Objective-C APIs by default; C++ interoperability must be explicitly enabled"
    require(swift.count(phrase) == 1, "Swift interoperability explanation remains duplicated")

    require(manifest.get("language_count") == 15 and manifest.get("topic_count") == 180 and manifest.get("content_records") == 540, "library manifest inventory mismatch")
    require(manifest.get("all_records_status") == "DRAFT", "manifest does not preserve global DRAFT state")
    require(manifest.get("source_records") == 630 and manifest.get("content_relationships") == 360, "manifest source/relationship counts mismatch")

    result = {
        "audit": "Codivara Session 1 V73 whole-library content quality and traceability audit",
        "status": "PASS_STRUCTURAL_VALIDATION_ONLY" if not issues else "FAIL",
        "languages": 15,
        "topics": topic_total,
        "records": len(files),
        "records_by_type": {kind: sum(counts[(lang, kind)] for lang in EXPECTED) for kind in KINDS},
        "word_count_min": min(word_counts) if word_counts else 0,
        "word_count_max": max(word_counts) if word_counts else 0,
        "catalogue_source_candidates": ref_total,
        "catalogue_source_statuses": dict(source_statuses),
        "dedicated_non_python_source_map_files": len(map_files),
        "dedicated_non_python_topic_maps": map_topics,
        "duplicate_reference_examples_within_track": len(duplicates),
        "php_interview_rubrics_updated": len(php_interviews),
        "issues": issues,
        "limitations": [
            "URL presence and section metadata do not prove live URL availability or claim accuracy.",
            "Source claim review and independent editorial review remain pending for most records.",
            "Local example smoke tests are not trusted-runner or hostile-workload certification.",
            "Legal clearance is not provided by this structural audit.",
        ],
    }
    out = ROOT / "content/v73-session1-content-quality-audit.json"
    out.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2, ensure_ascii=False))
    if issues:
        raise SystemExit(1)

if __name__ == "__main__":
    main()
