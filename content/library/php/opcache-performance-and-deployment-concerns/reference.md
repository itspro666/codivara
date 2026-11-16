# OPcache, performance and deployment concerns — PHP reference

## Learning objective and scope
PHP performance depends on workload, I/O, database behavior, allocation, SAPI configuration and deployment topology. OPcache stores compiled bytecode to reduce repeated parsing; production configuration and safe release behavior matter as much as micro-optimizations.

This topic is taught against a PHP 8.4 compatibility baseline so that the examples can be checked on the available local PHP 8.4 runtime. PHP 8.5-only language or standard-library features must be labelled separately and must not be presented as available in PHP 8.4. The official PHP support matrix and migration guides are authoritative for release lifecycle and version-specific changes; a broad “PHP 8.x” label is not precise enough for a production compatibility claim.

## Core model
Start by identifying the boundary being discussed: language syntax, built-in library, extension, SAPI, framework or deployment configuration. State the inputs, observable outputs, side effects and failure modes. Then identify which behavior is guaranteed by the language or API and which depends on the selected runtime, extension, database, web server or operating system.

A correct implementation makes its assumptions visible. Validate external data at the boundary, preserve invariants inside the domain, and make failures observable without exposing secrets. Prefer explicit types and narrow interfaces, but do not confuse primitive type declarations with complete business validation.

## Worked example
```php
<?php
$start = hrtime(true);
$total = 0;
for ($i = 1; $i <= 100_000; $i++) {
    $total += $i;
}
$elapsedMs = (hrtime(true) - $start) / 1_000_000;
printf("total=%d elapsed_ms=%.3f\n", $total, $elapsedMs);
```

The example is intentionally small enough to inspect. It is a focused executable starting point, not proof that every production concern in this topic has been solved. Read the code and explain each precondition, branch, side effect and failure path before extending it.

## Engineering guidance
- Define the contract before choosing an implementation.
- Keep untrusted input distinct from validated domain values.
- Prefer explicit dependencies and deterministic behavior over hidden global state.
- Make resource ownership, cleanup and failure propagation visible.
- Record PHP version, SAPI, extensions and configuration for reproducibility.
- Add integration tests where behavior depends on a database, web server or extension.

## Boundary and failure analysis
- Benchmark representative requests with warm-up and repeated samples; record median and tail latency rather than one run.
- Inspect OPcache status in the intended SAPI and verify timestamp validation/restart behavior during atomic releases.
- Run a deployment smoke test that checks health, logs, configuration, permissions and rollback readiness.

## Common failure modes
- Optimizing a microbenchmark unrelated to production bottlenecks.
- Assuming CLI OPcache status reflects PHP-FPM configuration.
- Disabling timestamp validation without a reliable cache invalidation/restart strategy.

## Review checklist
- [ ] The PHP baseline and any version-specific feature are stated precisely.
- [ ] Public inputs, outputs, side effects and failure modes are documented.
- [ ] Invalid and boundary inputs have explicit tests.
- [ ] External dependencies and SAPI assumptions are identified.
- [ ] Logs and errors do not leak credentials, tokens or private request data.
- [ ] Code has been checked with the exact intended runtime and the evidence is recorded.
- [ ] Independent technical and editorial review remains pending until explicitly completed.

## Source research

## Official source research map
- [OPcache](https://www.php.net/manual/en/book.opcache.php) — Bytecode caching and runtime controls.
- [OPcache configuration](https://www.php.net/manual/en/opcache.configuration.php) — Memory, validation and cache settings.
- [PHP-FPM configuration](https://www.php.net/manual/en/install.fpm.configuration.php) — Pool and process manager settings.

These links are official research starting points. The authoring batch has mapped topic-relevant chapters, but the presence of a URL does not certify every claim in this document. Review each substantive claim against its exact cited section, check compatibility and licensing, and record independent approval before publication.

---
Status: DRAFT
Language: PHP
Version baseline: PHP 8.4 compatibility baseline; PHP 8.5 feature notes are version-labelled; local runtime evidence uses PHP 8.4.24 CLI
Toolchain policy: record exact php -v, SAPI, loaded ini files and extensions; CLI checks do not certify PHP-FPM or production deployment behavior
Primary source portal: https://www.php.net/manual/en/
Exact topic section: TOPIC_SPECIFIC_SOURCE_MAP_REVIEW_PENDING
Code verification: LOCAL_CLI_SMOKE_CHECK_PENDING_INDEPENDENT_REVIEW
Editorial review: PENDING_INDEPENDENT_REVIEW
Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
Publication: NOT_PUBLISHED
