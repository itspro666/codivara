# PDO database access and transactions — PHP interview preparation

## What interviewers are assessing
A strong candidate can explain the underlying model, choose a suitable design, reason about invalid states and describe how the behavior would be tested. Avoid memorized definitions without a concrete example. State the PHP version and environment when the answer depends on a versioned feature or SAPI.

## Topic briefing
PDO provides a consistent database access interface, but SQL dialects, isolation levels, locking and driver behavior remain database-specific. Prepared statements separate parameter values from SQL structure; transactions group related operations into a commit-or-rollback unit.

## Core example to discuss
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

Explain the input contract, each branch, the output and any failure behavior. Then identify what the example does not prove. A small demonstration should not be described as production-ready merely because it executes.

## Questions and answer rubric
### 1. Why are prepared statements safer than SQL string concatenation?
**Strong-answer points:** Explain how prepared statements bind data values separately from SQL syntax, and why identifiers or sort directions need a strict allowlist or safe query construction.
### 2. What should happen if the second write in a transaction fails?
**Strong-answer points:** Trace the transaction from begin through writes to commit or rollback; show how an injected failure leaves no partial update and how rollback errors are handled.
### 3. Why must concurrency tests run against the production database engine?
**Strong-answer points:** Identify which concurrency guarantees belong to the database engine, isolation level and driver; propose an integration test against the actual target engine.

## Scenario prompts
1. A teammate reports that the code works on their laptop but fails in production. What environment details do you collect first?
2. A reviewer finds an edge case that violates the intended invariant. How do you reproduce it, fix it and prevent regression?
3. A dependency or runtime upgrade changes observable behavior. How do you assess compatibility and deploy safely?

A complete answer should include a reproducible test, the expected result, the observed result and the boundary at which the behavior is guaranteed. If the question involves external services or databases, explain the integration test needed rather than claiming a local unit test proves it.

## Common weak answers
- Interpolating untrusted values into SQL strings.
- Assuming placeholders can bind table names or sort directions.
- Assuming SQLite tests prove MySQL or PostgreSQL locking and isolation behavior.

## Model explanation
Prepared statements bind values separately from SQL syntax. A transaction provides atomicity only within the guarantees of the selected database and storage engine; concurrency, isolation and locking tests must use the actual target engine.

## Self-assessment rubric
- **0 — Incorrect:** Confuses the central PHP behavior or gives unsafe guidance.
- **1 — Vocabulary only:** Names the API but cannot explain its contract.
- **2 — Working knowledge:** Explains the normal case and a relevant limitation.
- **3 — Strong:** Covers edge cases, failure handling and a reproducible test.
- **4 — Production reasoning:** Also discusses compatibility, security, observability and operational trade-offs.

## Source research

## Further reading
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
