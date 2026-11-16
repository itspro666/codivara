# Codivara V39 session checkpoint

Starting baseline: V38 cumulative project ZIP.

## Added
- Personal Study Plan workspace and navigation.
- Daily goals: 1–100 quiz questions and 5–360 practice minutes.
- Quiz activity is recorded per account and server-local date using an atomic MySQL upsert.
- Current streak, longest streak, active days this week/last 30 days, today's progress and 30-day heatmap.
- Flyway V34 migration; authenticated GET/PUT endpoints; JUnit streak cases; CI static validator.

## Verification
- Study-plan static contract: 23/23 passed.
- Java 21 compile smoke of StudyPlan DTO/service/controller with API dependency stubs: passed.
- Streak smoke cases: passed.
- Frontend dependency-free tests: 11/11 passed.
- Runner unit tests: 55/55 passed.
- Full frontend typecheck/build could not run because frontend dependencies were not present and npm install timed out in this environment.
- Maven/JUnit and live MySQL migration execution could not run because Maven and a MySQL service were unavailable.

## Semantics and limits
- Activity means a submitted quiz, practice or mock-interview round. Standalone Playground runs and passive browsing do not count.
- A streak day requires at least one submitted round. A daily goal requires both configured targets.
- Dates use the application server's local date; configure the server timezone consistently. Per-user timezone preferences are not implemented.
- No `.env` or `.env.*` files were opened or included.

Next: continue cumulative feature development from this checkpoint. Do not ask the user to test individual features.
