# Generators, iterators and attributes — PHP interview preparation

## What interviewers are assessing
A strong candidate can explain the underlying model, choose a suitable design, reason about invalid states and describe how the behavior would be tested. Avoid memorized definitions without a concrete example. State the PHP version and environment when the answer depends on a versioned feature or SAPI.

## Topic briefing
Generators provide lazy iteration using yield, allowing a producer to suspend and resume without materializing an entire result set. Iterator interfaces define traversal contracts, while attributes attach structured metadata that reflection can inspect.

## Core example to discuss
```php
<?php
function chunks(array $values, int $size): Generator {
    if ($size < 1) {
        throw new InvalidArgumentException("size must be positive");
    }
    foreach (array_chunk($values, $size) as $index => $chunk) {
        yield $index => $chunk;
    }
}
foreach (chunks([1, 2, 3, 4, 5], 2) as $index => $chunk) {
    printf("%d:%s\n", $index, implode(",", $chunk));
}
```

Explain the input contract, each branch, the output and any failure behavior. Then identify what the example does not prove. A small demonstration should not be described as production-ready merely because it executes.

## Questions and answer rubric
### 1. How does yield differ from return in a generator?
**Strong-answer points:** Contrast yield suspension and iteration with return completion; explain what a generator exposes to its caller and when its body executes.
### 2. When does lazy iteration reduce memory use?
**Strong-answer points:** Estimate the memory difference between materializing a collection and streaming it, while identifying resource-lifetime and one-pass iteration constraints.
### 3. What work is still required after defining an attribute?
**Strong-answer points:** Explain that attributes are metadata until code reflects or otherwise consumes them; demonstrate discovery and validation rather than assuming automatic behavior.

## Scenario prompts
1. A teammate reports that the code works on their laptop but fails in production. What environment details do you collect first?
2. A reviewer finds an edge case that violates the intended invariant. How do you reproduce it, fix it and prevent regression?
3. A dependency or runtime upgrade changes observable behavior. How do you assess compatibility and deploy safely?

A complete answer should include a reproducible test, the expected result, the observed result and the boundary at which the behavior is guaranteed. If the question involves external services or databases, explain the integration test needed rather than claiming a local unit test proves it.

## Common weak answers
- Assuming a generator can be rewound after it has been exhausted.
- Ignoring exceptions that occur only when iteration advances.
- Treating attributes as executable behavior; application code must interpret them.

## Model explanation
yield suspends generator execution and exposes the yielded key/value to the consumer. Attributes are metadata; reflection or a framework must read and interpret them. Lazy iteration reduces eager materialization but does not automatically make every downstream operation memory efficient.

## Self-assessment rubric
- **0 — Incorrect:** Confuses the central PHP behavior or gives unsafe guidance.
- **1 — Vocabulary only:** Names the API but cannot explain its contract.
- **2 — Working knowledge:** Explains the normal case and a relevant limitation.
- **3 — Strong:** Covers edge cases, failure handling and a reproducible test.
- **4 — Production reasoning:** Also discusses compatibility, security, observability and operational trade-offs.


## Catalogue source map — claim review pending

The following topic-specific source candidates are mapped for this record. The section labels identify intended reading locations; they do not assert that every claim in this record has been independently verified.

- [PHP Manual — Iterators](https://www.php.net/manual/en/language.oop5.iterations.php) — Iterator and Traversable interfaces..
- [PHP Manual — Attributes](https://www.php.net/manual/en/language.attributes.overview.php) — Attribute syntax and reflection access..

## Source research

## Further reading
- [Generators](https://www.php.net/manual/en/language.generators.php) — yield, generator lifecycle and delegation.
- [Iterators](https://www.php.net/manual/en/spl.iterators.php) — SPL iterator interfaces and implementations.
- [Attributes](https://www.php.net/manual/en/language.attributes.php) — Structured metadata and reflection.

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
