# OPcache, performance and deployment concerns — PHP interview preparation

## What interviewers are assessing
A strong candidate can explain the underlying model, choose a suitable design, reason about invalid states and describe how the behavior would be tested. Avoid memorized definitions without a concrete example. State the PHP version and environment when the answer depends on a versioned feature or SAPI.

## Topic briefing
PHP performance depends on workload, I/O, database behavior, allocation, SAPI configuration and deployment topology. OPcache stores compiled bytecode to reduce repeated parsing; production configuration and safe release behavior matter as much as micro-optimizations.

## Core example to discuss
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

Explain the input contract, each branch, the output and any failure behavior. Then identify what the example does not prove. A small demonstration should not be described as production-ready merely because it executes.

## Questions and answer rubric
### 1. What does OPcache cache, and what does it not cache?
**Strong-answer points:** Distinguish cached compiled bytecode from application data, request state and external responses; identify configuration that affects invalidation.
### 2. Why should benchmarks use representative workloads?
**Strong-answer points:** Describe how workload shape, warm-up, concurrency and tail latency affect a useful benchmark; reject conclusions from a single synthetic timing.
### 3. What release strategy prevents stale bytecode after deployment?
**Strong-answer points:** Explain how a release process prevents workers from serving stale bytecode, including deployment atomicity, OPcache invalidation and worker lifecycle.

## Scenario prompts
1. A teammate reports that the code works on their laptop but fails in production. What environment details do you collect first?
2. A reviewer finds an edge case that violates the intended invariant. How do you reproduce it, fix it and prevent regression?
3. A dependency or runtime upgrade changes observable behavior. How do you assess compatibility and deploy safely?

A complete answer should include a reproducible test, the expected result, the observed result and the boundary at which the behavior is guaranteed. If the question involves external services or databases, explain the integration test needed rather than claiming a local unit test proves it.

## Common weak answers
- Optimizing a microbenchmark unrelated to production bottlenecks.
- Assuming CLI OPcache status reflects PHP-FPM configuration.
- Disabling timestamp validation without a reliable cache invalidation/restart strategy.

## Model explanation
OPcache caches compiled PHP bytecode; it does not remove database or network latency. Production releases need an explicit cache invalidation or process-reload strategy consistent with the configured timestamp validation and deployment model.

## Self-assessment rubric
- **0 — Incorrect:** Confuses the central PHP behavior or gives unsafe guidance.
- **1 — Vocabulary only:** Names the API but cannot explain its contract.
- **2 — Working knowledge:** Explains the normal case and a relevant limitation.
- **3 — Strong:** Covers edge cases, failure handling and a reproducible test.
- **4 — Production reasoning:** Also discusses compatibility, security, observability and operational trade-offs.

## Source research

## Further reading
- [OPcache](https://www.php.net/manual/en/book.opcache.php) — Bytecode caching and runtime controls.
- [OPcache configuration](https://www.php.net/manual/en/opcache.configuration.php) — Memory, validation and cache settings.
- [PHP-FPM configuration](https://www.php.net/manual/en/install.fpm.configuration.php) — Pool and process manager settings.

---
Status: DRAFT
Language: PHP
Version baseline: PHP 8.4 compatibility baseline; PHP 8.5 feature notes are version-labelled; local runtime evidence uses PHP 8.4.24 CLI
Toolchain policy: record exact php -v, SAPI, loaded ini files and extensions; CLI checks do not certify PHP-FPM or production deployment behavior
Primary source portal: https://www.php.net/manual/en/
Exact topic section: TOPIC_SPECIFIC_SOURCE_MAP_REVIEW_PENDING
Code verification: LOCAL_CLI_SMOKE_CHECK_PENDING_INDEPENDENT_REVIEW
Editorial review: PENDING_INDEPENDENT_REVIEW
Claim-to-source review: PENDING_INDEPENDENT_CLAIM_TO_SOURCE_REVIEW
Publication: NOT_PUBLISHED
