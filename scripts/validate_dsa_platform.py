#!/usr/bin/env python3
"""Static policy and inventory checks for the additive DSA learning platform."""
from __future__ import annotations

import importlib.util
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
checks = 0


def require(path: str, fragment: str, reason: str) -> None:
    global checks
    content = (ROOT / path).read_text(encoding="utf-8")
    if fragment not in content:
        raise SystemExit(f"FAIL: {reason}: missing {fragment!r} in {path}")
    checks += 1


def forbid(path: str, fragment: str, reason: str) -> None:
    global checks
    content = (ROOT / path).read_text(encoding="utf-8")
    if fragment in content:
        raise SystemExit(f"FAIL: {reason}: unexpected {fragment!r} in {path}")
    checks += 1


seed_path = ROOT / "scripts/build_dsa_migration.py"
spec = importlib.util.spec_from_file_location("codivara_dsa_seed", seed_path)
if spec is None or spec.loader is None:
    raise SystemExit("FAIL: Could not import DSA curriculum source data")
seed = importlib.util.module_from_spec(spec)
spec.loader.exec_module(seed)

expansion_path = ROOT / "scripts/build_dsa_content_expansion.py"
expansion_spec = importlib.util.spec_from_file_location("codivara_dsa_expansion", expansion_path)
if expansion_spec is None or expansion_spec.loader is None:
    raise SystemExit("FAIL: Could not import the DSA curriculum expansion manifest")
expansion = importlib.util.module_from_spec(expansion_spec)
expansion_spec.loader.exec_module(expansion)

expected_counts = {
    "categories": (len(seed.CATEGORIES), 8),
    "topics": (len(seed.TOPICS), 36),
    "lessons": (len(seed.LESSONS) + len(expansion.LESSONS), 36),
    "exercises": (sum(len(items) for items in seed.EXERCISES.values()) + sum(len(items) for items in expansion.EXERCISES.values()), 72),
    "interview questions": (len(seed.INTERVIEWS) + len(expansion.INTERVIEWS), 36),
    "language implementations": (sum(len(items) for items in seed.IMPLEMENTATIONS.values()), 24),
}
for label, (actual, expected) in expected_counts.items():
    if actual != expected:
        raise SystemExit(f"FAIL: DSA inventory expected {expected} {label}, found {actual}")
    checks += 1

import json
inventory = json.loads((ROOT / "content/dsa/inventory.json").read_text(encoding="utf-8"))
if (inventory.get("lessonDraftCount") != 36 or inventory.get("publishedLessonCount") != 0 or
    inventory.get("exerciseCount") != 72 or inventory.get("interviewQuestionCount") != 36 or
    inventory.get("lessonPublicationStatus") != "DRAFT" or inventory.get("sourceReviewStatus") != "PENDING" or
    inventory.get("sourceCandidateCount") != 36 or inventory.get("visualTraceCount") != 36 or
    inventory.get("lastMigration") != "V13__expand_dsa_curriculum.sql"):
    raise SystemExit("FAIL: DSA inventory must report all 36 lesson drafts, 72 exercises, 36 interview prompts and zero published lessons")
checks += 1
for folder, expected in (("lessons", 36), ("exercises", 72), ("interviews", 36)):
    files = sorted((ROOT / "content/dsa" / folder).glob("*.md"))
    if len(files) != expected:
        raise SystemExit(f"FAIL: expected {expected} DSA {folder} Markdown source files, found {len(files)}")
    if any("status: DRAFT" not in file.read_text(encoding="utf-8") for file in files):
        raise SystemExit(f"FAIL: every DSA {folder} source file must be clearly marked DRAFT")
    checks += 1

if len({item[1] for item in seed.TOPICS}) != len(seed.TOPICS):
    raise SystemExit("FAIL: DSA topic slugs are not unique")
checks += 1
if not set(seed.LESSONS).issubset({item[1] for item in seed.TOPICS}):
    raise SystemExit("FAIL: DSA lesson refers to an unknown topic")
checks += 1
if not set(seed.EXERCISES).issubset({item[1] for item in seed.TOPICS}):
    raise SystemExit("FAIL: DSA exercise refers to an unknown topic")
checks += 1
if not set(seed.INTERVIEWS).issubset({item[1] for item in seed.TOPICS}):
    raise SystemExit("FAIL: DSA interview record refers to an unknown topic")
