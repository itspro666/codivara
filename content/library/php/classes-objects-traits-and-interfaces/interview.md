# Classes, objects, traits and interfaces — PHP interview preparation

## What interviewers are assessing
A strong candidate can explain the underlying model, choose a suitable design, reason about invalid states and describe how the behavior would be tested. Avoid memorized definitions without a concrete example. State the PHP version and environment when the answer depends on a versioned feature or SAPI.

## Topic briefing
Object-oriented PHP separates public contracts from implementation details. Interfaces define capabilities, traits reuse implementation, inheritance models an is-a relationship, and composition often provides a more controlled reuse boundary.

## Core example to discuss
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

Explain the input contract, each branch, the output and any failure behavior. Then identify what the example does not prove. A small demonstration should not be described as production-ready merely because it executes.

## Questions and answer rubric
### 1. How do interfaces, traits and abstract classes differ?
**Strong-answer points:** Compare the contracts and responsibilities of interfaces, traits and abstract classes; include a concrete example and a trait-conflict or inheritance limitation.
### 2. When is composition preferable to inheritance?
**Strong-answer points:** Explain how composition changes coupling and testability compared with inheritance; identify the dependency boundary and show how it can be substituted in a test.
### 3. How can a class protect its invariants?
**Strong-answer points:** Describe how constructors, visibility, validation and controlled mutation preserve class invariants; include an invalid-state example that must be rejected.

## Scenario prompts
1. A teammate reports that the code works on their laptop but fails in production. What environment details do you collect first?
2. A reviewer finds an edge case that violates the intended invariant. How do you reproduce it, fix it and prevent regression?
3. A dependency or runtime upgrade changes observable behavior. How do you assess compatibility and deploy safely?

A complete answer should include a reproducible test, the expected result, the observed result and the boundary at which the behavior is guaranteed. If the question involves external services or databases, explain the integration test needed rather than claiming a local unit test proves it.

## Common weak answers
- Using inheritance only to reuse a few methods.
- Treating traits as a substitute for a stable interface contract.
- Leaving mutable public properties that allow invariants to be bypassed.

## Model explanation
An interface describes what an implementation promises; a trait supplies reusable implementation; an abstract class can combine shared state and partial behavior. Composition keeps dependencies explicit and reduces fragile inheritance coupling.

## Self-assessment rubric
- **0 — Incorrect:** Confuses the central PHP behavior or gives unsafe guidance.
- **1 — Vocabulary only:** Names the API but cannot explain its contract.
- **2 — Working knowledge:** Explains the normal case and a relevant limitation.
- **3 — Strong:** Covers edge cases, failure handling and a reproducible test.
- **4 — Production reasoning:** Also discusses compatibility, security, observability and operational trade-offs.

## Source research

## Further reading
- [Classes and objects](https://www.php.net/manual/en/language.oop5.php) — Class declarations, properties, methods and inheritance.
- [Interfaces](https://www.php.net/manual/en/language.oop5.interfaces.php) — Public contracts and implementation.
- [Traits](https://www.php.net/manual/en/language.oop5.traits.php) — Horizontal code reuse and conflict resolution.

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
