#!/usr/bin/env python3
"""Static safety checks for the additive DSA question-bank identity migration."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
MIGRATION = ROOT / "backend/src/main/resources/db/migration/V48__add_dsa_question_bank_identity_and_deduplication.sql"
sql = MIGRATION.read_text(encoding="utf-8")
normalized = re.sub(r"--[^\n]*", "", sql).lower()

required = {
    "dsa_problem_identities": [
        "unique key uk_dsa_problem_source_identity (source_platform, external_problem_id)",
        "rights_status", "license_name", "license_url", "copyright_holder",
        "attribution_text", "permission_reference",
        "foreign key (exercise_id) references dsa_exercises(id)",
    ],
    "dsa_problem_fingerprints": [
        "unique key uk_dsa_problem_fingerprint (fingerprint_type, fingerprint_sha256)",
        "normalization_version", "foreign key (exercise_id) references dsa_exercises(id)",
    ],
    "dsa_problem_duplicate_reviews": [
        "unique key uk_dsa_duplicate_candidate_key (candidate_key)",
        "review_status", "matched_exercise_id",
    ],
    "dsa_problem_import_batches": [
        "unique key uk_dsa_problem_import_batch_key (batch_key)",
        "batch_status", "summary_json",
    ],
}
errors = []
for table, fragments in required.items():
    if not re.search(rf"create\s+table\s+{table}\s*\(", normalized):
        errors.append(f"Missing additive table: {table}")
    for fragment in fragments:
        if fragment not in normalized:
            errors.append(f"{table}: missing contract: {fragment}")
if re.search(r"\b(insert\s+into|update|delete\s+from)\s+dsa_exercises\b", normalized):
    errors.append("Migration must not mutate existing DSA exercise content.")
if re.search(r"\binsert\s+into\s+dsa_problem_(identities|fingerprints|duplicate_reviews|import_batches)\b", normalized):
    errors.append("Migration must not seed identity, fingerprint, review, or batch records.")
if " on delete cascade" not in normalized or " on delete set null" not in normalized:
    errors.append("Expected foreign-key cleanup/preservation behavior is missing.")
if errors:
    print("\n".join(f"ERROR: {error}" for error in errors))
    sys.exit(1)
print("DSA question-bank V48 schema contract: all checks passed.")
