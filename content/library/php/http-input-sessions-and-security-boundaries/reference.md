# HTTP input, sessions and security boundaries — PHP reference

## Learning objective and scope
HTTP input is untrusted even when it arrives through a typed framework request object. Session identifiers are bearer credentials; cookie flags, rotation, expiry, CSRF defenses, output encoding and authorization checks must be designed together.

This topic is taught against a PHP 8.4 compatibility baseline so that the examples can be checked on the available local PHP 8.4 runtime. PHP 8.5-only language or standard-library features must be labelled separately and must not be presented as available in PHP 8.4. The official PHP support matrix and migration guides are authoritative for release lifecycle and version-specific changes; a broad “PHP 8.x” label is not precise enough for a production compatibility claim.

## Core model
Start by identifying the boundary being discussed: language syntax, built-in library, extension, SAPI, framework or deployment configuration. State the inputs, observable outputs, side effects and failure modes. Then identify which behavior is guaranteed by the language or API and which depends on the selected runtime, extension, database, web server or operating system.

A correct implementation makes its assumptions visible. Validate external data at the boundary, preserve invariants inside the domain, and make failures observable without exposing secrets. Prefer explicit types and narrow interfaces, but do not confuse primitive type declarations with complete business validation.

## Worked example
```php
<?php
session_set_cookie_params([
    'httponly' => true,
    'secure' => true,
    'samesite' => 'Lax',
]);
session_start();
if (!isset($_SESSION['user_id'])) {
    http_response_code(401);
    exit("Authentication required");
}
$userId = filter_var($_SESSION['user_id'], FILTER_VALIDATE_INT);
if ($userId === false || $userId < 1) {
    session_destroy();
    http_response_code(401);
    exit("Invalid session");
}
echo "Authenticated request accepted", PHP_EOL;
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
- Test missing, malformed, oversized and repeated HTTP parameters; enforce server-side size and format limits.
- Verify session ID rotation after authentication and privilege changes; test Secure, HttpOnly and SameSite cookie attributes over HTTPS.
- Test CSRF defenses on state-changing cookie-authenticated requests and authorization for another user's resource.

## Common failure modes
- Trusting client-side validation or hidden form fields as authorization.
- Storing secrets or sensitive personal data in session identifiers or URLs.
- Escaping output for the wrong context or assuming one encoding function solves every injection class.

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

- [PHP Manual — Sessions](https://www.php.net/manual/en/features.sessions.php) — Session lifecycle, cookies and server-side session data..
- [PHP Manual — Security](https://www.php.net/manual/en/security.php) — General security model and user-supplied data boundaries..

## Source research

## Official source research map
- [Filtering input](https://www.php.net/manual/en/book.filter.php) — Input validation and sanitization APIs.
- [Sessions](https://www.php.net/manual/en/book.session.php) — Session lifecycle and cookie configuration.
- [Password hashing](https://www.php.net/manual/en/book.password.php) — Password hashing and verification.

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
