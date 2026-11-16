#!/usr/bin/env python3
"""Read-only Session 1 learning-content gap audit for Codivara V71.

Reads only content/library Markdown, the learning-library manifest, source catalogue,
and explicitly named execution-evidence JSON files. It never traverses the project tree
or reads environment/configuration files. It does not edit learning content, migrations,
application code, publication states, or execution settings.
"""
from __future__ import annotations

import hashlib
import json
import re
import statistics
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LIBRARY = ROOT / "content" / "library"
CONTENT = ROOT / "content"
OUTPUT = ROOT / "docs" / "SESSION_1_CONTENT_GAP_METRICS_V71.json"
KINDS = ("reference", "tutorial", "interview")

# These identify the reusable V58 authoring pattern, not merely historical V49 strings.
PATTERNS = {
    "reference_smoke_only": re.compile(
        r"This small program is a syntax and toolchain smoke-test only", re.I
    ),
    "tutorial_generic_investigation": re.compile(
        r"Expand the example to exercise the specific construct named by", re.I
    ),
    "tutorial_generic_boundary_prompt": re.compile(
        r"Add a boundary case such as empty input, minimum/maximum value, absent value, duplicate key or cancellation", re.I
    ),
    "interview_generic_question": re.compile(
        r"^How does .+ work in .+, and what guarantees or trade-offs should an engineer account for\?$", re.I
    ),
    "interview_generic_snippet_prompt": re.compile(
        r"Discuss what the snippet demonstrates and, more importantly, what it does not prove about the full topic\.", re.I
    ),
}


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def code_blocks(text: str) -> list[str]:
    return [m.group(1) for m in re.finditer(r"```[^\n]*\n(.*?)\n```", text, re.S)]


def source_catalogue_metrics() -> dict:
    catalogue = json.loads((CONTENT / "source-catalogue.json").read_text(encoding="utf-8"))
    by_track = {}
    total_topics = total_refs = 0
    status_counts = Counter()
    for language in catalogue.get("languages", []):
        slug = language.get("slug", "unknown")
        topics = language.get("topics", [])
        refs = 0
        states = Counter()
        for topic in topics:
            review = topic.get("sourceReview", {})
            status = review.get("status", "MISSING")
            status_counts[status] += 1
            states[status] += 1
            refs += len(review.get("references", []))
        by_track[slug] = {
            "topics": len(topics),
            "candidate_references": refs,
            "source_review_states": dict(states),
        }
        total_topics += len(topics)
        total_refs += refs
    return {
        "topic_count": total_topics,
        "candidate_reference_count": total_refs,
        "source_review_state_counts": dict(status_counts),
        "tracks": by_track,
    }


