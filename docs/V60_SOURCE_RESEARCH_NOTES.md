# V60 Source Research Notes — Rust deep links and C++ edition status

**Date:** 2026-11-15  
**Baseline:** V59 source-mapping checkpoint  
**Scope:** Source-location corrections and edition-status metadata only. No content approval or publication.

## Rust stable Book deep-link confirmation

The V59 source map had recorded two Rust Book chapter links whose path slugs were not retrievable during the earlier mapping pass. The current official stable Book pages were opened and checked on 2026-11-15, and their canonical paths are now stored in the Rust source map, source catalogue and the affected Markdown records:

- `Send` and `Sync`: `https://doc.rust-lang.org/stable/book/ch16-04-extensible-concurrency-sync-and-send.html`
- `Futures` and async syntax: `https://doc.rust-lang.org/stable/book/ch17-01-futures-and-syntax.html`

The Send/Sync page identifies the `Send` marker trait in terms of ownership transfer between threads, and the `Sync` marker trait in terms of safe shared references; it also discusses the unsafe nature of manual implementations. The async chapter covers futures, `async`/`await`, and the need for a runtime/executor. These checks establish that the page paths and topic headings/content are relevant. They do not establish that every claim in Codivara's 36 Rust draft records is correct.

The Rust stable Book page states that its current text targets Rust 1.97.0+ and Edition 2024. The project keeps the same declared Rust 2024 baseline and still requires compiler/runtime pinning for code verification.

## C++ standard edition status

The C++ track remains explicitly targeted at **C++20**. The current ISO catalogue records:

- ISO/IEC 14882:2020 was published on 2020-12-15 and withdrawn on 2024-10-19.
- ISO/IEC 14882:2024 is the later published edition.
- The ISO/IEC DIS 14882 process shown in the ISO catalogue on 2026-11-15 is under development and is not a published International Standard.

The V60 update does not silently retarget Codivara's C++ track from C++20 to C++23/C++26 or to the 2024 standard. The 2020 edition remains the declared learning baseline. The live `eel.is/c++draft` pages are continuously updated working-draft pages, so their clause labels remain navigational candidates until every applicable claim is reconciled against the C++20 text. Do not treat a current working-draft page as the text of ISO/IEC 14882:2020.

## Files updated

- Rust: `content/rust-track-source-mapping-v1.json`, `content/source-catalogue.json`, and the 36 Rust reference/tutorial/interview Markdown records (canonical links and shared track research-status note).
- C++: `content/cpp-track-source-mapping-v1.json`, the 12 C++ topic entries in `content/source-catalogue.json`, and the 36 C++ reference/tutorial/interview Markdown records (edition caveat only).
- Inventory and project status: `content/library-manifest.json` and `README.md`.
- Validation: `scripts/validate_v60_source_research_updates.py` and `scripts/run_v60_static_regression.py`.

## Review and publication state

All 540 educational records remain `DRAFT`; all source review remains `PENDING`; editorial review remains pending; all code-bearing content still requires trusted-runner evidence. This work does not approve any Rust or C++ content, does not record a reviewer, does not mark a source verified, and does not publish any record. No Flyway migration was added: the corrected Rust pages are supporting references, while the existing database primary source URLs remain valid and were not changed.
