# Codivara Consolidation Manifest

This manifest records the source reconciliation performed on the isolated
`codex/codivara-consolidation` branch.

## Baseline and source commits

| Source | Commit | Treatment |
| --- | --- | --- |
| `origin/main` | `098f7d63b1c4a652398aabeb85b7cf474b88fc13` | Consolidation baseline. |
| `production/readiness-hardening` | `25aea4a` | Merged with `--no-ff` as `5488617`; retained the security, account isolation, DSA, learning, outbox, production Compose and CI hardening already present on this branch. |
| Java curriculum feature | `70f8434be13f66bf85d0349c4f4331efcfa8efe8` | Merged with `--no-ff` as `47393d9`; retained the focused learning workspace and structured Java curriculum. |
| PR5 Java migration correction | `61fa415ca76d6673a9db73fcbfe816da278015b2` | Cherry-picked as `1430442`, then reconciled in `a6e8a23` because its interview migration referenced a nonexistent `content_markdown` column. |

The resulting branch head before this manifest is `7eaa279`.

## Migration reconciliation

- The feature branch's Java curriculum migration was originally named `V48`,
  which collided with the readiness branch's account-token-version migration.
  It was forward-renamed to `V56__structure_java_curriculum_chapters_and_subtopics.sql`;
  the historical `V48__add_account_token_version.sql` remains unchanged.
- Java interview SQL uses the actual interview schema (`question_text`,
  `short_answer`, `detailed_answer`, review/status guards and structured code
  fields). No destructive Flyway operation, checksum rewrite, clean, repair or
  baseline was used.
- `V38__deepen_non_python_learning_tracks.sql` was regenerated from the current
  deterministic builder and validated against the 15-track learning inventory.

## Registration 403 reconciliation

The browser registration request is same-origin from the frontend proxy, but
the browser still sends `Origin: http://localhost:23000`. Spring's CORS
processor rejected that origin before the controller when the configured list
only contained ports 5173/4173, producing a 403. This is a CORS policy mismatch,
not an authorization bypass or a reason to permit the endpoint broadly.

The fix keeps registration and login public, preserves CSRF/CORS/JWT security
boundaries, and adds `http://localhost:23000` to the local/isolated Compose
defaults in `application.yml` and `docker-compose.yml`. The new
`SecurityConfigCorsTest` proves that the isolated frontend origin is accepted
and an unlisted origin remains 403.

Hosted Docker validation also exposed a separate merge-only startup conflict:
two Jackson 2 mapper beans were both candidates for DSA services. The shared
compatibility mapper is now explicitly `@Primary`, preserving the existing
runner serialization behavior while allowing the full Spring context to start.

## Protected worktrees and excluded local state

These worktrees were preserved and not reset, deleted, rebased, or force-pushed:

- `D:\codivara-v41-main-validation`
- `D:\codivara-java-clean-build`
- `D:\codivara-pr5-validation`
- `D:\codivara-isolated-recovery`

The dirty staged snapshot in the primary `D:\codivar-github` worktree was
inspected through its index tree but was not transplanted: it removed verified
readiness/security files and conflicted with the acceptance criteria. The
primary worktree remains untouched. Untracked backup files and generated
`__pycache__` directories were not committed.

## Verification record

Passed on this consolidation tree:

- Docker Compose structural config validation.
- Maven `verify`: 158 tests, 0 failures, 0 errors.
- Frontend `npm test`: 22 tests passed; TypeScript typecheck and Vite build
  passed; `npm audit --audit-level=high` found 0 vulnerabilities.
- Learning, platform, security, production, migration, Kafka privacy, DSA
  coverage, judge, content-quality, deterministic V21–V32 generation and
  runner infrastructure static validators.
- 46 Windows-compatible runner unit tests and Python compile checks.

The full runner discovery includes the Linux-only Python `resource` module and
could not run on this Windows host. The 144-implementation verifier could not
run because `g++` is not installed here; both are configured in the Ubuntu CI
workflow. Live Compose registration testing was also blocked because Docker
Desktop/Linux engine is not running on this host. No live Docker result is
represented as a pass in this manifest.
