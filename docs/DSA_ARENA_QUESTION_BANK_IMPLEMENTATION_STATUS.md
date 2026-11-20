# DSA Arena question-bank implementation status

**Branch:** `feature/dsa-arena-question-bank-policy`  
**Policy:** `docs/DSA_ARENA_QUESTION_BANK_POLICY.md`  
**Status:** In progress; no bulk import or publication has been performed.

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

## Next slices

1. Add backend services and admin endpoints for dry-run candidate intake, identity/fingerprint checks, duplicate queue review, and batch audit.
2. Add unit/integration tests for exact identity collisions, fingerprint collisions, retry idempotency, duplicate queue decisions, authorization and rights-state enforcement.
3. Build a rights-cleared original-problem authoring/import pipeline and validate records before counting them toward the 1,030 planning target.
4. Add frontend admin review surfaces and learner-facing problem discovery only after content has passed the existing publication gates.

## Safety

- Do not scrape or reproduce proprietary statements, editorials, examples, tests or solutions without documented redistribution rights.
- Do not bypass editorial, source, test-verification or judge gates.
- Keep the judge disabled until isolated runner deployment and acceptance checks pass.
- Keep all changes on this feature branch. Do not touch `.env` files or delete database volumes.