def evidence_hash_linkage() -> dict:
    """Check exact reference code hash against the explicit local evidence files."""
    mappings = [
        ("C", "c", "c-track-execution-evidence-v57.json", "source_sha256"),
        ("Python", "python", "python-track-execution-evidence-v1.json", "codeSha256"),
        ("Java", "java", "java-track-execution-evidence-v1.json", "sha256"),
        ("JavaScript", "javascript", "javascript-track-execution-evidence-v1.json", "sha256"),
        ("Swift", "swift", "swift-track-execution-evidence-v69.json", "source_sha256"),
    ]
    result = {}
    for label, slug, filename, hash_key in mappings:
        path = CONTENT / filename
        if not path.is_file():
            result[label] = {"evidence_file": filename, "matched": 0, "total": 0, "state": "EVIDENCE_FILE_MISSING"}
            continue
        data = json.loads(path.read_text(encoding="utf-8"))
        raw_items = data.get("results", {})
        if isinstance(raw_items, list):
            items = {item.get("topic", f"entry-{i}"): item for i, item in enumerate(raw_items)}
        else:
            items = raw_items
        matched = 0
        missing = []
        for topic, item in items.items():
            markdown = LIBRARY / slug / topic / "reference.md"
            if not markdown.is_file():
                missing.append(topic)
                continue
            blocks = code_blocks(markdown.read_text(encoding="utf-8"))
            actual = sha256(blocks[0].strip().encode("utf-8")) if blocks else None
            if actual and item.get(hash_key) == actual:
                matched += 1
            else:
                missing.append(topic)
        result[label] = {
            "evidence_file": filename,
            "matched": matched,
            "total": len(items),
            "mismatched_or_missing_topics": missing,
            "state": "EXACT_REFERENCE_HASH_MATCH" if matched == len(items) else "HASH_LINKAGE_INCOMPLETE",
            "evidence_is_trusted_runner": False,
        }

    # Go evidence is a multi-file package manifest. Check whether the embedded Markdown
    # snippet hash is present among that topic's package-file hashes.
    go_path = CONTENT / "go-track-execution-evidence-v1.json"
    if go_path.is_file():
        go = json.loads(go_path.read_text(encoding="utf-8"))
        items = go.get("results", {})
        matched = 0
        mismatched = []
        for topic, item in items.items():
            markdown = LIBRARY / "go" / topic / "reference.md"
            blocks = code_blocks(markdown.read_text(encoding="utf-8")) if markdown.is_file() else []
            actual = sha256(blocks[0].strip().encode("utf-8")) if blocks else None
            package_hashes = set(item.get("files", {}).values())
            if actual and actual in package_hashes:
                matched += 1
            else:
                mismatched.append(topic)
        result["Go"] = {
            "evidence_file": "go-track-execution-evidence-v1.json",
            "matched_inline_reference_hashes_to_package_files": matched,
            "total": len(items),
            "mismatched_or_missing_topics": mismatched,
            "state": "INLINE_SNIPPET_TO_PACKAGE_HASH_LINKAGE_INCOMPLETE" if matched != len(items) else "EXACT_PACKAGE_HASH_MATCH",
            "note": "Evidence hashes full module/package files; this comparison does not invalidate the separate local package runs.",
            "evidence_is_trusted_runner": False,
        }
    return result


