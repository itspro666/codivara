# Variables, types, operators and expressions — PHP practical tutorial

## Outcome
Build and explain a small implementation that demonstrates the central contract of this topic. Do not stop when the happy path works: show what happens when inputs are malformed, assumptions are violated or the runtime environment differs from the one used during development.

## Step 1 — Establish the environment
Run `php -v` and `php --ini`. Record the exact patch release, SAPI, loaded configuration and required extensions. For a web application, repeat the inspection through the actual PHP-FPM or web SAPI; CLI output is not evidence of FPM configuration. Use the PHP 8.4-compatible syntax in this lab. If you experiment with PHP 8.5, keep that experiment separate and label it.

## Step 2 — Read the contract
PHP variables are dynamically typed values; type declarations and strict_types influence selected call boundaries, but PHP's coercion rules still need to be understood. Expressions have precedence, evaluation and comparison semantics that can affect correctness.

Before changing the example, write down:
1. Which values are accepted?
2. Which invariants must always hold?
3. What result is returned or emitted?
4. Which state can change?
5. Which errors can occur, and who is responsible for handling them?

## Step 3 — Run the focused example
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

Save the code as `topic-smoke.php` and run `php -l topic-smoke.php` followed by `php topic-smoke.php`. Record both exit codes and the exact runtime version. A syntax check is not a runtime test, and a successful CLI run is not a web-SAPI integration test.

## Step 4 — Extend with boundary cases
1. Pass integer, float, numeric string and non-numeric string values at typed function boundaries under strict and non-strict callers.
2. Test === separately from == for null, false, zero, empty string and numeric strings.
3. Add parentheses to expressions whose correctness would otherwise depend on remembering precedence.

For each case, record input, expected behavior, observed output, exit code and any stderr. If a case depends on an external system, identify the missing dependency rather than replacing the result with an assumption.

## Step 5 — Investigate failure modes
- **Using loose equality for identifiers or security-sensitive decisions.** Reproduce the condition in a small isolated test, identify the responsible layer, and document the safe correction.
- **Assuming strict_types globally changes every conversion in PHP.** Reproduce the condition in a small isolated test, identify the responsible layer, and document the safe correction.
- **Relying on implicit string-to-number conversion for untrusted input.** Reproduce the condition in a small isolated test, identify the responsible layer, and document the safe correction.

Do not “fix” a failure by suppressing warnings or catching every throwable. Preserve enough context to diagnose the issue while keeping secrets and sensitive values out of logs and user-visible responses.

## Step 6 — Review and explain
Answer these questions in your own words:
- What guarantee does the language or API provide?
- What depends on PHP version, SAPI, extension or external service?
- What is the smallest useful test that would catch a regression?
- Which assumption would be dangerous to carry into production?

## Completion criteria
- [ ] `php -l` passes on the recorded runtime.
- [ ] The focused example runs and its output is captured.
- [ ] Boundary and invalid cases have been executed or explicitly marked blocked.
- [ ] No test result is inferred from reading code.
- [ ] The implementation has a clear contract and no hidden unsafe fallback.
- [ ] Source claims and compatibility statements receive independent review.


## Catalogue source map — claim review pending

The following topic-specific source candidates are mapped for this record. The section labels identify intended reading locations; they do not assert that every claim in this record has been independently verified.

- [PHP Manual — Variables](https://www.php.net/manual/en/language.variables.php) — Variable semantics and scope..

## Source research

## Official reading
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
