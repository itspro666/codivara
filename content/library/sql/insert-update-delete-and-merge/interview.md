# INSERT, UPDATE, DELETE and MERGE — MySQL 8.4 interview guide

## Interview question
Does MySQL 8.4 support MERGE, and how is INSERT ... ON DUPLICATE KEY UPDATE different from REPLACE?

## Short answer
MySQL 8.4 does not have a general MERGE statement. `INSERT ... ON DUPLICATE KEY UPDATE` inserts a row or updates the conflicting row; `REPLACE` deletes conflicting rows then inserts a new row, which can trigger different referential and trigger effects.

## Detailed answer
The upsert path is driven by a primary or unique-key conflict. The update branch changes the existing row; its effect on columns and triggers must be designed deliberately. REPLACE is not an update alias: its delete-then-insert behavior can invoke delete/insert effects and interact with foreign keys. For safe service writes, use explicit transaction boundaries, bounded predicates, concurrency tests and idempotency keys.

## SQL to reason about
```sql
CREATE TEMPORARY TABLE daily_total_demo (day_key DATE PRIMARY KEY, amount DECIMAL(12,2) NOT NULL);

INSERT INTO daily_total_demo (day_key, amount)
VALUES ('2026-11-15', 12.50) AS incoming
ON DUPLICATE KEY UPDATE amount = daily_total_demo.amount + incoming.amount;

UPDATE daily_total_demo SET amount = amount + 1.00 WHERE day_key = '2026-11-15';
DELETE FROM daily_total_demo WHERE day_key < '2026-01-01';
SELECT day_key, amount FROM daily_total_demo ORDER BY day_key;
```

## Follow-up questions
1. What unique key controls an upsert conflict?
2. Why can REPLACE break foreign-key expectations?
3. How do you make a write endpoint idempotent?
4. Why should destructive DML be tested with rollback first?

## Evaluation rubric
A strong answer names the MySQL 8.4 dialect/version, explains the logical behavior, identifies a concrete failure/concurrency/NULL boundary, and proposes a test that distinguishes a correct design from an unsafe one.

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
