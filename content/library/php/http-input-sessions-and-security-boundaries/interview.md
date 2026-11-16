# HTTP input, sessions and security boundaries — PHP interview preparation

## What interviewers are assessing
A strong candidate can explain the underlying model, choose a suitable design, reason about invalid states and describe how the behavior would be tested. Avoid memorized definitions without a concrete example. State the PHP version and environment when the answer depends on a versioned feature or SAPI.

## Topic briefing
HTTP input is untrusted even when it arrives through a typed framework request object. Session identifiers are bearer credentials; cookie flags, rotation, expiry, CSRF defenses, output encoding and authorization checks must be designed together.

## Core example to discuss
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

Explain the input contract, each branch, the output and any failure behavior. Then identify what the example does not prove. A small demonstration should not be described as production-ready merely because it executes.

## Questions and answer rubric
### 1. Why is authentication not the same as authorization?
**Strong-answer points:** Distinguish authentication from authorization and identify the server-side resource/action check that must run after identity is established.
### 2. What does SameSite protect against, and what does it not replace?
**Strong-answer points:** Explain the cross-site request protections SameSite can contribute, then name the CSRF, origin and session controls it does not replace.
### 3. Why should a session identifier be rotated after login?
**Strong-answer points:** Describe session fixation risk and the required identifier rotation after privilege change, including safe invalidation and cookie handling.

## Scenario prompts
1. A teammate reports that the code works on their laptop but fails in production. What environment details do you collect first?
2. A reviewer finds an edge case that violates the intended invariant. How do you reproduce it, fix it and prevent regression?
3. A dependency or runtime upgrade changes observable behavior. How do you assess compatibility and deploy safely?

A complete answer should include a reproducible test, the expected result, the observed result and the boundary at which the behavior is guaranteed. If the question involves external services or databases, explain the integration test needed rather than claiming a local unit test proves it.

## Common weak answers
- Trusting client-side validation or hidden form fields as authorization.
- Storing secrets or sensitive personal data in session identifiers or URLs.
- Escaping output for the wrong context or assuming one encoding function solves every injection class.

## Model explanation
Authentication establishes identity; authorization decides whether that identity may perform the requested action on the requested object. Session rotation reduces session-fixation risk, while CSRF defenses, output-context encoding and object-level authorization address separate threats.

## Self-assessment rubric
- **0 — Incorrect:** Confuses the central PHP behavior or gives unsafe guidance.
- **1 — Vocabulary only:** Names the API but cannot explain its contract.
- **2 — Working knowledge:** Explains the normal case and a relevant limitation.
- **3 — Strong:** Covers edge cases, failure handling and a reproducible test.
- **4 — Production reasoning:** Also discusses compatibility, security, observability and operational trade-offs.


## Catalogue source map — claim review pending

The following topic-specific source candidates are mapped for this record. The section labels identify intended reading locations; they do not assert that every claim in this record has been independently verified.

- [PHP Manual — Sessions](https://www.php.net/manual/en/features.sessions.php) — Session lifecycle, cookies and server-side session data..
- [PHP Manual — Security](https://www.php.net/manual/en/security.php) — General security model and user-supplied data boundaries..

## Source research

## Further reading
- [Filtering input](https://www.php.net/manual/en/book.filter.php) — Input validation and sanitization APIs.
- [Sessions](https://www.php.net/manual/en/book.session.php) — Session lifecycle and cookie configuration.
- [Password hashing](https://www.php.net/manual/en/book.password.php) — Password hashing and verification.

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
