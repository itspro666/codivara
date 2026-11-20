# DSA Arena question-bank implementation status

**Branch:** `feature/dsa-arena-question-bank-policy`  
**Policy:** `docs/DSA_ARENA_QUESTION_BANK_POLICY.md`  
**Status:** Backend metadata intake slice implemented; no bulk import or publication has been performed.

## Existing foundation verified

- Existing DSA catalogue, topics, lessons, exercises, interview prompts, implementations, sources and learner progress are already modeled in V11.
- Existing learner APIs expose only published content.
- Existing admin workflow records source and editorial reviews and requires review before publication.
- Existing online judge has a separate backend integration and isolated runner design; runner deployment remains an explicit gate.
- Existing DSA exercise slug is unique, but there is no database-enforced global source identity, normalized content fingerprint, import batch idempotency record, or duplicate-review queue.

## Slice 1 — persistent identity and deduplication schema

Migration V48 adds, without rewriting prior migrations or changing existing exercise rows:

- `dsa_problem_identities`: unique source-platform + external-problem identity, canonical URL and explicit rights/attribution/permission fields.
- `dsa_problem_fingerprints`: unique fingerprint type + SHA-256 fingerprint, with normalization version.
- `dsa_problem_duplicate_reviews`: durable human-review queue for suspected duplicates; candidate keys are unique to make queue retries idempotent.
- `dsa_problem_import_batches`: unique batch key and auditable dry-run/import counts.

The migration intentionally creates no new exercise content, approves no rights, verifies no solution, and publishes nothing. Existing content remains unchanged.

## Slice 2 — metadata-only backend intake and human duplicate review

Implemented on this branch:

- `DsaQuestionBankService` provides dry-run batch intake, source ID/canonical URL/authorized statement-fingerprint/semantic-signature/normalized-title checks, idempotent candidate queueing, batch replay handling, review queue listing, pending-only human decisions, and admin-reviewed registration of source identities and semantic signatures.
- `DsaQuestionBankAdminController` exposes `/api/admin/dsa/question-bank/**`; the existing `SecurityConfig` already restricts `/api/admin/**` to `ROLE_ADMIN`.
- Candidate intake accepts bounded metadata only. It does not accept problem statements, solutions, examples, or test cases, and it does not insert/update/publish `dsa_exercises`.
- V49 stores candidate rights status, license details, copyright holder, attribution, and permission reference in the duplicate-review record.
- V50 adds a reviewed semantic-signature registry keyed uniquely by the combination of algorithmic intent, input/output behavior, constraints, and solution pattern. Candidate intake can supply all four normalized fields; partial signatures are rejected. Existing exercises can receive a signature only through an admin registration endpoint with review notes.\n- V51 enforces unique canonical source URLs in the identity registry; dry-run matching checks source ID, canonical URL, authorized statement fingerprint, semantic signature, and normalized title.\n- V52 persists the human rights-review rationale when an external source identity is registered.
- Batch keys and candidate keys are database-unique. A repeated batch key returns its original result rather than reprocessing it.
- Human review decisions are `CONFIRMED_DUPLICATE`, `DISTINCT`, or `REJECTED`, require meaningful notes, and can only transition a pending record.
- `DsaQuestionBankServiceTest` covers title normalization, batch replay, invalid fingerprints, review attribution, invalid transitions, and rights-evidence requirements.
- The existing CI schema-validation step now also checks the intake API/security/rights contracts and the admin UI route/workflows.\n- A protected `/admin/dsa-question-bank` workspace is linked from Admin Studio and provides metadata dry-run intake, source rights/identity registration, pending duplicate decisions, semantic signature registration, and batch lookup.

This is a metadata intake foundation, not a finished 1,000-question content pipeline. Semantic matching is now supported when a candidate and an existing exercise both have reviewed semantic signatures. Existing exercise records still need an admin-reviewed signature backfill; no automatic signatures are generated from existing statements or solutions.

## Next slices

1. Add semantic signatures and backfill/review tooling for existing DSA exercises.
2. Add controller/integration tests and verify the new Flyway migrations on an isolated CI database.
3. Build a rights-cleared original-problem authoring/import pipeline with verified per-language solutions and test evidence.
4. Add learner-facing problem discovery only after content has passed the existing publication gates.

## Safety

- Do not scrape or reproduce proprietary statements, editorials, examples, tests or solutions without documented redistribution rights.
- Do not bypass editorial, source, test-verification or judge gates.
- Keep the judge disabled until isolated runner deployment and acceptance checks pass.
- Keep all changes on this feature branch. Do not touch `.env` files or delete database volumes.
