# DSA Judge-Based Mastery Feedback — V46

## Scope

V46 enhances the existing DSA topic exercise-history response and topic page. It does not introduce another progress table, scoring engine, endpoint or learning module.

## Learner feedback

- The topic exercise section summarizes how many published exercises have at least one accepted judge submission and how many have completed judge submissions.
- Each exercise displays its latest completed judge verdict and accepted-submission count.
- Non-accepted results suggest reviewing constraints, boundary cases and the attempted approach; accepted results prompt complexity and edge-case explanation.
- The UI explicitly states that IDE practice logs, topic completion and judge outcomes are separate signals. A failed submission is not converted into a mastery mark.

## Data and privacy

- Aggregates are calculated from `dsa_code_submissions` and scoped by the authenticated user ID and exercise ID.
- The existing `GET /api/dsa/topics/{slug}/exercise-attempts` response is extended; no new endpoint is introduced.
- Existing self-reported records remain left-joined independently, so exercises with judge history but no IDE attestation are still represented.
- Runner infrastructure failures (`RUNNER_ERROR`, `RUNNER_UNAVAILABLE`) are excluded from learner performance counts and latest learning verdicts.
- No source code, hidden testcase data or additional personal data is exposed.
- No database migration is required.

## Validation

The DSA practice feedback validator now includes the V46 aggregation, account-scoping, infrastructure-failure exclusion, semantics and responsive/accessibility checks. This static validator does not replace Maven/JUnit, MySQL/Flyway integration, a full frontend typecheck/build or authenticated browser testing.
