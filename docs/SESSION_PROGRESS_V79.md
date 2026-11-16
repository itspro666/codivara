# Codivara V79 — authentication registration correctness continuation

Date: 2026-11-16  
Baseline: V78 cumulative CI and release-verification checkpoint.

## Work completed

### 1. Locale-independent account email normalization

- `AuthService` now canonicalizes the email address using `toLowerCase(Locale.ROOT)` instead of the process default locale.
- Both registration and login database lookups use the same normalization helper.
- Existing account identifiers and the schema were not migrated or rewritten.

### 2. BCrypt UTF-8 registration boundary

- BCrypt accepts at most 72 bytes of password input in the supported legacy algorithm. The register request's existing `@Size(max=72)` is a character-count constraint and does not by itself cap UTF-8 bytes.
- The backend now checks UTF-8 byte length and rejects a new registration password above 72 bytes before duplicate lookup, hashing or persistence.
- The registration page uses a shared `TextEncoder` helper to perform the same check before API submission.
- The existing login path was deliberately left without a new byte-limit guard to avoid changing authentication behavior for any previously registered account. No password hashes were rewritten.
- Source: OWASP Password Storage Cheat Sheet, bcrypt input limit section: https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html

### 3. Regression coverage and CI integration

- Added `AuthServiceTest` cases for locale-independent email normalization, an exactly 72-byte multibyte passphrase, and rejection of a 76-byte multibyte passphrase. These JUnit tests are source additions; Maven is unavailable locally, so they have not run here.
- Added frontend tests for 72-byte ASCII and Unicode boundaries, plus overflow cases.
- Added `scripts/validate_auth_registration_contracts_v79.py` and wired it into the CI content-validation job.
- Auth registration structural contracts: **9/9 PASS**.
- CI workflow contracts: **8/8 PASS**; all **45** referenced Python scripts exist.
- Frontend dependency-free Node tests: **13/13 PASS** (`npm test`).
- Runner unit tests: **55/55 PASS** (`python -m unittest discover -s runner/tests -v`).
- Runner infrastructure contracts: **108/108 PASS**; this remains static/fixture evidence, not live cluster enforcement.
- Learning-library structure: **15 languages, 180 topics, 540 draft records**, with zero published records in the V8 seed.
- V75 source-review structure: **180/180 topics**, 867 claims mapped; all 540 learning records remain DRAFT / NOT_PUBLISHED. The source review is not independent editorial approval.
- Java 21 syntax-only parse: **107 backend Java source/test files, 0 parse errors**. This does not perform dependency-aware type checking or compilation.

## Verification limits

- JDK 21 is installed, but Maven is not; the new AuthService JUnit class and full backend dependency-aware compile were not executed.
- Frontend dependencies are absent (`node_modules` does not exist). TypeScript semantic typecheck and Vite production build were not executed.
- Docker and MySQL are unavailable; no Flyway, database or Compose integration was run.
- No hosted CI execution, browser E2E/accessibility run or live Kubernetes/gVisor security validation was performed.

## Safety and preservation

- No database schema or Flyway migration was changed.
- No existing password hash, account data, runner configuration, judge state, service name, port, named volume or Compose project identity was changed.
- No `.env` or `.env.*` file was opened, read, printed, inspected, modified or packaged.
- All 540 educational records remain DRAFT / NOT_PUBLISHED; the public runner and judge remain disabled.

## V79 decision

The local registration-policy checks and frontend unit tests pass. Backend JUnit, full builds and deployment gates remain pending because their required dependencies/services are unavailable. Continue from V79 without repeating completed checks unnecessarily.
