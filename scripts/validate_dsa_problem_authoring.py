#!/usr/bin/env python3
"""Static safety contracts for the isolated DSA problem-authoring workflow."""
from pathlib import Path
import re
import sys

root = Path(__file__).resolve().parents[1]
migration = (root / "backend/src/main/resources/db/migration/V53__add_dsa_problem_authoring_drafts.sql").read_text(encoding="utf-8").lower()
service = (root / "backend/src/main/java/com/backendatlas/dsa/DsaProblemAuthoringService.java").read_text(encoding="utf-8")
controller = (root / "backend/src/main/java/com/backendatlas/dsa/DsaProblemAuthoringAdminController.java").read_text(encoding="utf-8")
errors = []
for token in ["create table dsa_problem_authoring_drafts", "unique key uk_dsa_authoring_review", "unique key uk_dsa_authoring_candidate", "statement_markdown", "constraints_json", "examples_json", "hints_json", "editorial_markdown", "starter_code_json", "reference_solutions_json", "testcase_suites_json", "tags_json", "content_reviewed_by", "tests_verified_by", "approved_by"]:
    if token not in migration:
        errors.append(f"V53 missing {token}")
if re.search(r"\b(insert\s+into|update|delete\s+from)\s+dsa_exercises\b", service, re.I):
    errors.append("Authoring service must never mutate learner-visible exercises.")
if re.search(r"\b(insert\s+into|update|delete\s+from)\s+dsa_exercise_(judge_configs|test_cases)\b", service, re.I):
    errors.append("Authoring service must never configure or approve judge assets.")
for token in ['"DISTINCT"', '"NO_MATCH"', '"LICENSED","PERMISSIONED","USER_OWNED"', '"CONTENT_REVIEWED"', '"TEST_VERIFIED"', '"APPROVED"', 'Set.of("java","python","cpp","javascript")']:
    if token not in service:
        errors.append(f"Authoring service missing gate: {token}")
for token in ['@RequestMapping("/api/admin/dsa/problem-authoring")', '@PostMapping("/from-candidate/{reviewId}")', '@PutMapping("/{draftId}/content")', '@PostMapping("/{draftId}/review")']:
    if token not in controller:
        errors.append(f"Admin controller missing route: {token}")
if errors:
    print("\n".join("ERROR: " + item for item in errors))
    sys.exit(1)
print("DSA problem-authoring V53 safety contracts: all checks passed.")
