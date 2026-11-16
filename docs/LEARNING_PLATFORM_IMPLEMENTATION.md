# Codivara learning platform implementation

## Product architecture

Codivara maintains three independent educational content domains:

1. **Programming Language Reference** — concept explanations, syntax, semantics, runtime behavior, language rules, examples and source references.
2. **Practical Tutorials** — guided lessons, prerequisites, walkthroughs and exercises.
3. **Interview Preparation** — topic-wise questions, short and detailed answers, difficulty, code examples and follow-up questions.

Each domain has its own table and public read endpoints. `learning_content_links` connects related records without merging their content or lifecycle.

## Language catalogue and first content batch

The 15 tracks are Python, JavaScript, Java, C, C++, C#, TypeScript, PHP, Go, Rust, Kotlin, Swift, Ruby, Dart and SQL. Flyway V6 seeds 180 topic-map entries across Beginner, Intermediate, Advanced and Expert levels.

Flyway V8 adds 180 reference drafts, 180 tutorial drafts and 180 interview drafts, with source-attribution rows and 360 cross-content links. All 540 records are DRAFT. They are a first-pass authoring and review base, not 540 completed, fully verified lessons. Exact source sections, deep explanations, topic-matched examples, and actual code outputs still require review and verification before publication. See `docs/LEARNING_LIBRARY_STATUS.md`.

## Source and review rules

- Primary documentation/standards links are stored in `language_curricula` and content source records.
- Each record has a source URL plus source section/version metadata. A topic heading is initially a research hint; the exact source page and clause must be checked.
- Source review, editorial review and code execution verification are separate controls.
- New content is created as DRAFT and cannot self-publish during creation.
- Source verification records the exact HTTPS page, section/heading/clause, edition/version, reviewer and notes.
- Editorial review cannot reach VERIFIED until the source review has been completed.
- Publishing requires a verified source review, verified editorial review, and a passing code-verification record matching the exact current code hash whenever code is present.
- The code-verification endpoint records reviewer-submitted execution evidence. It does not execute arbitrary code or provide an execution sandbox.
- Do not paste full documentation pages. Write original educational explanations grounded in sources and respect source licences.
- Record compiler/runtime/language version and SQL dialect.

## Migration safety

- V1–V4 are unchanged.
- V5 creates the separate learning content domains and source/link metadata.
- V6 seeds the 15-language curriculum and 180 topics.
- V7 adds source details, review audit fields, code hashes and execution-evidence storage.
- V8 seeds the first 540 DRAFT content records, source records and cross-content links.
- V9 adds explicit exact-source review fields and a source verification gate.
- Existing Compose project/volume identifiers are preserved. Back up the database before applying migrations to an existing instance.

## APIs

Public read endpoints:

- `GET /api/learning-content/languages`
- `GET /api/learning-content/languages/{slug}`
- `GET /api/learning-content/languages/{slug}/topics`
- `GET /api/learning-content/reference`
- `GET /api/learning-content/reference/{id}`
- `GET /api/learning-content/tutorials`
- `GET /api/learning-content/tutorials/{id}`
- `GET /api/learning-content/interviews`
- `GET /api/learning-content/interviews/{id}`

Admin endpoints (ADMIN role):

- `POST /api/admin/learning-content/reference`
- `POST /api/admin/learning-content/tutorials`
- `POST /api/admin/learning-content/interviews`
- `GET /api/admin/learning-content/drafts`
- `POST /api/admin/learning-content/source-review`
- `POST /api/admin/learning-content/review`
- `POST /api/admin/learning-content/verification`
- `POST /api/admin/learning-content/publish`

Public read APIs return only PUBLISHED records. New records are forced to DRAFT. The ADMIN role is protected through the existing `/api/admin/**` security rule.

## Known scope boundaries

The initial library and review gates are present, but the full content is not production-complete. There is no automated code runner behind the verification API, no rich content editing interface for existing records, and no live MySQL/Flyway or full Docker test in this build environment. The compiler/Judge0 integration remains a separate later phase.
