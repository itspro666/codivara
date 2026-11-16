# INSERT, UPDATE, DELETE and MERGE — MySQL 8.4 reference

## Core contract
INSERT creates rows, UPDATE changes existing rows and DELETE removes rows. MySQL 8.4 does not provide a general MERGE statement. `INSERT ... ON DUPLICATE KEY UPDATE` is a MySQL upsert extension; `REPLACE` has delete-then-insert semantics and is not a portable synonym for MERGE. Use transactions and explicit predicates for multi-step changes.

## Worked MySQL 8.4 example
```sql
CREATE TEMPORARY TABLE daily_total_demo (day_key DATE PRIMARY KEY, amount DECIMAL(12,2) NOT NULL);

INSERT INTO daily_total_demo (day_key, amount)
VALUES ('2026-11-15', 12.50) AS incoming
ON DUPLICATE KEY UPDATE amount = daily_total_demo.amount + incoming.amount;

UPDATE daily_total_demo SET amount = amount + 1.00 WHERE day_key = '2026-11-15';
DELETE FROM daily_total_demo WHERE day_key < '2026-01-01';
SELECT day_key, amount FROM daily_total_demo ORDER BY day_key;
```

## Why the example works
The primary key determines the duplicate-key conflict. The incoming row alias is used by MySQL’s upsert syntax, then a bounded UPDATE and DELETE demonstrate separate row-changing operations.

## Engineering implications
Upsert behavior depends on the unique keys that conflict and can activate update triggers. REPLACE deletes conflicting rows before inserting a replacement, which can affect foreign keys, triggers and auto-increment values. Never issue an UPDATE or DELETE without a tested WHERE clause when a full-table change is not intended.

## Verification questions
- Which schema/query invariant is being enforced?
- Which behavior is MySQL-specific?
- What concurrency or NULL case could invalidate a naive interpretation?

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

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
