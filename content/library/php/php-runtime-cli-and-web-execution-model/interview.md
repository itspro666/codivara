# PHP runtime, CLI and web execution model — PHP interview preparation

## What interviewers are assessing
A strong candidate can explain the underlying model, choose a suitable design, reason about invalid states and describe how the behavior would be tested. Avoid memorized definitions without a concrete example. State the PHP version and environment when the answer depends on a versioned feature or SAPI.

## Topic briefing
PHP source is parsed and executed by a runtime whose behavior is shaped by the selected SAPI, configuration, extensions, working directory and request lifecycle. A CLI process and a PHP-FPM request are not interchangeable environments.

## Core example to discuss
```php
<?php
printf("SAPI=%s PHP=%s\n", PHP_SAPI, PHP_VERSION);
printf("cwd=%s\n", getcwd() ?: "(unavailable)");
```

Explain the input contract, each branch, the output and any failure behavior. Then identify what the example does not prove. A small demonstration should not be described as production-ready merely because it executes.

## Questions and answer rubric
### 1. Explain the lifecycle difference between a CLI process and a PHP-FPM request.
**Strong-answer points:** Compare process lifetime, request lifecycle, input/output and state persistence between CLI and PHP-FPM; state which assumptions do not transfer.
### 2. Why can a script pass locally under CLI and fail in production FPM?
**Strong-answer points:** List the SAPI, PHP version, ini files, extensions, environment and permissions that can differ between local CLI and production FPM.
### 3. Which runtime facts should be captured in a reproducible bug report?
**Strong-answer points:** Build a reproducible runtime report from version, SAPI, loaded configuration and extension data while excluding secrets and sensitive environment values.

## Scenario prompts
1. A teammate reports that the code works on their laptop but fails in production. What environment details do you collect first?
2. A reviewer finds an edge case that violates the intended invariant. How do you reproduce it, fix it and prevent regression?
3. A dependency or runtime upgrade changes observable behavior. How do you assess compatibility and deploy safely?

A complete answer should include a reproducible test, the expected result, the observed result and the boundary at which the behavior is guaranteed. If the question involves external services or databases, explain the integration test needed rather than claiming a local unit test proves it.

## Common weak answers
- Assuming CLI and FPM share identical ini files or environment variables.
- Treating request-scoped globals as durable storage between requests.
- Depending on the current working directory for production file paths.

## Model explanation
A reliable report records the exact PHP version, SAPI, loaded configuration file, scanned ini files, extensions, environment, working directory and relevant request limits. CLI and FPM may load different configuration and have different process lifetimes.

## Self-assessment rubric
- **0 — Incorrect:** Confuses the central PHP behavior or gives unsafe guidance.
- **1 — Vocabulary only:** Names the API but cannot explain its contract.
- **2 — Working knowledge:** Explains the normal case and a relevant limitation.
- **3 — Strong:** Covers edge cases, failure handling and a reproducible test.
- **4 — Production reasoning:** Also discusses compatibility, security, observability and operational trade-offs.


## Catalogue source map — claim review pending

The following topic-specific source candidates are mapped for this record. The section labels identify intended reading locations; they do not assert that every claim in this record has been independently verified.

- [PHP Manual — Installation and configuration](https://www.php.net/manual/en/install.php) — Installation, SAPIs and configuration..
- [PHP Manual — Basic syntax](https://www.php.net/manual/en/language.basic-syntax.php) — PHP source-file syntax and execution entry points..

## Source research

## Further reading
- [PHP CLI usage](https://www.php.net/manual/en/features.commandline.php) — CLI invocation, options and execution context.
- [PHP-FPM](https://www.php.net/manual/en/install.fpm.php) — FastCGI Process Manager and pool configuration.
- [Configuration file](https://www.php.net/manual/en/configuration.file.php) — php.ini loading and configuration directives.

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
