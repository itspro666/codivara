# V75 — Claim-to-source review completion summary

**Author-side claim-to-source mapping: complete for all 180 reference topics across 15 tracks.**

- Topics reviewed: 180/180
- Central factual claim statements mapped: 867
- Topic-specific source entries: 524
- Unique source URLs: 434
- Claims mapped by a specific section-term match: 753
- Claims linked to the complete topic source set where exact single-section matching was ambiguous: 114

## Evidence status

- PRIOR_BATCH_BODY_OPENED: 59
- MAPPED_NOT_BODY_VERIFIED: 417
- PARTIAL_BODY_READ_ACCESS_WARNING: 3
- EXACT_URL_BODY_OPENED: 39
- SEARCH_RESULT_CONTENT_VERIFIED: 1
- PAGE_BODY_CACHED_VERSION_MISMATCH: 1
- OFFICIAL_SWIFT_SOURCE_REPOSITORY_BODY_OPENED: 4

## Source issues corrected or reconciled

- Added exact official `swiftlang/swift-book` source-file links for the 12 Swift topics after the DocC renderer failed. The source repository identifies TSPL 6.4 while local specimens used Swift 6.2.1; links are mapped, but not all source bodies are claimed as read.
- Replaced outdated Bundler guide URLs and Gemfile manpage links with current RubyGems Guides destinations. The Gemfile guide and Ruby 3.3 standard-library/GC::Profiler pages were readable; other Bundler guide links returned reader cache misses and remain link-mapped only.
- Replaced invalid Ruby Minitest and Profiler URLs with the Ruby 3.3 standard-library index and `GC::Profiler` page.
- Replaced Go `pkg.go.dev` defaults that resolved to Go 1.26.5 with current Go project source pages for context, sync, atomics and net. The official Go 1.27.4 release appears in search evidence, but the reader cache returned 1.26.5 for download/release-history pages and the old Go 1.27 release-notes URL still says draft; this source-cache conflict is explicitly flagged.
- Replaced the generic PHP error-handling source with official Errors, Exceptions and Throwable pages; these three pages were readable.
- Preserved C17 ballot-draft and C++ living-working-draft caveats; neither is represented as the published ISO standard.
- Recorded Kotlin 2.x official-docs versus Kotlin 1.9.0 local smoke-test mismatch and the 1.9-rfc+0.1 specification caveat.
- Recorded Python 3.15 documentation versus CPython 3.13.5 local test mismatch, TypeScript 6.0 living-doc version caveat, and Microsoft Learn partial-access warning.
- Kept MySQL-specific behavior explicitly scoped to MySQL 8.4.

## Scope boundary and manual review

- This is a claim-to-source mapping review of the 180 `reference.md` records only. It does not claim claim-level review of the separate tutorial and interview records.
- `MAPPED_NOT_BODY_VERIFIED` entries are mapped to an exact source URL and topic section but were not represented as page-body verified.
- `TOPIC_SOURCE_BUNDLE_FALLBACK` claims are linked to the complete curated source set for their topic; a single-source clause match was not asserted.
- This is not independent editorial or legal approval.
- All 540 learning records remain `DRAFT` and `NOT_PUBLISHED` pending the user’s manual review.
