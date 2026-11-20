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

SERVICE = (ROOT / "backend/src/main/java/com/backendatlas/dsa/DsaQuestionBankService.java").read_text(encoding="utf-8")
CONTROLLER = (ROOT / "backend/src/main/java/com/backendatlas/dsa/DsaQuestionBankAdminController.java").read_text(encoding="utf-8")
SECURITY = (ROOT / "backend/src/main/java/com/backendatlas/config/SecurityConfig.java").read_text(encoding="utf-8")
RIGHTS_MIGRATION = (ROOT / "backend/src/main/resources/db/migration/V49__preserve_dsa_candidate_rights_metadata.sql").read_text(encoding="utf-8").lower()
SEMANTIC_MIGRATION = (ROOT / "backend/src/main/resources/db/migration/V50__add_dsa_problem_semantic_signatures.sql").read_text(encoding="utf-8").lower()
URL_MIGRATION = (ROOT / "backend/src/main/resources/db/migration/V51__enforce_dsa_canonical_url_identity.sql").read_text(encoding="utf-8").lower()
IDENTITY_REVIEW_MIGRATION = (ROOT / "backend/src/main/resources/db/migration/V52__record_dsa_identity_rights_review_notes.sql").read_text(encoding="utf-8").lower()
TEST = (ROOT / "backend/src/test/java/com/backendatlas/dsa/DsaQuestionBankServiceTest.java").read_text(encoding="utf-8")
FRONTEND_PAGE = (ROOT / "frontend/src/pages/DsaQuestionBankAdminPage.tsx").read_text(encoding="utf-8")
APP_ROUTER = (ROOT / "frontend/src/App.tsx").read_text(encoding="utf-8")
ADMIN_STUDIO = (ROOT / "frontend/src/pages/AdminPage.tsx").read_text(encoding="utf-8")
intake_contracts = {
    "admin namespace is role-protected": '@RequestMapping("/api/admin/dsa/question-bank")' in CONTROLLER and '.requestMatchers("/api/admin/**").hasRole("ADMIN")' in SECURITY,
    "metadata dry-run, identity, duplicate-review and semantic routes exist": '@PostMapping("/batches/dry-run")' in CONTROLLER and '@GetMapping("/duplicate-reviews")' in CONTROLLER and '@PostMapping("/duplicate-reviews/{reviewId}/decision")' in CONTROLLER and '@PostMapping("/semantic-signatures/{exerciseId}")' in CONTROLLER and '@PostMapping("/identities/{exerciseId}")' in CONTROLLER,
    "batch replay is checked before batch insertion": SERVICE.index("FROM dsa_problem_import_batches WHERE batch_key=?") < SERVICE.index("INSERT INTO dsa_problem_import_batches"),
    "exact source ID, canonical URL and fingerprint matching exist": "WHERE i.source_platform=? AND i.external_problem_id=?" in SERVICE and "WHERE i.canonical_url=?" in SERVICE and "fingerprint_type='STATEMENT' AND fingerprint_sha256=?" in SERVICE and "uk_dsa_problem_canonical_url" in URL_MIGRATION,
    "normalized title matching checks every existing exercise": "normalizeTitle(title)" in SERVICE and "SELECT id, title FROM dsa_exercises" in SERVICE and "titleIndex.get(candidate.normalizedTitle())" in SERVICE,
    "candidate count and fingerprint are bounded": "MAX_CANDIDATES = 100" in SERVICE and 'fingerprint.matches("[a-f0-9]{64}")' in SERVICE,
    "candidate and license URLs require HTTPS": 'url.startsWith("https://")' in SERVICE and 'licenseUrl.startsWith("https://")' in SERVICE,
    "rights and attribution metadata are retained": all(x in RIGHTS_MIGRATION for x in ["candidate_rights_status", "candidate_license_name", "candidate_license_url", "candidate_copyright_holder", "candidate_attribution_text", "candidate_permission_reference"]),
    "semantic signature table and candidate fields are additive": all(x in SEMANTIC_MIGRATION for x in ["create table dsa_problem_semantic_signatures", "semantic_sha256", "algorithmic_intent", "input_output_signature", "constraints_signature", "solution_pattern", "review_notes"]) and "candidate_semantic_sha256" in SEMANTIC_MIGRATION,
    "review decision requires notes and pending-only transition": "notes.length() < 12" in SERVICE and "WHERE id=? AND review_status='PENDING'" in SERVICE,
    "intake does not mutate or publish exercise content": not re.search(r"\b(insert\s+into|update|delete\s+from)\s+dsa_exercises\b", SERVICE, re.I),
    "semantic and source identity registration workflows are implemented": "SEMANTIC_SIGNATURE" in SERVICE and "registerSemanticSignature" in SERVICE and "registerSourceIdentity" in SERVICE,
    "source identities require cleared rights, reviewer attribution and audit notes": "A source identity can only be registered after rights are cleared" in SERVICE and "reviewed_by, reviewed_at, rights_review_notes" in SERVICE and "rights_review_notes" in IDENTITY_REVIEW_MIGRATION,
    "admin UI is routed and linked from the admin studio": "DsaQuestionBankAdminPage" in APP_ROUTER and 'path="admin/dsa-question-bank"' in APP_ROUTER and "/admin/dsa-question-bank" in ADMIN_STUDIO,
    "admin UI supports dry-run, rights registration, review decisions and semantic registration": all(x in FRONTEND_PAGE for x in ["/batches/dry-run", "/duplicate-reviews/", "/semantic-signatures/", "/identities/", "CONFIRMED_DUPLICATE", "DISTINCT", "REJECTED"]),
    "tests cover replay, rights, semantic review and normalization": all(x in TEST for x in ["replayingBatchKey", "invalidFingerprint", "duplicateReviewDecision", "normalizesPlatformPrefixes", "licensedCandidateRequiresLicenseEvidence", "restrictedCandidateCannotPersistStatementFingerprint", "partialSemanticSignatureIsRejected", "semanticSignatureRegistrationIsReviewedAndUnique", "sourceIdentityRegistrationRequiresRightsEvidence", "sourceIdentityCannotBeRegisteredWithUnclearRights"]),
}
for name, ok in intake_contracts.items():
    if not ok:
        errors.append(f"Intake contract failed: {name}")

if errors:
    print("\n".join(f"ERROR: {error}" for error in errors))
    sys.exit(1)
print("DSA question-bank V48–V52 schema and intake contracts: all checks passed.")
