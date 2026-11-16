#!/usr/bin/env python3
"""Static policy checks for the DSA trusted-runner submission control plane."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
checks = 0


def require(path: str, text: str, reason: str) -> None:
    global checks
    content = (ROOT / path).read_text(encoding="utf-8")
    if text not in content:
        raise SystemExit(f"FAIL: {reason}: missing {text!r} in {path}")
    checks += 1


def forbid(path: str, text: str, reason: str) -> None:
    global checks
    content = (ROOT / path).read_text(encoding="utf-8")
    if text in content:
        raise SystemExit(f"FAIL: {reason}: unexpected {text!r} in {path}")
    checks += 1


migration = "backend/src/main/resources/db/migration/V12__add_dsa_online_judge.sql"
sql = (ROOT / migration).read_text(encoding="utf-8")
for table in (
    "dsa_exercise_judge_configs", "dsa_exercise_test_cases",
    "dsa_code_submissions", "dsa_code_submission_test_results",
):
    require(migration, f"CREATE TABLE {table}", f"additive judge table {table} exists")
for fragment, reason in (
    ("DEFAULT 'DRAFT'", "test and judge configs begin in draft"),
    ("is_hidden BOOLEAN NOT NULL DEFAULT FALSE", "testcase visibility is explicit"),
    ("reviewed_by BIGINT NULL", "testcase reviewer audit exists"),
    ("reviewed_at DATETIME(6) NULL", "testcase review time exists"),
    ("UNIQUE KEY uk_dsa_submission_public_id", "submission identifiers are unique"),
    ("code_sha256 CHAR(64) NOT NULL", "submission source has a content digest"),
    ("test_case_title VARCHAR(180) NOT NULL", "historical testcase title is snapshotted"),
    ("FOREIGN KEY (user_id) REFERENCES app_users(id)", "submissions are linked to account identity"),
    ("ON DELETE CASCADE", "submission detail rows are cleaned with submission rows"),
):
    require(migration, fragment, reason)
for forbidden in ("DROP TABLE", "TRUNCATE TABLE", "DELETE FROM", "ALTER TABLE app_users", "source_code", "submitted_source"):
    forbid(migration, forbidden, "judge migration must be additive and must not retain source code")

runner = "backend/src/main/java/com/backendatlas/dsa/DsaRunnerClient.java"
for fragment, reason in (
    ("HttpClient.Redirect.NEVER", "runner redirects are disabled"),
    ('"https".equalsIgnoreCase(scheme)', "runner endpoint requires HTTPS"),
    ('"Authorization", "Bearer " + properties.getRunnerToken()', "runner authentication uses server-side bearer credentials"),
    ("MAX_RESPONSE_BYTES", "runner response size is bounded"),
    ("RunnerUnavailableException", "runner failures are classified fail-closed"),
    ("new Semaphore(concurrency, true)", "application instance has a bounded fair runner concurrency gate"),
    ("tryAcquire(250, TimeUnit.MILLISECONDS)", "runner requests fail fast when local concurrency is saturated"),
):
    require(runner, fragment, reason)
for forbidden in ("ProcessBuilder", "Runtime.getRuntime", "ProcessHandle"):
    forbid(runner, forbidden, "API service must never execute learner code locally")

service = "backend/src/main/java/com/backendatlas/dsa/DsaJudgeService.java"
for fragment, reason in (
    ("status='PUBLISHED'", "submissions require published exercises"),
    ("MAX_SOURCE_BYTES", "source payload size is capped"),
    ("indexOf('\\0')", "source rejects NUL bytes"),
    ("Boolean.TRUE.equals(test.get(\"hidden\"))", "hidden testcase result details are discarded"),
    ("hidden ? null : actualOutput", "hidden actual output is not persisted"),
    ("hidden ? null : failure", "hidden failure details are not persisted"),
    ("WHERE s.public_id=? AND s.user_id=?", "submission detail is account scoped"),
    ("WHERE exercise_id=? AND user_id=?", "submission history is account scoped"),
    ("RUNNER_UNAVAILABLE", "runner outage is not presented as a wrong answer"),
    ("DsaOutputComparator.matches", "output comparison uses an explicit deterministic policy"),
    ("OUTPUT_LIMIT_EXCEEDED", "runner output-limit verdict maps to its own learner verdict"),
    ("test_case_title AS title", "history uses the testcase title snapshot, not mutable testcase data"),
    ("Compilation failed. Review your code and try again.", "compiler diagnostics cannot retain source excerpts"),
):
    require(service, fragment, reason)

for forbidden in ("totalTestCases", "passedTestCases", "hiddenTestCases"):
    forbid(service, forbidden, "learner API must not disclose hidden-test counts")

reservation = "backend/src/main/java/com/backendatlas/dsa/DsaSubmissionReservationService.java"
for fragment, reason in (
    ("@Transactional", "rate reservation is transactional"),
    ("FOR UPDATE", "per-account submission quotas serialize across instances"),
    ("status='PUBLISHED' FOR UPDATE", "submission snapshot serializes with publication and admin edits"),
    ("CAST(enabled AS UNSIGNED)", "submission reservation rechecks enabled account state under lock"),
    ("accountStates.isEmpty()", "missing/deleted accounts fail closed as unauthorized rather than database errors"),
    ("new Reservation(id, config, cases)", "submission stores the exact reviewed config/testcase snapshot"),
    ("status='APPROVED'", "only approved testcases are executed"),
    ("cases.size() < 3", "execution requires a reviewed multi-testcase suite"),
    ("Boolean.TRUE.equals(c.get(\"hidden\"))", "hidden testcases participate in execution"),
    ("INTERVAL 1 MINUTE", "minute submission quota is enforced"),
    ("INTERVAL 1 DAY", "daily submission quota is enforced"),
    ("CODE_SUBMITTED", "online judge attempts are distinguished from self-reported attempts"),
):
    require(reservation, fragment, reason)

admin = "backend/src/main/java/com/backendatlas/dsa/DsaJudgeAdminController.java"
require(admin, '@RequestMapping("/api/admin/dsa/exercises/{exerciseId}/judge")', "judge controls are under the existing administrator route")
for fragment in ("/test-cases", "/test-cases/{testCaseId}/review", "/review"):
    require(admin, fragment, f"administrator workflow route {fragment} exists")

properties = "backend/src/main/java/com/backendatlas/dsa/DsaJudgeProperties.java"
require(properties, "runnerToken.length() < 32", "runner token has a minimum entropy-length gate")
require("backend/src/main/resources/application.yml", "JUDGE_ENABLED:false", "online judge is disabled by default")
require("backend/src/main/resources/application.yml", "max-concurrent-submissions: 4", "runner concurrency has a safe default")
require("backend/src/main/java/com/backendatlas/dsa/DsaRunnerClient.java", "6 * 1024 * 1024", "runner response envelope accounts for bounded multi-testcase JSON expansion")
require("docker-compose.yml", "JUDGE_RUNNER_TOKEN", "runner token is supplied only through runtime configuration")

controller = "backend/src/main/java/com/backendatlas/dsa/DsaJudgeController.java"
for fragment in ('/submissions', '/judge-config', 'service.submission(submissionId)'):
    require(controller, fragment, f"learner route {fragment} exists")

require("frontend/src/components/DsaJudgePanel.tsx", "Hidden tests are included in the final verdict", "learner UI explains hidden-test handling")
require("frontend/src/components/DsaJudgePanel.tsx", "32,768 bytes", "learner editor enforces the UTF-8 source-size limit")
require("frontend/src/lib/utf8Source.ts", "for (const character of value)", "source limit truncates on Unicode code-point boundaries")
require("frontend/src/components/DsaJudgeAdminPanel.tsx", "hasUnsavedTestCaseChanges", "admin testcase review is blocked when the editor has unsaved changes")
for field in ("title", "stdin", "expectedStdout", "hidden", "sortOrder"):
    require("frontend/src/lib/dsaJudgeReview.ts", f"persisted.{field} !== draft.{field}", f"admin dirty-state comparison includes {field}")
require("frontend/tests/dsaJudgeReview.test.mjs", "editing any testcase field is detected as unsaved", "admin review dirty-state has an executable regression test")
require("frontend/tests/utf8Source.test.mjs", "truncates only at complete Unicode code-point boundaries", "UTF-8 source-limit edge cases have executable tests")
require("frontend/package.json", '"test": "node --experimental-strip-types --test"', "frontend source-byte regression tests are part of the standard test script")
require(".github/workflows/ci.yml", "run: npm test", "frontend regression tests run in CI")
require("frontend/src/components/DsaJudgeAdminPanel.tsx", "Hidden testcase (never reveal input/output to learners)", "admin UI marks hidden case disclosure restriction")
require("frontend/src/components/DsaJudgeAdminPanel.tsx", "Approve & activate", "admin UI offers explicit judge activation")
require("frontend/src/components/DsaJudgeAdminPanel.tsx", "Testcase review progress", "admin UI exposes accessible testcase review status")
require("frontend/src/components/DsaJudgeAdminPanel.tsx", "approvedHiddenCases.length > 0", "activation requires at least one approved hidden testcase")
require("frontend/src/components/DsaJudgeAdminPanel.tsx", "approvedVisibleCases.length > 0", "activation requires at least one approved visible testcase")
require("frontend/src/components/DsaJudgeAdminPanel.tsx", "Not ready:", "admin UI explains unmet activation requirements")
require("frontend/src/pages/DsaTopicPage.tsx", "<DsaJudgePanel exerciseId={exercise.id}/>", "learner workspace is integrated into DSA exercises")
require("frontend/src/pages/DsaTopicPage.tsx", "<DsaJudgeAdminPanel exerciseId={item.id}/>", "admin testcase workflow is integrated into review UI")
require("backend/src/test/java/com/backendatlas/dsa/DsaOutputComparatorTest.java", "preservesLeadingWhitespaceAndInternalSpacing", "output comparator regression tests exist")
for method in (
    "handlesCrOnlyLineEndingsWithoutReorderingLines",
    "keepsUnicodeAndLeadingWhitespaceSignificant",
    "allowsEmptyOutputWithAnyLineEndingOnly",
):
    require("backend/src/test/java/com/backendatlas/dsa/DsaOutputComparatorTest.java", method, f"output comparator edge-case test {method} exists")
for method in (
    "judgeIsDisabledAndUnconfiguredByDefault",
    "requiresHttpsAndLongRunnerToken",
    "rejectsRunnerUrlsWithCredentialsQueryOrFragment",
    "normalizesNullAndWhitespaceConfiguration",
):
    require("backend/src/test/java/com/backendatlas/dsa/DsaJudgePropertiesTest.java", method, f"runner configuration policy test {method} exists")
security = "backend/src/main/java/com/backendatlas/config/SecurityConfig.java"
require(security, '.requestMatchers("/api/admin/**").hasRole("ADMIN")', "all judge administration routes require ADMIN on the backend")
privacy_tests = "backend/src/test/java/com/backendatlas/dsa/DsaJudgeServicePrivacyTest.java"
for method in (
    "draftJudgeConfigurationDoesNotExposeContractsOrSampleCases",
    "readyConfigurationQueriesOnlyApprovedVisibleSamples",
    "submissionDetailsAreAccountScopedAndOnlySelectVisibleResultRows",
    "anotherAccountsOrUnknownSubmissionIdsAreIndistinguishableAsNotFound",
):
    require(privacy_tests, method, f"judge privacy unit test {method} exists")
reservation_tests = "backend/src/test/java/com/backendatlas/dsa/DsaSubmissionReservationServiceTest.java"
for method in (
    "rejectsUnpublishedExerciseBeforeReadingJudgeConfiguration",
    "rejectsLanguageNotEnabledForTheReviewedExercise",
    "requiresAtLeastThreeApprovedCasesIncludingVisibleAndHidden",
    "serializesAccountQuotaAndPersistsOnlyApprovedCaseSnapshot",
    "enforcesPerMinuteSubmissionQuotaBeforeInsert",
    "rejectsDisabledAccountBeforeCountingQuotaOrCreatingSubmission",
    "rejectsMissingAccountWithoutLeakingAnEmptyResultDatabaseException",
    "enforcesDailyQuotaAfterThePerMinuteQuotaPasses",
    "rejectsMalformedLanguageConfigurationWithoutStartingExecution",
):
    require(reservation_tests, method, f"submission reservation security unit test {method} exists")
review_gate_tests = "backend/src/test/java/com/backendatlas/dsa/DsaJudgeReviewGateTest.java"
for method in (
    "readyRequiresAtLeastThreeApprovedCases",
    "readyRequiresAtLeastOneApprovedHiddenCase",
    "readyRequiresAtLeastOneApprovedVisibleCase",
    "reviewingATestcaseInvalidatesPreviouslyReadyJudgeConfiguration",
):
    require(review_gate_tests, method, f"administrator review-gate unit test {method} exists")
require("scripts/ci_docker_integration.py", "DSA online-judge review gates and hidden-test privacy", "CI integration asserts judge review and hidden privacy")
require("backend/src/test/java/com/backendatlas/dsa/DsaRunnerClientTest.java", "failsClosedOnRedirectAndNeverFollowsIt", "runner adapter redirects have a regression test")
require("backend/src/test/java/com/backendatlas/dsa/DsaRunnerClientTest.java", "rejectsOversizedRunnerResponsesBeforeJsonParsing", "runner adapter response limits have a regression test")
require("backend/src/test/java/com/backendatlas/dsa/DsaRunnerClientTest.java", "sendsAuthenticatedV1RequestAndParsesRunnerResult", "runner adapter protocol and authentication have a regression test")
require("scripts/ci_docker_integration.py", "Hidden testcase metadata or result leaked into owner submission history", "Docker integration asserts hidden history privacy")
require("scripts/ci_docker_integration.py", "another account cannot retrieve submission history by public ID", "Docker integration asserts submission ownership")
require("docs/CODE_JUDGE_RUNNER_CONTRACT.md", "Containerization alone is not a complete hostile-code sandbox.", "runner documentation avoids claiming container-only isolation")
require("docs/DSA_LEARNING_PLATFORM.md", "trusted external runner", "DSA documentation distinguishes adapter from deployed sandbox")
require(".github/workflows/ci.yml", "python scripts/validate_dsa_code_judge.py", "online judge privacy/static validator runs in CI")
require(".github/workflows/ci.yml", "runner-validation:", "isolated runner service and toolchain suite runs in CI")

print(f"Codivara DSA code-judge static contracts: {checks} passed, 0 failed")
print("This is static contract validation only; trusted-runner and runtime sandbox verification remain pending.")
