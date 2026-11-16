# Codivara learning library — batch status and Session 1 progress (2026-11-15)

## Coverage generated

The initial learning-library batch covers the 15 language tracks and all 180 curriculum topic entries currently in V6:

- 180 Programming Language Reference draft records.
- 180 Practical Tutorial draft records.
- 180 Interview Preparation draft records.
- 540 total independent content records.
- 576 source-attribution rows: one primary source row per content record plus 36 labelled supplementary C++ working-draft references.
- 360 cross-content relationship rows (reference ↔ tutorial ↔ interview connections).
- 540 Markdown source files under `content/library/<language>/<topic>/`.

The three content domains remain separate in MySQL and in the authoring workflow. Relationships connect related items without merging their records.


## Session 1 progress — 2026-11-15

The Session 1 audit has started from V46. The Python curriculum's 12 topic groups (36 existing draft records) have a source-specific revision using exact sections from the Python 3.15.2 documentation snapshot. Twelve corresponding examples passed local CPython 3.13.5 subprocess checks; those results are explicitly local-only and do not satisfy the trusted-runner publication gate. All 36 records remain DRAFT.

The remaining 14 language tracks (168 topics / 504 content records) have not yet completed exact source review or independent editorial review. The static audit found generic tutorial steps and generic interview templates throughout those tracks, plus 61 repeated reference-example assignments. Session 1 is therefore **IN PROGRESS**, not complete. See [`SESSION_1_LEARNING_CONTENT_AUDIT.md`](SESSION_1_LEARNING_CONTENT_AUDIT.md) for the verified inventory, exact test boundaries and remaining release gates.

Flyway V37 is an additive draft-only content update for Python. It adds 54 supporting source-attribution rows when applied, taking the expected source-row total from 576 to 630. V37 has only received static SQL lexical validation so far; MySQL 8.4/Flyway execution remains outstanding.

## Publication status — important

**All 540 records are DRAFT. None is published.** This is intentional and is the correct state for the current batch.

This batch establishes broad topic coverage, language-specific starting notes, code illustration candidates, source links and review tasks. It is not a claim that 540 fully authored, independently researched and technically reviewed lessons are complete. In particular:

- `source_section_hint` is a research/navigation hint. The exact source clause or API entry must still be opened and verified by an editor.
- Code snippets are illustrative candidates. They have not all been compiled/executed in every declared language/toolchain.
- Expected output is deliberately left unset where execution evidence is not available.
- The interview items are draft prompts and answer structures, not evidence-backed claims about questions asked by named employers.
- SQL executable material is labelled for the MySQL 8.4 dialect; do not silently reuse it as PostgreSQL, SQL Server, Oracle or SQLite syntax.

The generated material should be reviewed and deepened topic by topic before public release. A large number of draft files must never be confused with a complete published education library.

## Version and source policy

The authoritative source map is `docs/PRIMARY_LANGUAGE_SOURCES.md`. It distinguishes normative standards/specifications from official learner documentation and secondary references. Version labels in the generated records are baselines, not permission to use a feature without verifying its minimum release.

## Database migrations

- V7 adds source-section/version/licence fields, review audit fields, code hashes and execution-evidence storage.
- V8 seeds the 540 DRAFT content records, source rows and cross-content links.
- Existing migrations V1–V9 are left unchanged by the stabilization update. V10 adds evidence provenance, preserves each pre-existing reported result in `observed_result`, and classifies all pre-existing verification rows as manual because no trusted-runner provenance was recorded.

Migrations V7–V10 and the new V37 have been statically inspected, but have **not** been run against a live MySQL 8.4 server in this environment. Take a database backup before applying migrations to an existing installation. Never run `docker compose down -v` as a deployment shortcut.

## Code-verification workflow

The admin API currently records human observations as `MANUAL_ATTESTED`, with a separately recorded reviewer-reported outcome. It checks the code hash against the currently saved code and, when expected output is stored, checks the output hash and exact stdout. Manual evidence is not automated verification and cannot authorize publication of code-bearing content. Publication requires a matching `PASSED` execution record with exit code 0, `TRUSTED_RUNNER` provenance and a runner identity. The trusted runner integration is a later phase; the current admin endpoint cannot create trusted-runner evidence. The API does **not** execute submitted code or provide an isolated sandbox.

## Remaining work before public content launch

1. Verify exact sections/clauses for each source record.
2. Deepen explanations with assumptions, semantics, trade-offs, edge cases and practical design guidance.
3. Replace topic-mismatched or overly small sample snippets with examples that specifically demonstrate that topic.
4. Execute every deterministic code example on its pinned compiler/runtime and record real output.
5. Add tests/boundary/failure cases, with meaningful explanations.
6. Review each interview prompt, answer, difficulty and follow-up for accuracy and relevance.
7. Complete a human editorial review and only then publish.
8. Run Maven, frontend production, MySQL/Flyway V10, Docker and end-to-end regression tests in CI and on the target installation.
