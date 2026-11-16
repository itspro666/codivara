# Exceptions, errors and error handling — PHP practical tutorial

## Outcome
Build and explain a small implementation that demonstrates the central contract of this topic. Do not stop when the happy path works: show what happens when inputs are malformed, assumptions are violated or the runtime environment differs from the one used during development.

## Step 1 — Establish the environment
Run `php -v` and `php --ini`. Record the exact patch release, SAPI, loaded configuration and required extensions. For a web application, repeat the inspection through the actual PHP-FPM or web SAPI; CLI output is not evidence of FPM configuration. Use the PHP 8.4-compatible syntax in this lab. If you experiment with PHP 8.5, keep that experiment separate and label it.

## Step 2 — Read the contract
PHP has throwable exceptions and engine errors that implement Throwable. Applications should catch failures at boundaries where they can add context, recover, translate or safely report them; broad catches should not silently hide defects.

Before changing the example, write down:
1. Which values are accepted?
2. Which invariants must always hold?
3. What result is returned or emitted?
4. Which state can change?
5. Which errors can occur, and who is responsible for handling them?

## Step 3 — Run the focused example
```php
<?php
function parsePositiveId(string $raw): int {
    if (!preg_match('/^[1-9][0-9]*$/D', $raw)) {
        throw new InvalidArgumentException("ID must be a positive decimal integer");
    }
    $value = filter_var($raw, FILTER_VALIDATE_INT);
    if ($value === false) {
        throw new OutOfRangeException("ID is outside the supported integer range");
    }
    return $value;
}
try {
    echo parsePositiveId("42"), PHP_EOL;
} catch (InvalidArgumentException|OutOfRangeException $e) {
    fwrite(STDERR, $e->getMessage() . PHP_EOL);
    exit(2);
}
```

Save the code as `topic-smoke.php` and run `php -l topic-smoke.php` followed by `php topic-smoke.php`. Record both exit codes and the exact runtime version. A syntax check is not a runtime test, and a successful CLI run is not a web-SAPI integration test.

## Step 4 — Extend with boundary cases
1. Test malformed, zero, negative, leading-zero and integer-overflow inputs.
2. Verify finally cleanup executes when the protected operation throws.
3. Ensure logs retain diagnostic context while user-facing responses do not expose stack traces or secrets.

For each case, record input, expected behavior, observed output, exit code and any stderr. If a case depends on an external system, identify the missing dependency rather than replacing the result with an assumption.

## Step 5 — Investigate failure modes
- **Catching Throwable everywhere and continuing with corrupted state.** Reproduce the condition in a small isolated test, identify the responsible layer, and document the safe correction.
- **Returning false for some failures and throwing for others without a documented contract.** Reproduce the condition in a small isolated test, identify the responsible layer, and document the safe correction.
- **Displaying exception messages or traces directly to remote users.** Reproduce the condition in a small isolated test, identify the responsible layer, and document the safe correction.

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

- [PHP Manual — Error handling](https://www.php.net/manual/en/language.errors.php) — Errors, Throwable hierarchy and diagnostics; use this canonical page, not legacy guessed exception URLs..
- [PHP Manual — Throwable interface](https://www.php.net/manual/en/class.throwable.php) — Throwable base interface for thrown Error and Exception objects..

## Source research

## Official reading
- [Exceptions](https://www.php.net/manual/en/language.exceptions.php) — Throw, catch, finally and exception chaining.
- [Errors](https://www.php.net/manual/en/class.error.php) — Engine errors and Throwable hierarchy.
- [Error handling](https://www.php.net/manual/en/book.errorfunc.php) — Error reporting and handlers.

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


## V75 PHP error-source corrections (traceability only)

The previous generic error-handling URL did not return a readable manual page. These official PHP Errors, Exceptions and Throwable pages provide the distinct error and exception contracts. These links are mirrored for traceability; tutorial/interview claim prose was not claim-reviewed in V75.

- [PHP Exceptions manual](https://www.php.net/manual/en/language.exceptions.php) — Throw, try/catch/finally, exception propagation and PHP 8 behavior.
- [PHP Throwable interface manual](https://www.php.net/manual/en/class.throwable.php) — Throwable base interface for Error and Exception.
