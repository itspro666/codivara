# PDO database access and transactions — PHP practical tutorial

## Outcome
Build and explain a small implementation that demonstrates the central contract of this topic. Do not stop when the happy path works: show what happens when inputs are malformed, assumptions are violated or the runtime environment differs from the one used during development.

## Step 1 — Establish the environment
Run `php -v` and `php --ini`. Record the exact patch release, SAPI, loaded configuration and required extensions. For a web application, repeat the inspection through the actual PHP-FPM or web SAPI; CLI output is not evidence of FPM configuration. Use the PHP 8.4-compatible syntax in this lab. If you experiment with PHP 8.5, keep that experiment separate and label it.

## Step 2 — Read the contract
PDO provides a consistent database access interface, but SQL dialects, isolation levels, locking and driver behavior remain database-specific. Prepared statements separate parameter values from SQL structure; transactions group related operations into a commit-or-rollback unit.

Before changing the example, write down:
1. Which values are accepted?
2. Which invariants must always hold?
3. What result is returned or emitted?
4. Which state can change?
5. Which errors can occur, and who is responsible for handling them?

## Step 3 — Run the focused example
```php
<?php
$pdo = new PDO(
    'sqlite::memory:',
    null,
    null,
    [PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION]
);
$pdo->exec('CREATE TABLE account (id INTEGER PRIMARY KEY, balance INTEGER NOT NULL)');
$pdo->beginTransaction();
try {
    $insert = $pdo->prepare('INSERT INTO account (id, balance) VALUES (:id, :balance)');
    $insert->execute(['id' => 1, 'balance' => 5000]);
    $pdo->commit();
} catch (Throwable $e) {
    if ($pdo->inTransaction()) {
        $pdo->rollBack();
    }
    throw $e;
}
echo $pdo->query('SELECT balance FROM account WHERE id = 1')->fetchColumn(), PHP_EOL;
```

Save the code as `topic-smoke.php` and run `php -l topic-smoke.php` followed by `php topic-smoke.php`. Record both exit codes and the exact runtime version. A syntax check is not a runtime test, and a successful CLI run is not a web-SAPI integration test.

## Step 4 — Extend with boundary cases
1. Run prepared-statement tests with quotes and SQL-looking input; confirm the value is data, not executable SQL.
2. Force an exception between writes and verify rollback leaves no partial state.
3. Test duplicate keys, insufficient balance, concurrent updates and deadlock retry policy against the production database engine.

For each case, record input, expected behavior, observed output, exit code and any stderr. If a case depends on an external system, identify the missing dependency rather than replacing the result with an assumption.

## Step 5 — Investigate failure modes
- **Interpolating untrusted values into SQL strings.** Reproduce the condition in a small isolated test, identify the responsible layer, and document the safe correction.
- **Assuming placeholders can bind table names or sort directions.** Reproduce the condition in a small isolated test, identify the responsible layer, and document the safe correction.
- **Assuming SQLite tests prove MySQL or PostgreSQL locking and isolation behavior.** Reproduce the condition in a small isolated test, identify the responsible layer, and document the safe correction.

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

## Source research

## Official reading
- [PDO](https://www.php.net/manual/en/book.pdo.php) — PDO connections, statements and transactions.
- [Prepared statements](https://www.php.net/manual/en/pdo.prepared-statements.php) — Parameter binding and statement execution.
- [Transactions](https://www.php.net/manual/en/pdo.transactions.php) — Transaction boundaries and driver caveats.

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
