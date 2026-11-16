# API Reference

The API is served from `http://localhost:8080`. The frontend reaches it through Nginx at `/api`. Protected endpoints use `Authorization: Bearer <accessToken>`.

## Authentication

| Method | Endpoint | Access | Purpose |
|---|---|---|---|
| POST | `/api/auth/register` | Public | Register a USER account |
| POST | `/api/auth/login` | Public | Sign in and receive JWT |
| GET | `/api/auth/me` | Authenticated | Current account details |

Register request:

```json
{ "displayName": "Alex Morgan", "email": "alex@example.com", "password": "StrongPassword#2026" }
```

Login request:

```json
{ "email": "alex@example.com", "password": "StrongPassword#2026" }
```

## Catalog

| Method | Endpoint | Access |
|---|---|---|
| GET | `/api/catalog/languages` | Public |
| GET | `/api/catalog/technologies` | Public; optional `languageId` |
| GET | `/api/catalog/topics` | Public; optional `technologyId` |

## Questions

| Method | Endpoint | Access | Notes |
|---|---|---|---|
| GET | `/api/questions` | Public | Search and pagination; `search`, `technologyId`, `topicId`, `difficulty`, `page`, `size` |
| GET | `/api/questions/{id}` | Public | One published question; answer detail included, MCQ correctness omitted |

## Learning and quizzes

| Method | Endpoint | Access | Purpose |
|---|---|---|---|
| GET | `/api/learning/dashboard` | Authenticated | Progress and overview summary |
| GET | `/api/learning/bookmarks` | Authenticated | List bookmarked questions |
| POST | `/api/learning/bookmarks/{questionId}` | Authenticated | Add bookmark |
| DELETE | `/api/learning/bookmarks/{questionId}` | Authenticated | Remove bookmark |
| GET | `/api/learning/progress/{questionId}` | Authenticated | Saved status for one question |
| GET | `/api/learning/progress/summary` | Authenticated | Counts by learning status and due reviews |
| PUT | `/api/learning/progress/{questionId}` | Authenticated | Update `status` (`LEARNING`, `REVIEW`, or `GOT_IT`) |
| GET | `/api/learning/revision-due` | Authenticated | Questions due for revision |
| POST | `/api/quizzes/start` | Authenticated | Start a quiz; body contains `limit` and optional `topicId` (omit/null for a mixed-topic round). Response contains a server-issued `sessionId` and only the selected question/options. |
| POST | `/api/quizzes/submit` | Authenticated | Submit the `sessionId` returned by start, the exact answer map for issued question IDs, `durationSeconds`, and optional `mode`; sessions are user-bound, expire after 60 minutes, and can be submitted once. Concurrent duplicate submissions are serialized by a database row lock. |
| GET | `/api/learning/quiz-history` | Authenticated | Previous quiz attempts |

## Standalone Code Playground (authenticated)

| Method | Endpoint | Access | Purpose |
|---|---|---|---|
| GET | `/api/playground/status` | Authenticated | Report whether the isolated code runner is configured, without exposing credentials |
| POST | `/api/playground/run` | Authenticated | Execute one ad-hoc program with custom stdin in the isolated runner; does not create a DSA submission |

The run request accepts `language` (`python`, `java`, `cpp` or `javascript`), `sourceCode` (maximum 32 KB UTF-8) and optional `stdin` (maximum 16 KB UTF-8). The server enforces account quotas and resource limits. Source and input are forwarded only to the external runner and are not persisted by the application. Execution remains unavailable until the separately deployed HTTPS runner is configured. See `docs/CODE_PLAYGROUND_SECURITY.md`.

## Administration (ADMIN role)

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/api/admin/languages` | Add language |
| POST | `/api/admin/technologies` | Add technology under a language |
| POST | `/api/admin/topics` | Add topic under a technology |
| POST | `/api/admin/questions` | Add a question and optional MCQ choices |
| PATCH | `/api/admin/questions/{id}/publication?published=true` | Publish or unpublish a question |

## Operations

- `GET /actuator/health` returns application health.
- `GET /actuator/metrics` is enabled for local operational inspection; protect actuator endpoints appropriately in any public deployment.

Request and response validation is enforced by the backend. The common exception handler returns structured errors for validation and business-rule failures. Exact DTO fields are defined in `backend/src/main/java/com/backendatlas/common/ApiDtos.java`.

## Universal search

`GET /api/search?q={query}&type={type}&limit={limit}` searches published Codivara learning resources across language overviews, curriculum topics, language reference articles, tutorials, interview questions, and the legacy question bank.

- `q` is the search phrase (maximum 120 characters).
- `type` is optional: `ALL`, `LANGUAGES`, `TOPICS`, `REFERENCE`, `TUTORIALS`, `INTERVIEWS`, or `QUESTIONS`.
- `limit` is optional and is clamped to 1–50 (default 30).
- The response includes the original and normalized query, a coarse intent label, ranked results, and up to eight autocomplete suggestions.
- Only published learning content and published question-bank entries are returned.
- Language aliases include common forms such as `py`, `js`, `ts`, `cpp`, `c sharp`, and `golang`. A language prefix scopes the remaining phrase to that language (for example, `Java inheritance`).

## Personal study plan

- `GET /api/learning/study-plan` — authenticated summary of daily targets, today's quiz activity, current/longest streaks, and a 30-day activity history.
- `PUT /api/learning/study-plan/goal` — authenticated goal update. Body: `{"dailyQuestionTarget":10,"dailyMinuteTarget":20}`. Question target range: 1–100; minute target range: 5–360.

See [STUDY_PLAN.md](STUDY_PLAN.md) for activity and timezone semantics.

## Personalised learning recommendations

- `GET /api/learning/recommendations?limit=6` — authenticated, read-only recommendations ranked from the current account's published-question mastery, due revisions, and topic-scoped quiz accuracy. `limit` defaults to 6 and is clamped to 1–12. Mixed-topic quiz results are not assigned to an individual topic.

See [PERSONALISED_RECOMMENDATIONS.md](PERSONALISED_RECOMMENDATIONS.md) for the ranking rules and accuracy semantics.

## Personal Project Workspace

All routes require authentication and operate only on the current account:

- `GET /api/learning/projects`
- `GET /api/learning/projects/summary`
- `POST /api/learning/projects`
- `PUT /api/learning/projects/{id}`
- `DELETE /api/learning/projects/{id}`
- `POST /api/learning/projects/{id}/milestones`
- `PATCH /api/learning/projects/{id}/milestones/{milestoneId}`
- `DELETE /api/learning/projects/{id}/milestones/{milestoneId}`

See `docs/PROJECT_WORKSPACE.md` for request bodies, limits and ownership semantics.


## Interview Journal

All routes require authentication and are scoped to the current account:

- `GET /api/learning/interview-journal`
- `GET /api/learning/interview-journal/summary`
- `POST /api/learning/interview-journal`
- `PUT /api/learning/interview-journal/{id}`
- `DELETE /api/learning/interview-journal/{id}`

Create/update fields: `roleTitle`, optional `companyName`, `scheduledAt` (ISO local date-time), `interviewType` (`TECHNICAL`, `DSA`, `HR`, `SYSTEM_DESIGN`, `MIXED`), `status` (`PLANNED`, `COMPLETED`, `CANCELLED`), optional `confidenceRating` (1–5), `outcome`, `topicsCovered`, `preparationNotes`, and `reflectionNotes`. Maximum 100 entries per account. See `docs/INTERVIEW_JOURNAL.md`.
