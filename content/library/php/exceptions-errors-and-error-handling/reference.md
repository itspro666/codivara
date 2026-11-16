# Exceptions, errors and error handling — PHP reference

## Learning objective and scope
PHP has throwable exceptions and engine errors that implement Throwable. Applications should catch failures at boundaries where they can add context, recover, translate or safely report them; broad catches should not silently hide defects.

This topic is taught against a PHP 8.4 compatibility baseline so that the examples can be checked on the available local PHP 8.4 runtime. PHP 8.5-only language or standard-library features must be labelled separately and must not be presented as available in PHP 8.4. The official PHP support matrix and migration guides are authoritative for release lifecycle and version-specific changes; a broad “PHP 8.x” label is not precise enough for a production compatibility claim.

## Core model
Start by identifying the boundary being discussed: language syntax, built-in library, extension, SAPI, framework or deployment configuration. State the inputs, observable outputs, side effects and failure modes. Then identify which behavior is guaranteed by the language or API and which depends on the selected runtime, extension, database, web server or operating system.

A correct implementation makes its assumptions visible. Validate external data at the boundary, preserve invariants inside the domain, and make failures observable without exposing secrets. Prefer explicit types and narrow interfaces, but do not confuse primitive type declarations with complete business validation.

## Worked example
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

The example is intentionally small enough to inspect. It is a focused executable starting point, not proof that every production concern in this topic has been solved. Read the code and explain each precondition, branch, side effect and failure path before extending it.

## Engineering guidance
- Define the contract before choosing an implementation.
- Keep untrusted input distinct from validated domain values.
- Prefer explicit dependencies and deterministic behavior over hidden global state.
- Make resource ownership, cleanup and failure propagation visible.
- Record PHP version, SAPI, extensions and configuration for reproducibility.
- Add integration tests where behavior depends on a database, web server or extension.

## Boundary and failure analysis
- Test malformed, zero, negative, leading-zero and integer-overflow inputs.
- Verify finally cleanup executes when the protected operation throws.
- Ensure logs retain diagnostic context while user-facing responses do not expose stack traces or secrets.

## Common failure modes
- Catching Throwable everywhere and continuing with corrupted state.
- Returning false for some failures and throwing for others without a documented contract.
- Displaying exception messages or traces directly to remote users.

## Review checklist
- [ ] The PHP baseline and any version-specific feature are stated precisely.
- [ ] Public inputs, outputs, side effects and failure modes are documented.
- [ ] Invalid and boundary inputs have explicit tests.
- [ ] External dependencies and SAPI assumptions are identified.
- [ ] Logs and errors do not leak credentials, tokens or private request data.
- [ ] Code has been checked with the exact intended runtime and the evidence is recorded.
- [ ] Independent technical and editorial review remains pending until explicitly completed.


## Catalogue source map — V75 claim-to-source review completed; independent editorial review pending

The following topic-specific source candidates are mapped for this record. The section labels identify intended reading locations; they do not assert that every claim in this record has been independently verified.

- [PHP Manual — Error handling](https://www.php.net/manual/en/language.errors.php) — Errors, Throwable hierarchy and diagnostics; use this canonical page, not legacy guessed exception URLs..
- [PHP Manual — Throwable interface](https://www.php.net/manual/en/class.throwable.php) — Throwable base interface for thrown Error and Exception objects..

## Source research

## Official source research map
- [Exceptions](https://www.php.net/manual/en/language.exceptions.php) — Throw, catch, finally and exception chaining.
- [Errors](https://www.php.net/manual/en/class.error.php) — Engine errors and Throwable hierarchy.
- [Error handling](https://www.php.net/manual/en/book.errorfunc.php) — Error reporting and handlers.

These links are official research starting points. The authoring batch has mapped topic-relevant chapters, but the presence of a URL does not certify every claim in this document. Review each substantive claim against its exact cited section, check compatibility and licensing, and record independent approval before publication.

---
Status: DRAFT
Language: PHP
Version baseline: PHP 8.4 compatibility baseline; PHP 8.5 feature notes are version-labelled; local runtime evidence uses PHP 8.4.24 CLI
Toolchain policy: record exact php -v, SAPI, loaded ini files and extensions; CLI checks do not certify PHP-FPM or production deployment behavior
Primary source portal: https://www.php.net/manual/en/
Exact topic section: TOPIC_SPECIFIC_SOURCE_MAP_REVIEW_PENDING
Code verification: LOCAL_CLI_SMOKE_CHECK_PENDING_INDEPENDENT_REVIEW
Editorial review: PENDING_INDEPENDENT_REVIEW
Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
Publication: NOT_PUBLISHED


## V75 PHP error-source corrections

The previous generic error-handling URL did not return a readable manual page. The official PHP Errors, Exceptions and Throwable pages below provide the distinct error and exception contracts.

- [PHP Exceptions manual](https://www.php.net/manual/en/language.exceptions.php) — Throw, try/catch/finally, exception propagation and PHP 8 behavior.
- [PHP Throwable interface manual](https://www.php.net/manual/en/class.throwable.php) — Throwable base interface for Error and Exception.
