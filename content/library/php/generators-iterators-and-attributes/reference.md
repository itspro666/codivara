# Generators, iterators and attributes — PHP reference

## Learning objective and scope
Generators provide lazy iteration using yield, allowing a producer to suspend and resume without materializing an entire result set. Iterator interfaces define traversal contracts, while attributes attach structured metadata that reflection can inspect.

This topic is taught against a PHP 8.4 compatibility baseline so that the examples can be checked on the available local PHP 8.4 runtime. PHP 8.5-only language or standard-library features must be labelled separately and must not be presented as available in PHP 8.4. The official PHP support matrix and migration guides are authoritative for release lifecycle and version-specific changes; a broad “PHP 8.x” label is not precise enough for a production compatibility claim.

## Core model
Start by identifying the boundary being discussed: language syntax, built-in library, extension, SAPI, framework or deployment configuration. State the inputs, observable outputs, side effects and failure modes. Then identify which behavior is guaranteed by the language or API and which depends on the selected runtime, extension, database, web server or operating system.

A correct implementation makes its assumptions visible. Validate external data at the boundary, preserve invariants inside the domain, and make failures observable without exposing secrets. Prefer explicit types and narrow interfaces, but do not confuse primitive type declarations with complete business validation.

## Worked example
```php
<?php
function chunks(array $values, int $size): Generator {
    if ($size < 1) {
        throw new InvalidArgumentException("size must be positive");
    }
    foreach (array_chunk($values, $size) as $index => $chunk) {
        yield $index => $chunk;
    }
}
foreach (chunks([1, 2, 3, 4, 5], 2) as $index => $chunk) {
    printf("%d:%s\n", $index, implode(",", $chunk));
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
- Use a large generated sequence and measure peak memory against an eager array implementation.
- Verify generator keys, early termination and exceptions raised during iteration.
- Reflect on an attributed class and validate attribute arguments before using metadata.

## Common failure modes
- Assuming a generator can be rewound after it has been exhausted.
- Ignoring exceptions that occur only when iteration advances.
- Treating attributes as executable behavior; application code must interpret them.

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

- [PHP Manual — Iterators](https://www.php.net/manual/en/language.oop5.iterations.php) — Iterator and Traversable interfaces..
- [PHP Manual — Attributes](https://www.php.net/manual/en/language.attributes.overview.php) — Attribute syntax and reflection access..

## Source research

## Official source research map
- [Generators](https://www.php.net/manual/en/language.generators.php) — yield, generator lifecycle and delegation.
- [Iterators](https://www.php.net/manual/en/spl.iterators.php) — SPL iterator interfaces and implementations.
- [Attributes](https://www.php.net/manual/en/language.attributes.php) — Structured metadata and reflection.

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