checks += 1

migration = "backend/src/main/resources/db/migration/V11__add_dsa_learning_platform.sql"
migration_sql = (ROOT / migration).read_text(encoding="utf-8")
for table in (
    "dsa_categories", "dsa_topics", "dsa_lessons", "dsa_implementations",
    "dsa_exercises", "dsa_interview_questions", "dsa_sources",
    "dsa_user_topic_progress", "dsa_user_exercise_attempts",
):
    require(migration, f"CREATE TABLE {table}", f"DSA schema table {table} is present")
for field in (
    "editorial_reviewed_by", "editorial_reviewed_at", "source_review_status",
    "reviewed_by", "reviewed_at", "code_sha256", "verification_status",
):
    require(migration, field, f"DSA review/provenance field {field} is present")
for table in ("dsa_lessons", "dsa_exercises", "dsa_interview_questions", "dsa_implementations"):
    section = migration_sql.split(f"CREATE TABLE {table} (", 1)[1].split(") ENGINE=InnoDB;", 1)[0]
    if "DEFAULT 'DRAFT'" not in section or "INSERT INTO " + table not in migration_sql:
        raise SystemExit(f"FAIL: {table} must preserve draft-first publication")
    checks += 1
for forbidden in ("DROP TABLE", "TRUNCATE TABLE", "DELETE FROM", "ALTER TABLE app_users"):
    forbid(migration, forbidden, "DSA migration must be additive and non-destructive")
sql_without_comments = "\n".join(line for line in migration_sql.splitlines() if not line.lstrip().startswith("--"))
if sql_without_comments.count(";") < 100 or sql_without_comments.count(";") != sum(1 for line in sql_without_comments.splitlines() if line.rstrip().endswith(";")):
    raise SystemExit("FAIL: V11 SQL statement boundaries are incomplete or unexpected")
checks += 1
forbid(migration, "TRUSTED_RUNNER_PASSED", "local fixture checks must not be mislabeled as trusted-runner evidence")
require("scripts/build_dsa_migration.py", "LOCAL_TEST_PASSED", "local sample checks are accurately classified")
require("scripts/build_dsa_migration.py", "ISOLATED_BUILD_ENV", "local evidence provenance is recorded")

v13 = "backend/src/main/resources/db/migration/V13__expand_dsa_curriculum.sql"
v13_sql = (ROOT / v13).read_text(encoding="utf-8")

# Keep generated complexity labels within the widths declared by V11. MySQL 8.4
# strict mode rejects overlong seed values instead of silently truncating them.
complexity_widths = {"best": 120, "average": 120, "worst": 120, "space": 160}
for label, lessons in (("V2", seed.LESSONS), ("V13", expansion.LESSONS)):
    for slug, lesson in lessons.items():
        for field, width in complexity_widths.items():
            value = str(lesson.get(field, ""))
            if len(value) > width:
                raise SystemExit(
                    f"FAIL: {label} DSA lesson {slug} {field} complexity exceeds VARCHAR({width}): {len(value)} characters"
                )
            checks += 1
for table, expected in (("dsa_lessons", 24), ("dsa_sources", 24), ("dsa_exercises", 48), ("dsa_interview_questions", 24)):
    found = v13_sql.count("INSERT INTO " + table)
    if found != expected:
        raise SystemExit(f"FAIL: V13 expected {expected} inserts into {table}, found {found}")
    checks += 1
if v13_sql.count(";") != 120 or any(not line.rstrip().endswith(";") for line in v13_sql.splitlines() if line.startswith("INSERT INTO ")):
    raise SystemExit("FAIL: V13 must contain 120 complete additive insert statements")
checks += 1
for forbidden in ("DROP TABLE", "TRUNCATE TABLE", "DELETE FROM", "UPDATE dsa_", "TRUSTED_RUNNER_PASSED", "EDITORIALLY_REVIEWED"):
    forbid(v13, forbidden, "V13 must only add unapproved DRAFT curriculum content")
require(v13, "0x535445505f5452414345", "new draft lessons have data-backed visual traces")
if inventory.get("topicCount") != 36 or len(inventory.get("topics", [])) != 36 or any(t.get("lessonPublished") for t in inventory.get("topics", [])):
    raise SystemExit("FAIL: DSA topic inventory is incomplete or marks lessons published")
