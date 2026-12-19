# Quiz lifecycle audit

**Updated:** 2026-11-28  
**Branch:** `production/readiness-hardening`

## Scope reviewed

Static review covered quiz start/submit request DTOs, `LearningService`, `QuizSession`, `QuizSessionRepository`, quiz attempt persistence and the associated duration unit tests.

## Findings and changes

### Small published pools could create un-submittable rounds

Quiz start accepts a requested limit of 3–30, but it selects up to that limit from the currently eligible published MCQ pool. If only one or two eligible questions exist, the start endpoint can legitimately return a session containing fewer than three questions. The submit DTO previously required 3–30 answer-map entries, so the client could not submit the exact question set issued by the server.

Changed `QuizSubmitRequest.answers` to allow 1–30 entries. Submission still requires an exact key-set match against the persisted session question IDs, so this does not allow clients to omit issued questions, add arbitrary question IDs, or submit an empty answer set. Null option values remain supported for unanswered questions.

### Existing lifecycle protections observed

- Session lookup is scoped by both public session ID and authenticated user ID.
- Repository lookup uses a pessimistic write lock, and submit runs in a transaction, protecting the submitted-state check/update from concurrent duplicate submissions.
- Expired sessions are rejected before answers are processed.
- Already-submitted sessions are rejected.
- Submitted question IDs must exactly match the persisted server-issued question IDs.
- Each selected option is loaded by both option ID and question ID, preventing cross-question option substitution.
- Quiz duration is measured from the server-created session timestamp and capped at 7,200 seconds; browser-reported duration is not authoritative.
- Public question lookup at submit time rechecks published and active catalogue visibility, so content deactivated after quiz start cannot be submitted as currently public content.

## Verification status

Static source review only. No Maven tests, build, database-backed concurrency test, HTTP integration test or migration execution was run. The change remains **IMPLEMENTED_UNVERIFIED**.

## Remaining verification

- Add/execute an integration test for a one-question and two-question pool: start, submit exact question keys, and verify persistence.
- Execute concurrent duplicate-submit tests against the target MySQL dialect to verify pessimistic locking and one-attempt persistence.
- Verify JPQL active-hierarchy queries against the actual JPA mappings and MySQL schema.
- Review session retention/cleanup policy separately; do not introduce destructive cleanup without a retention requirement and migration review.
