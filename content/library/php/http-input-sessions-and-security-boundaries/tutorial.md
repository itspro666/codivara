# HTTP input, sessions and security boundaries — PHP practical tutorial

## Outcome
Build and explain a small implementation that demonstrates the central contract of this topic. Do not stop when the happy path works: show what happens when inputs are malformed, assumptions are violated or the runtime environment differs from the one used during development.

## Step 1 — Establish the environment
Run `php -v` and `php --ini`. Record the exact patch release, SAPI, loaded configuration and required extensions. For a web application, repeat the inspection through the actual PHP-FPM or web SAPI; CLI output is not evidence of FPM configuration. Use the PHP 8.4-compatible syntax in this lab. If you experiment with PHP 8.5, keep that experiment separate and label it.

## Step 2 — Read the contract
HTTP input is untrusted even when it arrives through a typed framework request object. Session identifiers are bearer credentials; cookie flags, rotation, expiry, CSRF defenses, output encoding and authorization checks must be designed together.

Before changing the example, write down:
1. Which values are accepted?
2. Which invariants must always hold?
3. What result is returned or emitted?
4. Which state can change?
5. Which errors can occur, and who is responsible for handling them?

## Step 3 — Run the focused example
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

Save the code as `topic-smoke.php` and run `php -l topic-smoke.php` followed by `php topic-smoke.php`. Record both exit codes and the exact runtime version. A syntax check is not a runtime test, and a successful CLI run is not a web-SAPI integration test.

## Step 4 — Extend with boundary cases
1. Test missing, malformed, oversized and repeated HTTP parameters; enforce server-side size and format limits.
2. Verify session ID rotation after authentication and privilege changes; test Secure, HttpOnly and SameSite cookie attributes over HTTPS.
3. Test CSRF defenses on state-changing cookie-authenticated requests and authorization for another user's resource.

For each case, record input, expected behavior, observed output, exit code and any stderr. If a case depends on an external system, identify the missing dependency rather than replacing the result with an assumption.

## Step 5 — Investigate failure modes
- **Trusting client-side validation or hidden form fields as authorization.** Reproduce the condition in a small isolated test, identify the responsible layer, and document the safe correction.
- **Storing secrets or sensitive personal data in session identifiers or URLs.** Reproduce the condition in a small isolated test, identify the responsible layer, and document the safe correction.
- **Escaping output for the wrong context or assuming one encoding function solves every injection class.** Reproduce the condition in a small isolated test, identify the responsible layer, and document the safe correction.

Do not “fix” a failure by suppressing warnings or catching every throwable. Preserve enough context to diagnose the issue while keeping secrets and sensitive values out of logs and user-visible responses.

## Step 6 — Review and explain
Answer these questions in your own words:
- What guarantee does the language or API provide?
- What depends on PHP version, SAPI, extension or external service?
- What is the smallest useful test that would catch a regression?
- Which assumption would be dangerous to carry into production?

## Completion criteria
- [ ] `php -l` passes on the recorded runtime.
- [ ] The focused example runs and its output is captured.
- [ ] Boundary and invalid cases have been executed or explicitly marked blocked.
- [ ] No test result is inferred from reading code.
- [ ] The implementation has a clear contract and no hidden unsafe fallback.
- [ ] Source claims and compatibility statements receive independent review.


## Catalogue source map — claim review pending

The following topic-specific source candidates are mapped for this record. The section labels identify intended reading locations; they do not assert that every claim in this record has been independently verified.

- [PHP Manual — Sessions](https://www.php.net/manual/en/features.sessions.php) — Session lifecycle, cookies and server-side session data..
- [PHP Manual — Security](https://www.php.net/manual/en/security.php) — General security model and user-supplied data boundaries..

## Source research

## Official reading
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
