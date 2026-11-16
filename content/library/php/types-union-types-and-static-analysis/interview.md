# Types, union types and static analysis — PHP interview preparation

## What interviewers are assessing
A strong candidate can explain the underlying model, choose a suitable design, reason about invalid states and describe how the behavior would be tested. Avoid memorized definitions without a concrete example. State the PHP version and environment when the answer depends on a versioned feature or SAPI.

## Topic briefing
PHP supports parameter, return, property and class-constant type declarations, including unions and intersections. Runtime declarations catch certain invalid values, while static analyzers reason about paths and contracts beyond what runtime checks can prove.

## Core example to discuss
```php
<?php
function normalizeIdentifier(int|string $value): string {
    if (is_int($value)) {
        if ($value < 1) {
            throw new InvalidArgumentException("identifier must be positive");
        }
        return (string) $value;
    }
    $value = trim($value);
    if ($value === '') {
        throw new InvalidArgumentException("identifier cannot be empty");
    }
    return $value;
}
echo normalizeIdentifier(17), PHP_EOL;
```

Explain the input contract, each branch, the output and any failure behavior. Then identify what the example does not prove. A small demonstration should not be described as production-ready merely because it executes.

## Questions and answer rubric
### 1. What does a union type express?
**Strong-answer points:** Explain the set of values admitted by a union type and how PHP resolves accepted values at runtime; include a rejected input case.
### 2. How do native types and static analysis complement one another?
**Strong-answer points:** Distinguish runtime enforcement by native declarations from static analysis of broader program flows; explain what each tool cannot prove.
### 3. Why does int not guarantee that a value is positive?
**Strong-answer points:** Show why int includes negative and zero values and add an explicit domain validation for a strictly positive business quantity.

## Scenario prompts
1. A teammate reports that the code works on their laptop but fails in production. What environment details do you collect first?
2. A reviewer finds an edge case that violates the intended invariant. How do you reproduce it, fix it and prevent regression?
3. A dependency or runtime upgrade changes observable behavior. How do you assess compatibility and deploy safely?

A complete answer should include a reproducible test, the expected result, the observed result and the boundary at which the behavior is guaranteed. If the question involves external services or databases, explain the integration test needed rather than claiming a local unit test proves it.

## Common weak answers
- Using mixed everywhere and losing useful guarantees.
- Assuming native type declarations validate business rules such as non-empty strings or positive amounts.
- Treating a clean static-analysis run as proof of runtime correctness.

## Model explanation
Native types enforce supported runtime contracts; static analysis can detect additional inconsistencies across code paths. Domain invariants such as positive identifiers, bounded percentages and normalized text require explicit validation beyond primitive type declarations.

## Self-assessment rubric
- **0 — Incorrect:** Confuses the central PHP behavior or gives unsafe guidance.
- **1 — Vocabulary only:** Names the API but cannot explain its contract.
- **2 — Working knowledge:** Explains the normal case and a relevant limitation.
- **3 — Strong:** Covers edge cases, failure handling and a reproducible test.
- **4 — Production reasoning:** Also discusses compatibility, security, observability and operational trade-offs.


## Catalogue source map — claim review pending

The following topic-specific source candidates are mapped for this record. The section labels identify intended reading locations; they do not assert that every claim in this record has been independently verified.

- [PHP Manual — Type comparisons](https://www.php.net/manual/en/language.operators.type.php) — Type comparison and identity operations..

## Source research

## Further reading
- [Type declarations](https://www.php.net/manual/en/language.types.declarations.php) — Native parameter, return and property declarations.
- [Union types](https://www.php.net/manual/en/language.types.type-system.php) — Type system overview and compound types.
- [PHPStan PHPDoc types](https://phpstan.org/writing-php-code/phpdoc-types) — Static-analysis refinements and PHPDoc contracts.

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
