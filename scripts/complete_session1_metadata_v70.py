#!/usr/bin/env python3
"""Close explicit publication/source-section metadata gaps for Codivara V70.

The script edits only known learning-library Markdown metadata, two content
revision fields, and V70 evidence/docs. It does not traverse application config,
read environment files, change content approval states, or publish records.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LIB = ROOT / "content" / "library"
KINDS = ("reference", "tutorial", "interview")
MARKERS = (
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
)


def has_source_marker(text: str) -> bool:
    return any(marker in text for marker in MARKERS)


def read_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def update_kotlin_source_sections() -> list[dict]:
    mapping = read_json(ROOT / "content" / "kotlin-track-source-mapping-v1.json")
    topics = mapping["topics"]
    changes = []
    for topic_dir in sorted(p for p in (LIB / "kotlin").iterdir() if p.is_dir()):
        entries = topics.get(topic_dir.name)
        if not entries:
            raise RuntimeError(f"No topic mapping for Kotlin slug {topic_dir.name}")
        by_url = {entry["url"]: entry for entry in entries}
        for kind in KINDS:
            path = topic_dir / f"{kind}.md"
            text = path.read_text(encoding="utf-8")
            if has_source_marker(text):
                continue
            # Preserve the existing reading section's sources and enrich them
            # with the section labels from the existing approved mapping file.
            match = re.search(
                r"(?ms)^## (Further reading|Official reading)\s*\n(.*?)(?=^## |^---\s*$)",
                text,
            )
            if not match:
                raise RuntimeError(f"Missing expected reading section: {path}")
            body = match.group(2)
            existing = []
            for title, url in re.findall(r"- \[([^\]]+)\]\((https://[^)]+)\)", body):
                existing.append((title.strip(), url.strip()))
            # A mapped entry is authoritative for topic scope; retain any extra
            # existing official links with an explicit unreviewed mapping label.
            combined = []
            seen = set()
            for entry in entries:
                url = entry["url"]
                key = url.rstrip("/")
                if key in seen:
                    continue
                seen.add(key)
                combined.append((entry["title"], url, entry.get("section", ""), "mapped"))
            for title, url in existing:
                key = url.rstrip("/")
                if key in seen:
                    continue
                seen.add(key)
                combined.append((title, url, "Exact section-to-claim mapping not yet recorded.", "additional"))
            lines = [
                "## Official documentation (topic-specific section mapping; claim review pending)",
                "",
            ]
            for title, url, section, provenance in combined:
                label = "Mapped topic scope" if provenance == "mapped" else "Additional official reading"
                lines.append(f"- [{title}]({url}) — {label}: {section}")
            lines += [
                "",
                "These links and section labels are carried forward from the existing Kotlin topic source map or the record's prior official reading list. They improve navigation and traceability; they do not establish that every statement in this record has been checked against the cited text. Independent claim-to-source, edition/platform and editorial review remain pending.",
                "",
            ]
            replacement = "\n".join(lines)
            updated = text[:match.start()] + replacement + text[match.end():]
            path.write_text(updated, encoding="utf-8")
            changes.append({
                "path": path.relative_to(ROOT).as_posix(),
                "topic": topic_dir.name,
                "kind": kind,
                "mapped_reference_count": len(entries),
                "record_reference_count": len(combined),
                "change": "normalized official-source heading and inserted section labels from existing topic source map",
            })
    return changes


def add_publication_annotations() -> list[str]:
    changes = []
    for track_dir in sorted(p for p in LIB.iterdir() if p.is_dir()):
        for topic_dir in sorted(p for p in track_dir.iterdir() if p.is_dir()):
            for kind in KINDS:
                path = topic_dir / f"{kind}.md"
                text = path.read_text(encoding="utf-8")
                if "Publication: NOT_PUBLISHED" in text:
                    continue
                if "Status: DRAFT" not in text:
                    raise RuntimeError(f"Refusing publication annotation without DRAFT marker: {path}")
                # Insert the explicit annotation next to the existing draft state.
                updated, count = re.subn(
                    r"(?m)^Status: DRAFT\s*$",
                    "Status: DRAFT\nPublication: NOT_PUBLISHED",
                    text,
                    count=1,
                )
                if count != 1:
                    raise RuntimeError(f"Could not add publication annotation: {path}")
                path.write_text(updated, encoding="utf-8")
                changes.append(path.relative_to(ROOT).as_posix())
    return changes


def update_revision_metadata() -> None:
    manifest_path = ROOT / "content" / "library-manifest.json"
    manifest = read_json(manifest_path)
    manifest["content_revision"] = "V70_SESSION1_PUBLICATION_AND_SOURCE_TRACEABILITY_METADATA"
    manifest["generated_on"] = "2026-11-16"
    manifest["source_review_status"] += (
        " V70 closes explicit NOT_PUBLISHED annotation gaps for all 540 Markdown records and "
        "normalizes topic-specific mapped-source sections in the 24 Kotlin tutorial/interview records "
        "that previously lacked a recognized source-section marker. The existing source map is reused; "
        "claim-level verification, edition/platform review, licensing and independent editorial approval "
        "remain pending. No record is published."
    )
    manifest_path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    catalogue_path = ROOT / "content" / "source-catalogue.json"
    catalogue = read_json(catalogue_path)
    catalogue["contentRevision"] = "V70_SESSION1_PUBLICATION_AND_SOURCE_TRACEABILITY_METADATA"
    catalogue["generatedOn"] = "2026-11-16"
    catalogue["status"] = (
        "ALL_180_TOPICS_HAVE_SOURCE_CANDIDATE_LOCATIONS; V70 NORMALIZED MAPPED-SOURCE SECTIONS "
        "FOR 24 KOTLIN TUTORIAL/INTERVIEW RECORDS; INDEPENDENT CLAIM, EDITORIAL, EDITION AND LICENSING REVIEW PENDING"
    )
    catalogue_path.write_text(json.dumps(catalogue, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def main() -> None:
    kotlin_changes = update_kotlin_source_sections()
    publication_changes = add_publication_annotations()
    update_revision_metadata()
    result = {
        "operation": "Codivara Session 1 V70 publication and source traceability metadata completion",
        "baseline": "V69 Swift track completion",
        "created_on": "2026-11-16",
        "publication_annotations_added": len(publication_changes),
        "publication_annotation_paths": publication_changes,
        "kotlin_source_sections_normalized": len(kotlin_changes),
        "kotlin_source_section_changes": kotlin_changes,
        "content_records_published": 0,
        "content_status_changed": False,
        "source_review_states_promoted": 0,
        "claim_to_source_review_completed": False,
        "independent_editorial_reviews_completed": 0,
        "limitations": [
            "The 24 Kotlin sections reuse existing topic mappings and official-reading links; they are not new independent source checks.",
            "The source map's status remains review-pending; no claim-level approval is inferred.",
            "Publication remains blocked pending independent editorial, claim/source, licensing and trusted-runner gates.",
        ],
    }
    out = ROOT / "docs" / "SESSION_1_METADATA_COMPLETION_V70.json"
    out.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({
        "publication_annotations_added": result["publication_annotations_added"],
        "kotlin_source_sections_normalized": result["kotlin_source_sections_normalized"],
        "published": result["content_records_published"],
        "metadata_report": str(out.relative_to(ROOT)),
    }, indent=2))


if __name__ == "__main__":
    main()
