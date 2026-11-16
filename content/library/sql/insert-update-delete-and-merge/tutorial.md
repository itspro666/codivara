# Practical lab: INSERT, UPDATE, DELETE and MERGE in MySQL 8.4

## Measurable outcome
Select a safe MySQL 8.4 DML strategy and explain why its semantics are not generic MERGE semantics.

## Prerequisites
Keys, constraints, transactions and basic INSERT/UPDATE/DELETE syntax.

## Lab SQL
```sql
CREATE TEMPORARY TABLE daily_total_demo (day_key DATE PRIMARY KEY, amount DECIMAL(12,2) NOT NULL);

INSERT INTO daily_total_demo (day_key, amount)
VALUES ('2026-11-15', 12.50) AS incoming
ON DUPLICATE KEY UPDATE amount = daily_total_demo.amount + incoming.amount;

UPDATE daily_total_demo SET amount = amount + 1.00 WHERE day_key = '2026-11-15';
DELETE FROM daily_total_demo WHERE day_key < '2026-01-01';
SELECT day_key, amount FROM daily_total_demo ORDER BY day_key;
```

## Guided procedure
1. Run the temporary-table example twice and observe the duplicate-key update.
2. Change the primary key and add a second unique key; inspect which conflict triggers the upsert.
3. Compare the documented REPLACE behavior with an UPDATE statement.
4. Run the DELETE in a transaction and verify rollback before committing.
5. Add a test for duplicate request delivery and define application idempotency.

## Challenge
Implement an idempotent daily usage upsert keyed by account and date. Define how concurrent requests, multiple unique constraints, audit triggers and transaction rollback affect the outcome.

## Evidence to capture
Record server version, SQL mode, storage engine, schema setup, exact statements, rows affected, result sets, warnings, errors and transaction cleanup. Use a disposable MySQL 8.4 schema; do not experiment with destructive statements on production data.

## Dialect and safety boundary
Upsert behavior depends on the unique keys that conflict and can activate update triggers. REPLACE deletes conflicting rows before inserting a replacement, which can affect foreign keys, triggers and auto-increment values. Never issue an UPDATE or DELETE without a tested WHERE clause when a full-table change is not intended.

## Common mistakes
- Claiming MySQL supports a general MERGE statement.
- Treating REPLACE as a harmless update.
- Using deprecated `VALUES(column)` references in newer MySQL examples instead of a row alias where appropriate.
- Executing multi-step writes without a transaction or idempotency design.

## Verification gates
Status: DRAFT
- Publication: NOT_PUBLISHED
- Independent editorial review: PENDING_INDEPENDENT_REVIEW
- MySQL trusted-runner execution: PENDING_TRUSTED_RUNNER
- Live MySQL 8.4/Flyway migration rehearsal: PENDING_MYSQL_FLYWAY

## Source sections checked
- [MySQL 8.4 Reference Manual — INSERT Statement](https://dev.mysql.com/doc/refman/8.4/en/insert.html) — 15.2.7 INSERT Statement; 15.2.7.2 INSERT ... ON DUPLICATE KEY UPDATE Statement.
- [MySQL 8.4 Reference Manual — UPDATE Statement](https://dev.mysql.com/doc/refman/8.4/en/update.html) — 15.2.17 UPDATE Statement; single-table and multiple-table syntax.
- [MySQL 8.4 Reference Manual — DELETE Statement](https://dev.mysql.com/doc/refman/8.4/en/delete.html) — 15.2.2 DELETE Statement; single-table and multiple-table syntax.
- [MySQL 8.4 Reference Manual — REPLACE Statement](https://dev.mysql.com/doc/refman/8.4/en/replace.html) — 15.2.12 REPLACE Statement; MySQL extension with delete-then-insert behavior.

Source edition: MySQL 8.4 Reference Manual; MySQL 8.4.13 documentation snapshot; SQL behavior labelled as MySQL-specific where required. Sources opened and mapped: 2026-11-15. Source mapping is not independent editorial approval. SQL examples have not been executed in this environment.
