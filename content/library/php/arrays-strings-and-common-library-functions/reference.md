# Arrays, strings and common library functions — PHP reference

## Learning objective and scope
PHP arrays are ordered maps that can act as lists, dictionaries and mixed-key collections. String operations are byte-oriented unless a multibyte-aware API is selected, so encoding assumptions must be explicit.

This topic is taught against a PHP 8.4 compatibility baseline so that the examples can be checked on the available local PHP 8.4 runtime. PHP 8.5-only language or standard-library features must be labelled separately and must not be presented as available in PHP 8.4. The official PHP support matrix and migration guides are authoritative for release lifecycle and version-specific changes; a broad “PHP 8.x” label is not precise enough for a production compatibility claim.

## Core model
Start by identifying the boundary being discussed: language syntax, built-in library, extension, SAPI, framework or deployment configuration. State the inputs, observable outputs, side effects and failure modes. Then identify which behavior is guaranteed by the language or API and which depends on the selected runtime, extension, database, web server or operating system.

A correct implementation makes its assumptions visible. Validate external data at the boundary, preserve invariants inside the domain, and make failures observable without exposing secrets. Prefer explicit types and narrow interfaces, but do not confuse primitive type declarations with complete business validation.

## Worked example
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

The example is intentionally small enough to inspect. It is a focused executable starting point, not proof that every production concern in this topic has been solved. Read the code and explain each precondition, branch, side effect and failure path before extending it.

## Engineering guidance
- Define the contract before choosing an implementation.
- Keep untrusted input distinct from validated domain values.
- Prefer explicit dependencies and deterministic behavior over hidden global state.
- Make resource ownership, cleanup and failure propagation visible.
- Record PHP version, SAPI, extensions and configuration for reproducibility.
- Add integration tests where behavior depends on a database, web server or extension.

## Boundary and failure analysis
- Test list arrays with sparse numeric keys after unset and reindex only when list semantics are required.
- Use multibyte-aware functions for UTF-8 text and test characters outside ASCII.
- Check array_filter and array_map behavior with keys and empty input; avoid accidental key loss.

## Common failure modes
- Assuming every PHP array is a zero-based list.
- Using strlen or substr as character-count operations for arbitrary UTF-8 text.
- Mutating arrays while iterating without understanding copy-on-write and references.

## Review checklist
- [ ] The PHP baseline and any version-specific feature are stated precisely.
- [ ] Public inputs, outputs, side effects and failure modes are documented.
- [ ] Invalid and boundary inputs have explicit tests.
- [ ] External dependencies and SAPI assumptions are identified.
- [ ] Logs and errors do not leak credentials, tokens or private request data.
- [ ] Code has been checked with the exact intended runtime and the evidence is recorded.
- [ ] Independent technical and editorial review remains pending until explicitly completed.

## Source research

## Official source research map
- [Arrays](https://www.php.net/manual/en/language.types.array.php) — Ordered maps, keys and array semantics.
- [Array functions](https://www.php.net/manual/en/ref.array.php) — Transformation, filtering and reduction APIs.
- [Strings](https://www.php.net/manual/en/language.types.string.php) — String representation and byte semantics.
- [Multibyte strings](https://www.php.net/manual/en/book.mbstring.php) — Multibyte-aware string processing.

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
