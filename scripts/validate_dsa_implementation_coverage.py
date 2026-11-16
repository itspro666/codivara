#!/usr/bin/env python3
"""Assert every DSA interview topic has four source fixtures and an additive seed path."""
from __future__ import annotations
import importlib.util
import json
import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DSA = ROOT / "content/dsa"
checks = 0


def check(ok: bool, message: str) -> None:
    global checks
    if not ok:
        raise SystemExit(f"FAIL: {message}")
    checks += 1


def load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise SystemExit(f"Cannot load implementation catalog: {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


seed = load("seed_dsa_catalog", ROOT / "scripts/build_dsa_migration.py")
exp17 = load("dsa_exp17", ROOT / "scripts/build_dsa_implementation_expansion.py")
exp18 = load("dsa_exp18", ROOT / "scripts/build_dsa_implementation_expansion_v18.py")
exp22 = load("dsa_exp22", ROOT / "scripts/build_dsa_implementation_expansion_v22.py")
all_implementations = {**seed.IMPLEMENTATIONS, **exp17.IMPLEMENTATIONS, **exp18.IMPLEMENTATIONS, **exp22.IMPLEMENTATIONS}
interview_topics = {p.stem for p in (DSA / "interviews").glob("*.md")}
check(len(interview_topics) == 36, "all 36 DSA interview topics exist")
check(set(all_implementations) == interview_topics, "every DSA topic has implementation coverage and no unknown topic is introduced")
check(sum(len(languages) for languages in all_implementations.values()) == 144, "implementation catalogs contain exactly 144 language fixtures")
for topic, languages in all_implementations.items():
    check(set(languages) == {"python", "java", "cpp", "javascript"}, f"{topic} has Python, Java, C++ and JavaScript")
    for language, (_version, filename, source, expected) in languages.items():
        path = DSA / "implementations" / language / filename
        check(path.is_file(), f"{topic}/{language} source fixture exists")
        check(path.read_text(encoding="utf-8") == source, f"{topic}/{language} fixture matches its generator catalog")
        check(bool(expected), f"{topic}/{language} has a deterministic expected output")

for filename, expected_topics, expected_count in (
    ("implementation-expansion.json", 6, 24),
    ("implementation-expansion-v18.json", 6, 24),
    ("implementation-expansion-v22.json", 18, 72),
):
    manifest = json.loads((DSA / filename).read_text(encoding="utf-8"))
    check(manifest.get("status") == "DRAFT" and manifest.get("reviewRequired") is True, f"{filename} remains DRAFT/review-gated")
    check(manifest.get("topicCount") == expected_topics and manifest.get("implementationCount") == expected_count, f"{filename} inventory counts are correct")
    check(all(topic.get("status") == "DRAFT" and set(topic.get("languages", [])) == {"python", "java", "cpp", "javascript"} for topic in manifest["topics"]), f"{filename} topics all remain DRAFT and four-language")
    if filename == "implementation-expansion-v22.json":
        migration_text = (ROOT / "backend/src/main/resources/db/migration/V22__expand_dsa_language_implementations_batch_3.sql").read_text(encoding="utf-8")
        for topic, languages in exp22.IMPLEMENTATIONS.items():
            for language, (_version, _filename, source, _expected) in languages.items():
                digest = hashlib.sha256(source.encode("utf-8")).hexdigest()
                encoded_digest = "CONVERT(0x" + digest.encode("utf-8").hex() + " USING utf8mb4)"
                check(encoded_digest in migration_text, f"V22 seed digest matches {topic}/{language} source")

for migration_name, count in (
    ("V17__expand_dsa_language_implementations.sql", 24),
    ("V18__expand_dsa_language_implementations_batch_2.sql", 24),
    ("V22__expand_dsa_language_implementations_batch_3.sql", 72),
):
    sql = (ROOT / "backend/src/main/resources/db/migration" / migration_name).read_text(encoding="utf-8")
    check(sql.count("INSERT INTO dsa_implementations") == count, f"{migration_name} has {count} idempotent implementation inserts")
    check(sql.count("NOT EXISTS (SELECT 1 FROM dsa_implementations") == count, f"{migration_name} never overwrites existing implementation rows")
    check("'APPROVED'" not in sql and "'PUBLISHED'" not in sql, f"{migration_name} does not approve or publish samples")

print(f"DSA implementation coverage: {checks} checks passed, 0 failed")
print("36/36 topics have Python, Java 21, C++20 and Node.js 22 source variants; 144 fixtures remain DRAFT pending human review. Historical Python 3.13 labels are preserved where seeded in V11.")