checks += 1
for slug, lesson in expansion.LESSONS.items():
    visual = lesson.get("visual")
    frames = visual.get("frames") if isinstance(visual, dict) else None
    if not isinstance(frames, list) or len(frames) < 3 or any(not isinstance(f, dict) or not f.get("title") or not f.get("detail") or not (f.get("items") or f.get("values")) for f in frames):
        raise SystemExit(f"FAIL: DSA topic {slug} has an incomplete STEP_TRACE frame set")
    checks += 1
    lesson_file = ROOT / "content/dsa/lessons" / f"{slug}.md"
    exercise_files = [ROOT / "content/dsa/exercises" / f"{slug}-{i}.md" for i in (1, 2)]
    interview_file = ROOT / "content/dsa/interviews" / f"{slug}.md"
    if not all(path.is_file() for path in [lesson_file, *exercise_files, interview_file]):
        raise SystemExit(f"FAIL: DSA topic {slug} is missing a generated draft resource")
    lesson_text = lesson_file.read_text(encoding="utf-8")
    if "source_review: PENDING" not in lesson_text or "## Complexity analysis" not in lesson_text or "## Correctness invariant" not in lesson_text:
        raise SystemExit(f"FAIL: DSA lesson {slug} is missing draft provenance, complexity or invariant sections")
    for exercise_file in exercise_files:
        exercise_text = exercise_file.read_text(encoding="utf-8")
        if "status: DRAFT" not in exercise_text or "## Sample input" not in exercise_text or "## Expected sample output" not in exercise_text or "## Guided solution (DRAFT)" not in exercise_text:
            raise SystemExit(f"FAIL: DSA exercise draft {exercise_file.name} is incomplete")
    interview_text = interview_file.read_text(encoding="utf-8")
    if "## Short answer" not in interview_text or "## Detailed discussion" not in interview_text or "## Follow-up prompts" not in interview_text:
        raise SystemExit(f"FAIL: DSA interview draft {slug} is incomplete")
    checks += 1

# Independently recompute two error-prone sample contracts (prefix-sum counting and
# frequency tie-breaking) rather than trusting the authored sample-output string.
subarray_sample = expansion.EXERCISES["prefix-sums"][1]
subarray_lines = subarray_sample[6].splitlines()
header = [int(value) for value in subarray_lines[0].split()]
arr = [int(value) for value in subarray_lines[1].split()]
k = header[1]
subarray_count = sum(1 for left in range(len(arr)) for right in range(left, len(arr)) if sum(arr[left:right + 1]) == k)
if f"{subarray_count}\n" != subarray_sample[7]:
    raise SystemExit("FAIL: prefix-sum sample output does not match an independent brute-force count")
checks += 1
frequency_sample = expansion.EXERCISES["frequency-counting"][1]
frequency_lines = frequency_sample[6].splitlines()
frequency_header = [int(value) for value in frequency_lines[0].split()]
frequency_values = [int(value) for value in frequency_lines[1].split()]
from collections import Counter
ranked = sorted(Counter(frequency_values).items(), key=lambda item: (-item[1], item[0]))[:frequency_header[1]]
frequency_expected = " ".join(str(value) for value, _ in ranked) + "\n"
if frequency_expected != frequency_sample[7]:
    raise SystemExit("FAIL: top-k frequency sample output violates the documented tie-break ordering")
checks += 1
if sum(len(items) for items in expansion.EXERCISES.values()) != 48 or any(not e[6].strip() or not e[7].strip() for items in expansion.EXERCISES.values() for e in items):
    raise SystemExit("FAIL: all 48 new exercise drafts must include non-empty sample input and expected output")
checks += 1

