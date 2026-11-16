# Interview Readiness Overview

The authenticated `/interview-readiness` page combines existing account-scoped Codivara signals into a practical preparation snapshot. It introduces no new backend endpoint or database migration.

## Inputs

- `GET /api/learning/dashboard`: question-bank and quiz summary.
- `GET /api/learning/progress/summary`: learner concept mastery and revision counts.
- `GET /api/learning/recommendations?limit=5`: next topic actions.
- `GET /api/learning/interview-journal/summary`: planned/completed sessions, average self-rated confidence and next scheduled interview.
- `GET /api/dsa/progress`: learner's tracked DSA topic progress.
- `GET /api/learning/quiz-history`: recorded quiz attempts.

The page loads these independently with partial-failure handling. A failure in one signal does not hide all the other available dimensions.

## Readiness pulse semantics

The displayed pulse is the simple arithmetic mean of the available dimensions:
- Concept mastery: mastered concepts divided by all tracked concepts (`GOT_IT`, `LEARNING`, `REVIEW`).
- Quiz performance: lifetime average quiz score, only after at least one quiz attempt.
- DSA completion: completed tracked DSA topics divided by all tracked DSA topics.
- Interview confidence: average recorded confidence rating scaled from 1–5 to 0–100, only when completed interviews have confidence data.

Dimensions without a usable baseline are omitted from the average rather than treated as zero. The UI displays an explicit no-data state for individual dimensions.

This is a descriptive learning indicator, not a hiring prediction, standardized assessment, or claim about actual interview performance. It should be interpreted alongside the underlying counts and the learner's own reflections.

## Security and operations

All source APIs are authenticated and use the signed-in account's records. The readiness page is inside the existing authenticated application route tree. No personal readiness score is stored; it is derived on demand from existing data. No schema change is required.

## Verification boundary

The CI static contract validator checks route/navigation registration, endpoint wiring, readiness arithmetic semantics, partial-failure behavior, explanatory copy, dark mode and responsive styles. It does not replace full frontend dependency-aware typecheck/build, authenticated browser E2E or backend integration tests.
