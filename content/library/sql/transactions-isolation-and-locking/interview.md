# Transactions, isolation and locking — MySQL 8.4 interview guide

## Interview question
What does SELECT ... FOR UPDATE do in an InnoDB transaction, and why do deadlocks still occur?

## Short answer
It performs a locking read for rows selected by the query so competing transactions cannot modify them in conflicting ways until the transaction ends. Deadlocks can still occur when transactions acquire overlapping locks in different orders; applications need short transactions and bounded safe retries.

## Detailed answer
Isolation governs visibility and locking governs conflicting operations. InnoDB uses MVCC for consistent reads and locks for writes/locking reads. The selected index and predicate influence the locked records/ranges. Keep transactions short, access shared resources in a consistent order, inspect deadlock reports and retry only transactions that can be safely replayed without duplicate external side effects.

## SQL to reason about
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

## Follow-up questions
1. What is the difference between a consistent read and a locking read?
2. How can an index change lock footprint?
3. What is a deadlock and how should applications react?
4. Why should external HTTP requests not occur inside a long transaction?

## Evaluation rubric
A strong answer names the MySQL 8.4 dialect/version, explains the logical behavior, identifies a concrete failure/concurrency/NULL boundary, and proposes a test that distinguishes a correct design from an unsafe one.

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
