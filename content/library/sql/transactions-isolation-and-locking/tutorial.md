# Practical lab: Transactions, isolation and locking in MySQL 8.4

## Measurable outcome
Design a short transaction with a clear lock target, invariant check, rollback branch and retry policy.

## Prerequisites
InnoDB, primary/secondary indexes, DML and concurrent requests.

## Lab SQL
```sql
-- Run in a disposable schema so two sessions can test the same InnoDB row.
DROP TABLE IF EXISTS inventory_lock_demo;
CREATE TABLE inventory_lock_demo (
  sku VARCHAR(32) PRIMARY KEY,
  available INT NOT NULL CHECK (available >= 0)
) ENGINE=InnoDB;
INSERT INTO inventory_lock_demo VALUES ('SKU-001', 1);

START TRANSACTION;
SELECT available FROM inventory_lock_demo WHERE sku = 'SKU-001' FOR UPDATE;
UPDATE inventory_lock_demo
SET available = available - 1
WHERE sku = 'SKU-001' AND available > 0;
-- Read ROW_COUNT() immediately; ROLLBACK if it is not exactly 1.
SELECT ROW_COUNT() AS rows_changed;
COMMIT;
```

## Guided procedure
1. Run the setup once in a disposable schema; keep the shared inventory_lock_demo table between sessions.
2. Start two sessions and attempt to reserve the final unit concurrently.
3. Inspect behavior with and without an index on the locking predicate.
4. Force a rollback and confirm the stock count is restored.
5. Capture a deadlock in a test environment and design a bounded retry with idempotency.

## Challenge
Implement an order reservation transaction that locks inventory in a consistent SKU order, decrements stock only when sufficient, persists the reservation and commits atomically. Define the error path and a safe deadlock retry strategy.

## Evidence to capture
Record server version, SQL mode, storage engine, schema setup, exact statements, rows affected, result sets, warnings, errors and transaction cleanup. Use a disposable MySQL 8.4 schema; do not experiment with destructive statements on production data.

## Dialect and safety boundary
Lock scope and contention depend on indexes, isolation level, predicates and access path. The lab uses a regular InnoDB table in a disposable schema so separate sessions contend on the same row; a TEMPORARY table is session-local and cannot demonstrate cross-session locking. Missing an appropriate index can broaden locking. Deadlocks are expected possibilities in concurrent systems and must be retried only with a bounded, idempotent transaction policy. DDL may cause implicit commits.

## Common mistakes
- Assuming every SELECT sees the latest committed value regardless of isolation.
- Running SELECT FOR UPDATE outside a transaction and assuming the lock remains.
- Retrying deadlocks without limiting retries or ensuring idempotency.
- Performing network calls while holding a database transaction open.

## Verification gates
Status: DRAFT
- Publication: NOT_PUBLISHED
- Independent editorial review: PENDING_INDEPENDENT_REVIEW
- MySQL trusted-runner execution: PENDING_TRUSTED_RUNNER
- Live MySQL 8.4/Flyway migration rehearsal: PENDING_MYSQL_FLYWAY

## Source sections checked
- [MySQL 8.4 Reference Manual — START TRANSACTION, COMMIT, and ROLLBACK Statements](https://dev.mysql.com/doc/refman/8.4/en/commit.html) — 15.3.1 START TRANSACTION, COMMIT, and ROLLBACK Statements; autocommit and implicit commits.
- [MySQL 8.4 Reference Manual — Transaction Isolation Levels](https://dev.mysql.com/doc/refman/8.4/en/innodb-transaction-isolation-levels.html) — 17.7.2.1 Transaction Isolation Levels; InnoDB isolation behavior and locking differences.
- [MySQL 8.4 Reference Manual — Consistent Nonlocking Reads](https://dev.mysql.com/doc/refman/8.4/en/innodb-consistent-read.html) — 17.7.2.3 Consistent Nonlocking Reads; MVCC snapshots and REPEATABLE READ.

Source edition: MySQL 8.4 Reference Manual; MySQL 8.4.13 documentation snapshot; SQL behavior labelled as MySQL-specific where required. Sources opened and mapped: 2026-11-15. Source mapping is not independent editorial approval. SQL examples have not been executed in this environment.