service = "backend/src/main/java/com/backendatlas/dsa/DsaService.java"
for fragment, reason in [
    ("status='PUBLISHED' AND verification_status='TRUSTED_RUNNER_PASSED'", "public implementations require trusted-runner success"),
    ("hasVerifiedSources(topicId)", "source review is a publication prerequisite"),
    ("editorial_status='EDITORIALLY_REVIEWED'", "editorial review is a publication prerequisite"),
    ("editorial_reviewed_by IS NOT NULL AND editorial_reviewed_at IS NOT NULL", "editorial review audit identity and time are required"),
    ("reviewed_by IS NOT NULL AND reviewed_at IS NOT NULL", "source review audit identity and time are required"),
    ("SELF_REPORTED_ATTEMPTED", "exercise attempts are accurately classified as self-reported"),
    ("Record an attempt before revealing the guided solution.", "solutions are gated behind an attempt"),
    ("WHERE user_id=?", "learner progress is user-scoped"),
    ("lesson_completed=VALUES(lesson_completed)", "progress completion flag follows the current progress status"),
    ("AND e.status='PUBLISHED'", "exercise attempt history excludes unpublished exercises"),
]:
    require(service, fragment, reason)

admin_controller = "backend/src/main/java/com/backendatlas/dsa/DsaAdminController.java"
for fragment, reason in [
    ('@RequestMapping("/api/admin/dsa")', "DSA review endpoints are under the admin route"),
    ("/sources/{sourceId}/review", "manual source review endpoint exists"),
    ("/editorial-review", "editorial review endpoint exists"),
    ("/topics/{slug}/publish", "publication requires a dedicated admin action"),
]:
    require(admin_controller, fragment, reason)
require("backend/src/main/java/com/backendatlas/config/SecurityConfig.java", '.requestMatchers("/api/admin/**").hasRole("ADMIN")', "admin DSA endpoints use existing admin authorization")
require("backend/src/main/java/com/backendatlas/config/SecurityConfig.java", '.requestMatchers(HttpMethod.GET, "/api/dsa/categories", "/api/dsa/topics").permitAll()', "DSA category and topic outlines remain public")
for fragment, reason in [
    ('"/api/dsa/topics/*"', "detailed DSA topic lessons require authentication"),
    ('"/api/dsa/exercises/*/judge-config"', "DSA judge configuration requires authentication"),
]:
    forbid("backend/src/main/java/com/backendatlas/config/SecurityConfig.java", fragment, reason)

for path, fragments in {
    "frontend/src/App.tsx": ['path="dsa"', 'path="dsa/:slug"'],
    "frontend/src/components/AppLayout.tsx": ["label: 'DSA roadmap'", "'/dsa': 'Data structures & algorithms'"],
    "frontend/src/components/DsaVisualizer.tsx": ["BINARY_SEARCH", "TWO_POINTERS", "BUBBLE_SORT", "COMPLEXITY_GROWTH", "RECURSION_TREE", "STEP_TRACE", "function StepTrace"],
    "frontend/src/pages/DsaTopicPage.tsx": ["I attempted this in my IDE", "editorial-review", "Record manual source review", "trusted-runner", "Visual trace preview"],
    "frontend/src/pages/SearchPage.tsx": ["DSA_TOPIC", "value: 'DSA'"],
}.items():
    for fragment in fragments:
        require(path, fragment, f"frontend DSA feature contract {fragment}")

require(".github/workflows/ci.yml", "python scripts/verify_dsa_implementations.py", "CI executes all language-specific DSA samples")
require(".github/workflows/ci.yml", "python scripts/validate_dsa_platform.py", "CI validates DSA publication and schema contracts")
require("scripts/ci_docker_integration.py", "authenticated DSA catalog hides unpublished lessons and exercises", "Docker integration checks DSA draft privacy")
require("scripts/ci_docker_integration.py", "DSA practice and learner data reject unauthenticated requests", "Docker integration checks account-required DSA practice endpoints")
require("scripts/ci_docker_integration.py", "unauthenticated user cannot view reviewed judge contract", "Docker integration checks judge configuration authentication")
require("scripts/ci_docker_integration.py", "DSA source review and editorial publication gates", "Docker integration checks DSA review gates")
require("scripts/ci_docker_integration.py", "DSA progress and self-reported attempts are account-scoped", "Docker integration checks DSA learner state")
require("scripts/ci_docker_integration.py", "progress reset left a contradictory completion flag", "Docker integration checks progress state transitions")
require("scripts/ci_docker_integration.py", "exercise attempts or submission aggregates leaked across user accounts", "Docker integration checks attempt and judge-submission privacy")

print(f"Codivara DSA static contracts: {checks} passed, 0 failed")
print("This validates source structure and policy only; Maven/MySQL/Docker runtime tests remain separate.")
