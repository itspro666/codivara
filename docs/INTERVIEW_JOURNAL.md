# Interview Journal

V42 adds a private, account-scoped interview planner and reflection journal.

## Capabilities
- Create, update and delete interview entries (maximum 100 per account (creation serializes on the owning account row to prevent concurrent limit bypass)).
- Record role, optional company, local scheduled date/time, round type and lifecycle status.
- For completed rounds, record a 1–5 confidence rating and outcome.
- Record topics, preparation notes and post-interview reflections.
- Summary counts planned/completed/cancelled sessions, average completed-round confidence and next scheduled interview.

## API
All endpoints require authentication and are under `/api/learning/interview-journal`:
- `GET /` — current account's entries.
- `GET /summary` — aggregate summary and five recent entries.
- `POST /` — create an entry (201).
- `PUT /{id}` — update an entry owned by the current account.
- `DELETE /{id}` — delete an entry owned by the current account (204).

Request fields: `roleTitle`, `companyName`, `scheduledAt` (ISO local date-time), `interviewType` (`TECHNICAL`, `DSA`, `HR`, `SYSTEM_DESIGN`, `MIXED`), `status` (`PLANNED`, `COMPLETED`, `CANCELLED`), `confidenceRating` (1–5 or null), `outcome`, `topicsCovered`, `preparationNotes`, `reflectionNotes`.

## Security and data handling
- The service obtains the account ID from the authenticated principal; clients cannot supply or override `user_id`.
- Every list, update and delete query is scoped by authenticated `user_id`.
- The database foreign key cascades journal cleanup when an account is deleted.
- V36 adds bounded columns, indexes and database CHECK constraints for type, status and confidence.
- Scheduled date-times are stored as `DATETIME(6)` and interpreted as the application-local date/time. No timezone conversion is performed; deployments should configure a consistent application timezone and communicate that to users.
- This is a private personal journal, not an employer-facing or shared record. Avoid entering highly sensitive personal information.

## Verification caveat
Static contract validation and frontend syntax checks are CI evidence, not a substitute for Maven/JUnit, MySQL 8.4/Flyway integration, authenticated API integration tests or browser E2E. Those remain release gates.
