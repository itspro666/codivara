# PHP runtime, CLI and web execution model — PHP reference

## Learning objective and scope
PHP source is parsed and executed by a runtime whose behavior is shaped by the selected SAPI, configuration, extensions, working directory and request lifecycle. A CLI process and a PHP-FPM request are not interchangeable environments.

This topic is taught against a PHP 8.4 compatibility baseline so that the examples can be checked on the available local PHP 8.4 runtime. PHP 8.5-only language or standard-library features must be labelled separately and must not be presented as available in PHP 8.4. The official PHP support matrix and migration guides are authoritative for release lifecycle and version-specific changes; a broad “PHP 8.x” label is not precise enough for a production compatibility claim.

## Core model
Start by identifying the boundary being discussed: language syntax, built-in library, extension, SAPI, framework or deployment configuration. State the inputs, observable outputs, side effects and failure modes. Then identify which behavior is guaranteed by the language or API and which depends on the selected runtime, extension, database, web server or operating system.

A correct implementation makes its assumptions visible. Validate external data at the boundary, preserve invariants inside the domain, and make failures observable without exposing secrets. Prefer explicit types and narrow interfaces, but do not confuse primitive type declarations with complete business validation.

## Worked example
```php
<?php
printf("SAPI=%s PHP=%s\n", PHP_SAPI, PHP_VERSION);
printf("cwd=%s\n", getcwd() ?: "(unavailable)");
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
- Run the script from its directory and from a different working directory; compare relative-path behavior.
- Record PHP_VERSION, PHP_SAPI, loaded extensions and relevant ini values in a diagnostic report.
- Run the same application entry point under CLI and the intended web SAPI; document differences instead of assuming parity.

## Common failure modes
- Assuming CLI and FPM share identical ini files or environment variables.
- Treating request-scoped globals as durable storage between requests.
- Depending on the current working directory for production file paths.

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

- [PHP Manual — Installation and configuration](https://www.php.net/manual/en/install.php) — Installation, SAPIs and configuration..
- [PHP Manual — Basic syntax](https://www.php.net/manual/en/language.basic-syntax.php) — PHP source-file syntax and execution entry points..

## Source research

## Official source research map
- [PHP CLI usage](https://www.php.net/manual/en/features.commandline.php) — CLI invocation, options and execution context.
- [PHP-FPM](https://www.php.net/manual/en/install.fpm.php) — FastCGI Process Manager and pool configuration.
- [Configuration file](https://www.php.net/manual/en/configuration.file.php) — php.ini loading and configuration directives.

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
