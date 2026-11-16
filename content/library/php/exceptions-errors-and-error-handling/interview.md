# Exceptions, errors and error handling — PHP interview preparation

## What interviewers are assessing
A strong candidate can explain the underlying model, choose a suitable design, reason about invalid states and describe how the behavior would be tested. Avoid memorized definitions without a concrete example. State the PHP version and environment when the answer depends on a versioned feature or SAPI.

## Topic briefing
PHP has throwable exceptions and engine errors that implement Throwable. Applications should catch failures at boundaries where they can add context, recover, translate or safely report them; broad catches should not silently hide defects.

## Core example to discuss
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

Explain the input contract, each branch, the output and any failure behavior. Then identify what the example does not prove. A small demonstration should not be described as production-ready merely because it executes.

## Questions and answer rubric
### 1. What is the relationship between Exception, Error and Throwable?
**Strong-answer points:** Explain the Throwable hierarchy and distinguish Exception from Error without implying that every Throwable should be swallowed; show a representative catch boundary.
### 2. When should an exception be caught versus allowed to propagate?
**Strong-answer points:** Define which layer can recover from the failure and when propagation preserves the correct owner of the decision; identify context that should be logged safely.
### 3. How do you preserve a causal exception when translating an error?
**Strong-answer points:** Show how to wrap an exception while retaining the original as the previous cause, and explain how that chain improves diagnosis.

## Scenario prompts
1. A teammate reports that the code works on their laptop but fails in production. What environment details do you collect first?
2. A reviewer finds an edge case that violates the intended invariant. How do you reproduce it, fix it and prevent regression?
3. A dependency or runtime upgrade changes observable behavior. How do you assess compatibility and deploy safely?

A complete answer should include a reproducible test, the expected result, the observed result and the boundary at which the behavior is guaranteed. If the question involves external services or databases, explain the integration test needed rather than claiming a local unit test proves it.

## Common weak answers
- Catching Throwable everywhere and continuing with corrupted state.
- Returning false for some failures and throwing for others without a documented contract.
- Displaying exception messages or traces directly to remote users.

## Model explanation
Throwable is the common interface implemented by Exception and Error. Catch at a boundary with a recovery or translation policy; use exception chaining to preserve the original cause and keep internal details out of public responses.

## Self-assessment rubric
- **0 — Incorrect:** Confuses the central PHP behavior or gives unsafe guidance.
- **1 — Vocabulary only:** Names the API but cannot explain its contract.
- **2 — Working knowledge:** Explains the normal case and a relevant limitation.
- **3 — Strong:** Covers edge cases, failure handling and a reproducible test.
- **4 — Production reasoning:** Also discusses compatibility, security, observability and operational trade-offs.


## Catalogue source map — claim review pending

The following topic-specific source candidates are mapped for this record. The section labels identify intended reading locations; they do not assert that every claim in this record has been independently verified.

- [PHP Manual — Error handling](https://www.php.net/manual/en/language.errors.php) — Errors, Throwable hierarchy and diagnostics; use this canonical page, not legacy guessed exception URLs..
- [PHP Manual — Throwable interface](https://www.php.net/manual/en/class.throwable.php) — Throwable base interface for thrown Error and Exception objects..

## Source research

## Further reading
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