def main() -> None:
    manifest = json.loads((CONTENT / "library-manifest.json").read_text(encoding="utf-8"))
    catalogue = source_catalogue_metrics()
    tracks = sorted(p for p in LIBRARY.iterdir() if p.is_dir())
    record_stats = []
    per_track = {}
    duplicate_reference_groups = []
    all_counts = Counter()
    kind_words: dict[str, list[int]] = defaultdict(list)
    template_counts = Counter()
    missing_files = []
    topics_total = 0

    for track_dir in tracks:
        language = track_dir.name
        topic_dirs = sorted(p for p in track_dir.iterdir() if p.is_dir())
        topics_total += len(topic_dirs)
        local = {
            "topic_count": len(topic_dirs),
            "records": 0,
            "code_bearing_records": Counter(),
            "template_flags": Counter(),
            "word_counts": defaultdict(list),
            "reference_code_hashes": defaultdict(list),
            "topic_code_copy_consistency": {"same_code_across_available_record_types": 0, "different_code_across_record_types": []},
        }
        for topic_dir in topic_dirs:
            hashes_by_kind = {}
            for kind in KINDS:
                path = topic_dir / f"{kind}.md"
                if not path.is_file():
                    missing_files.append(str(path.relative_to(ROOT)))
                    continue
                text = path.read_text(encoding="utf-8")
                words = re.findall(r"\b[\w'-]+\b", text)
                blocks = code_blocks(text)
                rel = str(path.relative_to(ROOT))
                status_draft = "Status: DRAFT" in text
                not_published = "Publication: NOT_PUBLISHED" in text
                source_section = any(marker in text for marker in (
                    "## Topic-specific official source locations (review pending)",
                    "## Source map (review pending)",
                    "## Source sections checked",
                    "## Source sections pending",
                    "## Source research",
                    "## Official source sections",
                    "## Official documentation",
                    "## Sources reviewed",
                    "## Sources",
                    "## Source basis",
                    "## Source references",
                    "## Official MySQL 8.4 source locations",
                ))
                record_stats.append({
                    "path": rel,
                    "language": language,
                    "topic": topic_dir.name,
                    "kind": kind,
                    "word_count": len(words),
                    "code_block_count": len(blocks),
                    "code_sha256": [sha256(block.strip().encode("utf-8")) for block in blocks],
                    "draft_marker_present": status_draft,
                    "not_published_marker_present": not_published,
                    "source_section_marker_present": source_section,
                })
                local["records"] += 1
                local["word_counts"][kind].append(len(words))
                kind_words[kind].append(len(words))
                all_counts[f"{kind}_records"] += 1
                if blocks:
                    local["code_bearing_records"][kind] += 1
                    all_counts["code_bearing_records"] += 1
                    hashes_by_kind[kind] = [sha256(block.strip().encode("utf-8")) for block in blocks]
                else:
                    hashes_by_kind[kind] = []
                for flag, pattern in PATTERNS.items():
                    matched = bool(pattern.search(text))
                    if flag == "interview_generic_question":
                        question = re.search(r"## (?:Core question|Interview question)\s*\n([^\n]+)", text)
                        matched = bool(question and pattern.search(question.group(1).strip()))
                    if matched:
                        local["template_flags"][flag] += 1
                        template_counts[flag] += 1
                if not status_draft:
                    all_counts["records_missing_draft_marker"] += 1
                if not not_published:
                    all_counts["records_without_explicit_not_published_annotation"] += 1
                if not source_section:
                    all_counts["records_missing_source_section_marker"] += 1
            # Same-topic consistency: the same sample is expected to be reused across
            # reference/tutorial/interview for many tracks; report only divergent cases.
            unique_nonempty = {tuple(v) for v in hashes_by_kind.values() if v}
            if len(unique_nonempty) == 1 and sum(bool(v) for v in hashes_by_kind.values()) >= 2:
                local["topic_code_copy_consistency"]["same_code_across_available_record_types"] += 1
            elif len(unique_nonempty) > 1:
                local["topic_code_copy_consistency"]["different_code_across_record_types"].append(topic_dir.name)
            # Reference code duplicates across different topics in this language.
            ref_hashes = hashes_by_kind.get("reference", [])
            if ref_hashes:
                local["reference_code_hashes"][ref_hashes[0]].append(topic_dir.name)
        for digest, topic_slugs in local["reference_code_hashes"].items():
            if len(topic_slugs) > 1:
                duplicate_reference_groups.append({
                    "language": language,
                    "code_sha256": digest,
                    "topic_slugs": topic_slugs,
                    "duplicate_reuse_count": len(topic_slugs) - 1,
                })
        per_track[language] = {
            "topic_count": local["topic_count"],
            "record_count": local["records"],
            "code_bearing_records_by_kind": dict(local["code_bearing_records"]),
            "template_flags_by_kind": dict(local["template_flags"]),
            "word_count_by_kind": {
                k: {
                    "minimum": min(v) if v else 0,
                    "median": statistics.median(v) if v else 0,
                    "maximum": max(v) if v else 0,
                }
                for k, v in local["word_counts"].items()
            },
            "same_code_across_available_record_types": local["topic_code_copy_consistency"]["same_code_across_available_record_types"],
            "different_code_across_record_types": local["topic_code_copy_consistency"]["different_code_across_record_types"],
        }

    duplicate_reuse_count = sum(x["duplicate_reuse_count"] for x in duplicate_reference_groups)
    flagged_tracks = sorted({x["language"] for x in duplicate_reference_groups} | {
        lang for lang, data in per_track.items()
        if data["template_flags_by_kind"].get("reference_smoke_only", 0)
        or data["template_flags_by_kind"].get("tutorial_generic_investigation", 0)
        or data["template_flags_by_kind"].get("interview_generic_question", 0)
    })
    total_records = len(record_stats)
    source_marker_missing = all_counts["records_missing_source_section_marker"]
    draft_missing = all_counts["records_missing_draft_marker"]
    no_explicit_unpublished = all_counts["records_without_explicit_not_published_annotation"]

    output = {
        "audit": "Codivara Session 1 Learning Content Gap Audit V71",
        "baseline": "V69 Swift track completion plus V70 metadata completion and V71 preliminary source/license review",
        "scope": "Read-only audit of content/library Markdown and explicit content manifests/evidence files after the V70 metadata completion and V71 review artifacts; no application code or publication state promotion.",
        "inventory": {
            "language_tracks": len(tracks),
            "topic_directories": topics_total,
            "markdown_records": total_records,
            "record_counts_by_kind": {k: all_counts[f"{k}_records"] for k in KINDS},
            "code_bearing_records": all_counts["code_bearing_records"],
            "records_missing_draft_marker": draft_missing,
            "records_without_explicit_not_published_annotation": no_explicit_unpublished,
            "records_missing_source_section_marker": source_marker_missing,
            "missing_expected_files": missing_files,
            "manifest": {
                "language_count": manifest.get("language_count"),
                "topic_count": manifest.get("topic_count"),
                "content_records": manifest.get("content_records"),
                "source_records": manifest.get("source_records"),
                "content_relationships": manifest.get("content_relationships"),
                "all_records_status": manifest.get("all_records_status"),
                "content_revision": manifest.get("content_revision"),
            },
        },
        "source_mapping": catalogue,
        "detected_reusable_authoring_patterns": {
            "counts": dict(template_counts),
            "interpretation": "These text patterns indicate generic V58 authoring scaffolds. They supplement, rather than replace, human content review.",
            "flagged_tracks": flagged_tracks,
            "records_needing_substantive_reauthoring": sum(template_counts.get(k, 0) for k in (
                "reference_smoke_only", "tutorial_generic_investigation", "interview_generic_question"
            )),
        },
        "duplicate_reference_examples_across_topics": {
            "duplicate_groups": duplicate_reference_groups,
            "duplicate_reuse_count": duplicate_reuse_count,
        },
        "execution_evidence_hash_linkage": evidence_hash_linkage(),
        "per_track": per_track,
        "overall_word_count_by_kind": {
            k: {
                "minimum": min(v) if v else 0,
                "median": statistics.median(v) if v else 0,
                "maximum": max(v) if v else 0,
            }
            for k, v in kind_words.items()
        },
        "session1_metadata_completion": json.loads((ROOT / "docs" / "SESSION_1_METADATA_COMPLETION_V70.json").read_text(encoding="utf-8")),
        "source_traceability_index": json.loads((ROOT / "docs" / "SESSION_1_SOURCE_TRACEABILITY_INDEX_V70.json").read_text(encoding="utf-8")),
        "v71_claim_source_review": json.loads((ROOT / "docs" / "SESSION_1_CLAIM_SOURCE_REVIEW_BATCH_V71.json").read_text(encoding="utf-8")),
        "v71_source_license_register": json.loads((ROOT / "docs" / "SESSION_1_SOURCE_LICENSE_REGISTER_V71.json").read_text(encoding="utf-8")),
        "metadata_coverage": {
            "publication_annotation_coverage": total_records - no_explicit_unpublished,
            "records_total": total_records,
            "source_section_marker_coverage": total_records - source_marker_missing,
            "records_missing_draft_marker": draft_missing,
            "publication_gaps_remaining": no_explicit_unpublished,
            "source_section_marker_gaps_remaining": source_marker_missing,
        },
        "limitations": [
            "Text-pattern detection is a reproducible triage signal, not a substitute for expert assessment.",
            "This audit does not verify every technical claim against every cited source.",
            "This audit does not execute code, use a trusted runner, run MySQL/Flyway, or perform independent editorial approval.",
            "A passing structural validator does not establish content completeness or correctness.",
        ],
    }
    OUTPUT.write_text(json.dumps(output, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"V71 content gap audit: {total_records} records across {len(tracks)} tracks / {topics_total} topics")
    print("Code-bearing records:", all_counts["code_bearing_records"])
    print("Template flags:", dict(template_counts))
    print("Tracks with template flags:", ", ".join(flagged_tracks))
    print("Repeated reference-code reuse count:", duplicate_reuse_count)
    print("Source candidates:", catalogue["topic_count"], "topics /", catalogue["candidate_reference_count"], "candidate references")
    print("Missing files:", len(missing_files), "non-DRAFT markers:", draft_missing,
          "missing source markers:", source_marker_missing,
          "without explicit NOT_PUBLISHED annotation:", no_explicit_unpublished)
    print("Wrote", OUTPUT.relative_to(ROOT))


if __name__ == "__main__":
    main()
