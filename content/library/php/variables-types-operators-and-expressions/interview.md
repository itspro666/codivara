# Variables, types, operators and expressions — PHP interview preparation

## What interviewers are assessing
A strong candidate can explain the underlying model, choose a suitable design, reason about invalid states and describe how the behavior would be tested. Avoid memorized definitions without a concrete example. State the PHP version and environment when the answer depends on a versioned feature or SAPI.

## Topic briefing
PHP variables are dynamically typed values; type declarations and strict_types influence selected call boundaries, but PHP's coercion rules still need to be understood. Expressions have precedence, evaluation and comparison semantics that can affect correctness.

## Core example to discuss
```php
<?php
declare(strict_types=1);
function total(int|float $price, int $quantity): int|float {
    if ($quantity < 0) {
        throw new InvalidArgumentException("quantity must be non-negative");
    }
    return $price * $quantity;
}
var_dump(total(19.5, 3));
```

Explain the input contract, each branch, the output and any failure behavior. Then identify what the example does not prove. A small demonstration should not be described as production-ready merely because it executes.

## Questions and answer rubric
### 1. What is the difference between == and ===?
**Strong-answer points:** Compare loose and strict equality using a coercion example, and explain why strict comparison is usually clearer at trust boundaries.
### 2. What does declare(strict_types=1) affect, and what does it not do?
**Strong-answer points:** Explain the scope of strict_types and the calling-file context that controls scalar argument coercion; avoid claiming it validates domain rules.
### 3. Why should arithmetic input be validated before it reaches a business calculation?
**Strong-answer points:** Define the accepted numeric input format and range before calculation; cover malformed values, overflow/precision and a test for each rejected boundary.

## Scenario prompts
1. A teammate reports that the code works on their laptop but fails in production. What environment details do you collect first?
2. A reviewer finds an edge case that violates the intended invariant. How do you reproduce it, fix it and prevent regression?
3. A dependency or runtime upgrade changes observable behavior. How do you assess compatibility and deploy safely?

A complete answer should include a reproducible test, the expected result, the observed result and the boundary at which the behavior is guaranteed. If the question involves external services or databases, explain the integration test needed rather than claiming a local unit test proves it.

## Common weak answers
- Using loose equality for identifiers or security-sensitive decisions.
- Assuming strict_types globally changes every conversion in PHP.
- Relying on implicit string-to-number conversion for untrusted input.

## Model explanation
Strict typing affects scalar parameter coercion at calls made from a strict file; it is not a global static type checker and does not eliminate validation. Exact comparison avoids surprising coercions when values must match in both type and value.

## Self-assessment rubric
- **0 — Incorrect:** Confuses the central PHP behavior or gives unsafe guidance.
- **1 — Vocabulary only:** Names the API but cannot explain its contract.
- **2 — Working knowledge:** Explains the normal case and a relevant limitation.
- **3 — Strong:** Covers edge cases, failure handling and a reproducible test.
- **4 — Production reasoning:** Also discusses compatibility, security, observability and operational trade-offs.


## Catalogue source map — claim review pending

The following topic-specific source candidates are mapped for this record. The section labels identify intended reading locations; they do not assert that every claim in this record has been independently verified.

- [PHP Manual — Variables](https://www.php.net/manual/en/language.variables.php) — Variable semantics and scope..

## Source research

## Further reading
- [PHP types](https://www.php.net/manual/en/language.types.php) — PHP type system and runtime values.
- [Type declarations](https://www.php.net/manual/en/language.types.declarations.php) — Parameter, return and property type declarations.
- [Operators](https://www.php.net/manual/en/language.operators.php) — Operator semantics and precedence.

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
