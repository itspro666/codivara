# Codivara learning content bundle

This folder contains 540 independent Markdown draft files: one Programming Language Reference, one Practical Tutorial and one Interview Preparation record for each of 180 curriculum topic entries across 15 languages.

Layout: `library/<language-slug>/<topic-slug>/{reference,tutorial,interview}.md`. The original seed for these records is Flyway migration V8. Subsequent migrations V37–V47 update existing draft rows and provenance rows only; they preserve IDs and relationships and do not publish content.

`source-catalogue.json` contains the language/topic catalogue, primary source anchors, supplementary sources, and version/toolchain policies. Track-specific source mapping and execution-evidence files record the research and local checks that have actually been performed. `library-manifest.json` and `generation-summary.json` record the inventory.

## Current Session 1 state (V59)

- 15 language tracks, 180 topics and 540 records; every record remains DRAFT.
- Topic-level official page/chapter candidates are now recorded for all 180 topics. The latest V59 increment adds 84 topic maps and 192 primary/supporting source references across C++, Dart, Kotlin, PHP, Ruby, Rust and Swift. Candidate locations are not source approval; claim-to-source, normative edition and independent editorial review remain pending.
- All 540 reference/tutorial/interview records have topic-specific first drafts. This is not independent technical review or publication approval.
- V47 adds 540 UPDATE statements (252 content source URL + 288 existing provenance-row updates: 252 official-documentation + 36 authoritative-reference rows) and preserves DRAFT/PENDING states. Static SQL checks passed; MySQL/Flyway has not been run.
- Local starter syntax smoke: C++ 12/12, Kotlin 12/12, PHP 12/12, Ruby 12/12 and Swift 12/12; Dart and Rust were unavailable. These checks are not full topic-level runtime or trusted-runner evidence.
- Independent editorial review, trusted-runner execution, MySQL/Flyway integration, live runner security, backend integration and frontend browser/accessibility gates remain open.

Do not import this pack into a public system or publish records until source/claim review, technical/code review, trusted-runner verification and independent editorial approval are complete. See `../docs/SESSION_1_LEARNING_CONTENT_AUDIT.md` and `../docs/CONTENT_RESEARCH_AND_VERIFICATION_STANDARD.md`.

## Historical V58 status — 2026-11-15

All 15 language tracks now contain 12 topics each and 36 DRAFT records per track (reference, tutorial, interview). V58 authored the remaining 252 records across C++, Dart, Kotlin, PHP, Ruby, Rust and Swift. These are topic-oriented first drafts with structured labs and interview rubrics; they are not independently reviewed or publication-ready. Exact topic-level source subsections remain pending for those seven tracks. V46 contains 252 guarded UPDATE statements and has not been executed through MySQL/Flyway. Trusted-runner execution for the newly authored tracks is pending.
