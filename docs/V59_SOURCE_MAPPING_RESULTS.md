# V59 Source Mapping Results

V59 adds topic-level official page/chapter candidates for the seven tracks that previously only had documentation portals recorded. Candidate mapping does not equal technical-source approval or independent editorial sign-off.

| Track | Topics mapped | Source references | Body/edition limitation |
|---|---:|---:|---|
| CPP | 12 | 29 | Living working draft; reconcile clause text against published ISO/IEC 14882:2020. |
| DART | 12 | 28 | Official documentation page bodies inspected; version/runtime pinning and independent claim review remain. |
| KOTLIN | 12 | 26 | Official documentation page bodies inspected; version/runtime pinning and independent claim review remain. |
| PHP | 12 | 28 | Official documentation page bodies inspected; version/runtime pinning and independent claim review remain. |
| RUBY | 12 | 26 | Official Ruby 4.0 pages mapped; testing/tooling-specific pages still need independent review. |
| RUST | 12 | 27 | Two official-book deep links (Send/Sync and async) listed in TOC but not fetched; manual confirmation required. |
| SWIFT | 12 | 28 | Some DocC pages require JavaScript; manual rendered-page review required. |

**Summary:** 84/84 topics mapped; 192 topic-specific source references; 252/252 Markdown records contain their full source list.

## Provenance and migration

- 252 content official-source URL updates guarded by `status=DRAFT` and `review_status=DRAFT`.
- 252 `OFFICIAL_DOCUMENTATION` source-row updates guarded by `source_review_status=PENDING`.
- 36 `AUTHORITATIVE_REFERENCE` source-row updates guarded by `source_review_status=PENDING` (one per C++ content record; the other six tracks have no seeded secondary provenance row).
- V47 contains 540 UPDATE statements plus one `SET NAMES utf8mb4` statement (541 SQL statements total).
- The migration resets reviewer identity/timestamp/notes and leaves every source row PENDING.
- No inserts, deletes, DDL, review approval or publication promotion.
- The V47 SQL lexer passed quote/parenthesis checks; MySQL parser execution and Flyway clean-install/upgrade were not performed.

## Per-track source-map files

- `content/cpp-track-source-mapping-v1.json`
- `content/dart-track-source-mapping-v1.json`
- `content/kotlin-track-source-mapping-v1.json`
- `content/php-track-source-mapping-v1.json`
- `content/ruby-track-source-mapping-v1.json`
- `content/rust-track-source-mapping-v1.json`
- `content/swift-track-source-mapping-v1.json`
