#!/usr/bin/env python3
"""Static contract checks for metadata-only DSA question intake and duplicate review."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
SERVICE = (ROOT / "backend/src/main/java/com/backendatlas/dsa/DsaQuestionBankService.java").read_text(encoding="utf-8")
CONTROLLER = (ROOT / "backend/src/main/java/com/backendatlas/dsa/DsaQuestionBankAdminController.java").read_text(encoding="utf-8")
SECURITY = (ROOT / "backend/src/main/java/com/backendatlas/config/SecurityConfig.java").read_text(encoding="utf-8")
MIGRATION = (ROOT / "backend/src/main/resources/db/migration/V49__preserve_dsa_candidate_rights_metadata.sql").read_text(encoding="utf-8").lower()
TEST = (ROOT / "backend/src/test/java/com/backendatlas/dsa/DsaQuestionBankServiceTest.java").read_text(encoding="utf-8")

checks = {
    "admin API is under protected /api/admin namespace": '@RequestMapping("/api/admin/dsa/question-bank")' in CONTROLLER and '.requestMatchers("/api/admin/**").hasRole("ADMIN")' in SECURITY,
    "dry-run endpoint exists": '@PostMapping("/batches/dry-run")' in CONTROLLER,
    "duplicate review queue and decision endpoints exist": '@GetMapping("/duplicate-reviews")' in CONTROLLER and '@PostMapping("/duplicate-reviews/{reviewId}/decision")' in CONTROLLER,
    "batch replay is checked before any insert": SERVICE.indexOf("FROM dsa_problem_import_batches WHERE batch_key=?") < SERVICE.indexOf("INSERT INTO dsa_problem_import_batches"),
    "batch key is database-idempotent": "UNIQUE KEY uk_dsa_problem_import_batch_key (batch_key)" in (ROOT / "backend/src/main/resources/db/migration/V48__add_dsa_question_bank_identity_and_deduplication.sql").read_text(encoding="utf-8"),
    "candidate key is database-idempotent": "UNIQUE KEY uk_dsa_duplicate_candidate_key (candidate_key)" in (ROOT / "backend/src/main/resources/db/migration/V48__add_dsa_question_bank_identity_and_deduplication.sql").read_text(encoding="utf-8"),
    "exact external identity match exists": "WHERE i.source_platform=? AND i.external_problem_id=?" in SERVICE,
    "statement fingerprint match exists": "fingerprint_type='STATEMENT' AND fingerprint_sha256=?" in SERVICE,
    "normalized title matching exists": "normalizeTitle(title)" in SERVICE and "LOWER(TRIM(title))=?" in SERVICE,
    "candidate metadata is bounded": "MAX_CANDIDATES = 100" in SERVICE and "between 1 and 100" in SERVICE,
    "HTTPS enforced for candidate and license URLs": 'url.startsWith("https://")' in SERVICE and 'licenseUrl.startsWith("https://")' in SERVICE,
    "SHA-256 fingerprints are validated": 'fingerprint.matches("[a-f0-9]{64}")' in SERVICE,
    "rights evidence is stored by additive V49 migration": all(x in MIGRATION for x in ["candidate_rights_status", "candidate_license_name", "candidate_license_url", "candidate_copyright_holder", "candidate_attribution_text", "candidate_permission_reference"]),
    "review decisions require human notes": "notes.length() < 12" in SERVICE and "reviewed_by=?" in SERVICE,
    "review transition is pending-only": "WHERE id=? AND review_status='PENDING'" in SERVICE,
    "no exercise content is imported or published": not re.search(r"\b(insert\s+into|update|delete\s+from)\s+dsa_exercises\b", SERVICE, re.I) and "publishedCount" in SERVICE,
    "candidate intake never accepts problem statement, editorial, or test content": all(x not in CONTROLLER for x in ["problemStatement", "solutionMarkdown", "testCases", "hiddenTests"]),
    "tests cover replay, invalid fingerprint, decisions, and title normalization": all(x in TEST for x in ["replayingBatchKey", "invalidFingerprint", "duplicateReviewDecision", "normalizesPlatformPrefixes"]),
}
failed = [name for name, ok in checks.items() if not ok]
for name, ok in checks.items():
    print(f"{'PASS' if ok else 'FAIL'}: {name}")
print(f"DSA question intake contracts: {len(checks)-len(failed)}/{len(checks)} passed")
if failed:
    sys.exit(1)
