# Classes, objects, traits and interfaces — PHP reference

## Learning objective and scope
Object-oriented PHP separates public contracts from implementation details. Interfaces define capabilities, traits reuse implementation, inheritance models an is-a relationship, and composition often provides a more controlled reuse boundary.

This topic is taught against a PHP 8.4 compatibility baseline so that the examples can be checked on the available local PHP 8.4 runtime. PHP 8.5-only language or standard-library features must be labelled separately and must not be presented as available in PHP 8.4. The official PHP support matrix and migration guides are authoritative for release lifecycle and version-specific changes; a broad “PHP 8.x” label is not precise enough for a production compatibility claim.

## Core model
Start by identifying the boundary being discussed: language syntax, built-in library, extension, SAPI, framework or deployment configuration. State the inputs, observable outputs, side effects and failure modes. Then identify which behavior is guaranteed by the language or API and which depends on the selected runtime, extension, database, web server or operating system.

A correct implementation makes its assumptions visible. Validate external data at the boundary, preserve invariants inside the domain, and make failures observable without exposing secrets. Prefer explicit types and narrow interfaces, but do not confuse primitive type declarations with complete business validation.

## Worked example
```php
<?php
interface DiscountPolicy {
    public function apply(int $subtotalCents): int;
}
final class PercentageDiscount implements DiscountPolicy {
    public function __construct(private readonly int $percent) {
        if ($percent < 0 || $percent > 100) {
            throw new InvalidArgumentException("percent must be 0..100");
        }
    }
    public function apply(int $subtotalCents): int {
        if ($subtotalCents < 0) {
            throw new InvalidArgumentException("subtotal must be non-negative");
        }
        return intdiv($subtotalCents * (100 - $this->percent), 100);
    }
}
echo (new PercentageDiscount(10))->apply(2500), PHP_EOL;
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
- Reject invalid constructor state and verify readonly properties cannot be reassigned after initialization.
- Create a second implementation of the interface and run the same contract tests against both.
- Test trait method conflicts and visibility adaptations if traits are used.

## Common failure modes
- Using inheritance only to reuse a few methods.
- Treating traits as a substitute for a stable interface contract.
- Leaving mutable public properties that allow invariants to be bypassed.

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
- [Classes and objects](https://www.php.net/manual/en/language.oop5.php) — Class declarations, properties, methods and inheritance.
- [Interfaces](https://www.php.net/manual/en/language.oop5.interfaces.php) — Public contracts and implementation.
- [Traits](https://www.php.net/manual/en/language.oop5.traits.php) — Horizontal code reuse and conflict resolution.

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
