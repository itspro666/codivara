# Transactions, isolation and locking — MySQL 8.4 reference

## Core contract
A transaction groups changes so they commit or roll back together. InnoDB provides transactional behavior and isolation levels with MVCC and locking. REPEATABLE READ is the default InnoDB isolation level in typical MySQL 8.4 configurations; exact reads and locks depend on statement type, index access and isolation. `SELECT ... FOR UPDATE` is a locking read used inside a transaction for rows to be updated.

## Worked MySQL 8.4 example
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

## Why the example works
The locking read serializes competing writers for the selected inventory row under the transaction. The conditional UPDATE is an additional invariant check. The application should commit only when exactly one unit was reserved and roll back otherwise.

## Engineering implications
Lock scope and contention depend on indexes, isolation level, predicates and access path. The lab uses a regular InnoDB table in a disposable schema so separate sessions contend on the same row; a TEMPORARY table is session-local and cannot demonstrate cross-session locking. Missing an appropriate index can broaden locking. Deadlocks are expected possibilities in concurrent systems and must be retried only with a bounded, idempotent transaction policy. DDL may cause implicit commits.

## Verification questions
- Which schema/query invariant is being enforced?
- Which behavior is MySQL-specific?
- What concurrency or NULL case could invalidate a naive interpretation?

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

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
