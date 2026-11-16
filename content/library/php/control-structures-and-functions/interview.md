# Control structures and functions — PHP interview preparation

## What interviewers are assessing
A strong candidate can explain the underlying model, choose a suitable design, reason about invalid states and describe how the behavior would be tested. Avoid memorized definitions without a concrete example. State the PHP version and environment when the answer depends on a versioned feature or SAPI.

## Topic briefing
Control flow determines which statements execute; functions establish explicit inputs, outputs and local scope. Correct functions state their contracts, validate assumptions and avoid hidden side effects.

## Core example to discuss
```php
<?php
function classifyScore(int $score): string {
    if ($score < 0 || $score > 100) {
        throw new OutOfRangeException("score must be 0..100");
    }
    return match (true) {
        $score >= 90 => "A",
        $score >= 75 => "B",
        $score >= 60 => "C",
        default => "Needs improvement",
    };
}
echo classifyScore(82), PHP_EOL;
```

Explain the input contract, each branch, the output and any failure behavior. Then identify what the example does not prove. A small demonstration should not be described as production-ready merely because it executes.

## Questions and answer rubric
### 1. When would you choose match over switch?
**Strong-answer points:** Compare match and switch semantics, including strict versus loose comparison and the PHP version requirement; demonstrate a value that distinguishes their behavior.
### 2. How do return, break and continue differ inside nested control flow?
**Strong-answer points:** Trace return, break and continue through a nested loop or switch and state exactly which control structure or function exits.
### 3. What makes a function easier to test and reuse?
**Strong-answer points:** Connect explicit parameters, return values and limited side effects to testability; give a test that verifies both normal output and invalid input.

## Scenario prompts
1. A teammate reports that the code works on their laptop but fails in production. What environment details do you collect first?
2. A reviewer finds an edge case that violates the intended invariant. How do you reproduce it, fix it and prevent regression?
3. A dependency or runtime upgrade changes observable behavior. How do you assess compatibility and deploy safely?

A complete answer should include a reproducible test, the expected result, the observed result and the boundary at which the behavior is guaranteed. If the question involves external services or databases, explain the integration test needed rather than claiming a local unit test proves it.

## Common weak answers
- Off-by-one conditions at inclusive boundaries.
- Functions that read globals or mutate shared state without documenting it.
- Using loose switch comparisons where exact matching is required.

## Model explanation
match is an expression and uses identity comparison, while switch uses loose comparison semantics. Function quality improves when dependencies and inputs are explicit, outputs are predictable, and invalid states are rejected at the boundary.

## Self-assessment rubric
- **0 — Incorrect:** Confuses the central PHP behavior or gives unsafe guidance.
- **1 — Vocabulary only:** Names the API but cannot explain its contract.
- **2 — Working knowledge:** Explains the normal case and a relevant limitation.
- **3 — Strong:** Covers edge cases, failure handling and a reproducible test.
- **4 — Production reasoning:** Also discusses compatibility, security, observability and operational trade-offs.

## Source research

## Further reading
- [Control structures](https://www.php.net/manual/en/language.control-structures.php) — Conditionals, loops, match and control transfer.
- [Functions](https://www.php.net/manual/en/language.functions.php) — Function declarations, arguments, scope and return values.
- [Match expression](https://www.php.net/manual/en/control-structures.match.php) — Strict matching and expression results.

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
