# Arrays, strings and common library functions — PHP interview preparation

## What interviewers are assessing
A strong candidate can explain the underlying model, choose a suitable design, reason about invalid states and describe how the behavior would be tested. Avoid memorized definitions without a concrete example. State the PHP version and environment when the answer depends on a versioned feature or SAPI.

## Topic briefing
PHP arrays are ordered maps that can act as lists, dictionaries and mixed-key collections. String operations are byte-oriented unless a multibyte-aware API is selected, so encoding assumptions must be explicit.

## Core example to discuss
```php
<?php
$prices = ["book" => 120, "pen" => 15, "bag" => 850];
$total = array_reduce(
    $prices,
    static fn (int $carry, int $price): int => $carry + $price,
    0
);
printf("items=%d total=%d\n", count($prices), $total);
```

Explain the input contract, each branch, the output and any failure behavior. Then identify what the example does not prove. A small demonstration should not be described as production-ready merely because it executes.

## Questions and answer rubric
### 1. Why is a PHP array described as an ordered map?
**Strong-answer points:** Explain PHP arrays as ordered maps, including integer and string keys, key conversion, overwrite behavior and iteration order; use a minimal example to show the consequence.
### 2. When is array_values appropriate?
**Strong-answer points:** Show how array_values creates sequential numeric keys, and explain when that reindexing is safe versus when original keys carry meaning.
### 3. Why can strlen return a value different from the number of visible characters?
**Strong-answer points:** Distinguish byte length from user-perceived characters; state the encoding assumption and identify the appropriate multibyte or grapheme-aware operation for the requirement.

## Scenario prompts
1. A teammate reports that the code works on their laptop but fails in production. What environment details do you collect first?
2. A reviewer finds an edge case that violates the intended invariant. How do you reproduce it, fix it and prevent regression?
3. A dependency or runtime upgrade changes observable behavior. How do you assess compatibility and deploy safely?

A complete answer should include a reproducible test, the expected result, the observed result and the boundary at which the behavior is guaranteed. If the question involves external services or databases, explain the integration test needed rather than claiming a local unit test proves it.

## Common weak answers
- Assuming every PHP array is a zero-based list.
- Using strlen or substr as character-count operations for arbitrary UTF-8 text.
- Mutating arrays while iterating without understanding copy-on-write and references.

## Model explanation
PHP arrays preserve insertion order and support integer or string keys. UTF-8 strings are byte sequences; use mb_* APIs with an explicit encoding when operations are intended to count or slice characters rather than bytes.

## Self-assessment rubric
- **0 — Incorrect:** Confuses the central PHP behavior or gives unsafe guidance.
- **1 — Vocabulary only:** Names the API but cannot explain its contract.
- **2 — Working knowledge:** Explains the normal case and a relevant limitation.
- **3 — Strong:** Covers edge cases, failure handling and a reproducible test.
- **4 — Production reasoning:** Also discusses compatibility, security, observability and operational trade-offs.

## Source research

## Further reading
- [Arrays](https://www.php.net/manual/en/language.types.array.php) — Ordered maps, keys and array semantics.
- [Array functions](https://www.php.net/manual/en/ref.array.php) — Transformation, filtering and reduction APIs.
- [Strings](https://www.php.net/manual/en/language.types.string.php) — String representation and byte semantics.
- [Multibyte strings](https://www.php.net/manual/en/book.mbstring.php) — Multibyte-aware string processing.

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
