# Arrays, strings and common library functions — PHP practical tutorial

## Outcome
Build and explain a small implementation that demonstrates the central contract of this topic. Do not stop when the happy path works: show what happens when inputs are malformed, assumptions are violated or the runtime environment differs from the one used during development.

## Step 1 — Establish the environment
Run `php -v` and `php --ini`. Record the exact patch release, SAPI, loaded configuration and required extensions. For a web application, repeat the inspection through the actual PHP-FPM or web SAPI; CLI output is not evidence of FPM configuration. Use the PHP 8.4-compatible syntax in this lab. If you experiment with PHP 8.5, keep that experiment separate and label it.

## Step 2 — Read the contract
PHP arrays are ordered maps that can act as lists, dictionaries and mixed-key collections. String operations are byte-oriented unless a multibyte-aware API is selected, so encoding assumptions must be explicit.

Before changing the example, write down:
1. Which values are accepted?
2. Which invariants must always hold?
3. What result is returned or emitted?
4. Which state can change?
5. Which errors can occur, and who is responsible for handling them?

## Step 3 — Run the focused example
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

Save the code as `topic-smoke.php` and run `php -l topic-smoke.php` followed by `php topic-smoke.php`. Record both exit codes and the exact runtime version. A syntax check is not a runtime test, and a successful CLI run is not a web-SAPI integration test.

## Step 4 — Extend with boundary cases
1. Test list arrays with sparse numeric keys after unset and reindex only when list semantics are required.
2. Use multibyte-aware functions for UTF-8 text and test characters outside ASCII.
3. Check array_filter and array_map behavior with keys and empty input; avoid accidental key loss.

For each case, record input, expected behavior, observed output, exit code and any stderr. If a case depends on an external system, identify the missing dependency rather than replacing the result with an assumption.

## Step 5 — Investigate failure modes
- **Assuming every PHP array is a zero-based list.** Reproduce the condition in a small isolated test, identify the responsible layer, and document the safe correction.
- **Using strlen or substr as character-count operations for arbitrary UTF-8 text.** Reproduce the condition in a small isolated test, identify the responsible layer, and document the safe correction.
- **Mutating arrays while iterating without understanding copy-on-write and references.** Reproduce the condition in a small isolated test, identify the responsible layer, and document the safe correction.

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

## Source research

## Official reading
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
