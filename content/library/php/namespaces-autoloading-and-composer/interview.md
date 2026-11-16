# Namespaces, autoloading and Composer — PHP interview preparation

## What interviewers are assessing
A strong candidate can explain the underlying model, choose a suitable design, reason about invalid states and describe how the behavior would be tested. Avoid memorized definitions without a concrete example. State the PHP version and environment when the answer depends on a versioned feature or SAPI.

## Topic briefing
Namespaces organize symbols and prevent accidental name collisions. Composer resolves declared package dependencies and generates autoload metadata; dependency constraints, lockfiles and scripts are part of reproducible application builds.

## Core example to discuss
```php
<?php
namespace Demo\Billing;
final class InvoiceNumber {
    public function __construct(public readonly string $value) {
        if (!preg_match('/^INV-[0-9]{6}$/D', $value)) {
            throw new \InvalidArgumentException("Invalid invoice number");
        }
    }
}
$number = new InvoiceNumber("INV-000042");
echo $number->value, PHP_EOL;
```

Explain the input contract, each branch, the output and any failure behavior. Then identify what the example does not prove. A small demonstration should not be described as production-ready merely because it executes.

## Questions and answer rubric
### 1. What is the role of composer.lock?
**Strong-answer points:** Explain how composer.lock pins the resolved dependency graph and why it belongs in reproducible application deployments.
### 2. How does PSR-4 map namespaces to files?
**Strong-answer points:** Trace a namespaced class to its file using the PSR-4 prefix and directory mapping, including case-sensitive filesystem concerns.
### 3. Why should production deployments use composer install rather than an unconstrained update?
**Strong-answer points:** Compare composer install and composer update in a deployment pipeline; explain how lock-file enforcement prevents unreviewed dependency drift.

## Scenario prompts
1. A teammate reports that the code works on their laptop but fails in production. What environment details do you collect first?
2. A reviewer finds an edge case that violates the intended invariant. How do you reproduce it, fix it and prevent regression?
3. A dependency or runtime upgrade changes observable behavior. How do you assess compatibility and deploy safely?

A complete answer should include a reproducible test, the expected result, the observed result and the boundary at which the behavior is guaranteed. If the question involves external services or databases, explain the integration test needed rather than claiming a local unit test proves it.

## Common weak answers
- Committing composer.json but omitting composer.lock for an application.
- Assuming autoloading makes arbitrary files or global functions discoverable.
- Using broad version constraints without reviewing dependency updates.

## Model explanation
composer.json declares acceptable dependency constraints; composer.lock records the resolved package graph. Application builds should install the locked graph reproducibly, review updates deliberately and generate production autoload metadata as part of the build.

## Self-assessment rubric
- **0 — Incorrect:** Confuses the central PHP behavior or gives unsafe guidance.
- **1 — Vocabulary only:** Names the API but cannot explain its contract.
- **2 — Working knowledge:** Explains the normal case and a relevant limitation.
- **3 — Strong:** Covers edge cases, failure handling and a reproducible test.
- **4 — Production reasoning:** Also discusses compatibility, security, observability and operational trade-offs.


## Catalogue source map — claim review pending

The following topic-specific source candidates are mapped for this record. The section labels identify intended reading locations; they do not assert that every claim in this record has been independently verified.

- [PHP Manual — Autoloading](https://www.php.net/manual/en/language.oop5.autoload.php) — Autoloading classes and SPL autoload registration..

## Source research

## Further reading
- [Namespaces](https://www.php.net/manual/en/language.namespaces.php) — Namespace declaration and name resolution.
- [Composer basics](https://getcomposer.org/doc/01-basic-usage.md) — Dependency declarations and lockfile workflow.
- [Autoloading](https://getcomposer.org/doc/04-schema.md#autoload) — Composer autoload schema and PSR-4.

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
