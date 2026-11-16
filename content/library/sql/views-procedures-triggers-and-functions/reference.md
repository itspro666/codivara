# Views, procedures, triggers and functions — MySQL 8.4 reference

## Core contract
A view stores a query definition over base tables and can expose a stable projection; it does not automatically provide row-level authorization. MySQL views cannot use session TEMPORARY tables as their base objects, so the lab uses a regular table in a disposable schema. Stored procedures/functions encapsulate database logic with parameter, characteristic and privilege behavior. Triggers run in response to table events and can introduce hidden write effects. DEFINER and INVOKER security modes affect privilege context and must be reviewed explicitly.

## Worked MySQL 8.4 example
```sql
-- Run only in a disposable schema. Views use regular base tables, not TEMPORARY tables.
DROP VIEW IF EXISTS paid_order_summary_demo;
DROP TABLE IF EXISTS view_order_demo;
CREATE TABLE view_order_demo (
  order_id BIGINT PRIMARY KEY, customer_id BIGINT NOT NULL,
  status VARCHAR(16) NOT NULL, total DECIMAL(12,2) NOT NULL
) ENGINE=InnoDB;
INSERT INTO view_order_demo VALUES (1,10,'PAID',25.00),(2,10,'VOID',5.00),(3,20,'PAID',40.00);

CREATE OR REPLACE
SQL SECURITY INVOKER
VIEW paid_order_summary_demo AS
SELECT customer_id, COUNT(*) AS paid_orders, SUM(total) AS paid_total
FROM view_order_demo
WHERE status = 'PAID'
GROUP BY customer_id;

-- Inspect the view definition and its security mode before granting access.
SHOW CREATE VIEW paid_order_summary_demo;
SELECT * FROM paid_order_summary_demo ORDER BY customer_id;
```

## Why the example works
The view packages a reusable projection and grouping query. SQL SECURITY INVOKER makes privilege checks use the invoking account rather than implicitly relying on the creator’s privileges. The view’s filtering is not a substitute for tenant-scoped authorization in every calling query.

## Engineering implications
Views are definitions over regular base tables and have restrictions on allowed statements and referenced objects. Views can be mergeable or materialized internally depending on definition and optimizer behavior. Stored programs have restrictions on transaction control and dynamic SQL depending on object type. Triggers execute as part of the modifying statement and can change row/locking behavior; hidden side effects complicate auditing and retries.

## Verification questions
- Which schema/query invariant is being enforced?
- Which behavior is MySQL-specific?
- What concurrency or NULL case could invalidate a naive interpretation?

## Dialect and safety boundary
Views are definitions over regular base tables and have restrictions on allowed statements and referenced objects. Views can be mergeable or materialized internally depending on definition and optimizer behavior. Stored programs have restrictions on transaction control and dynamic SQL depending on object type. Triggers execute as part of the modifying statement and can change row/locking behavior; hidden side effects complicate auditing and retries.

## Common mistakes
- Assuming a view automatically enforces tenant authorization.
- Creating DEFINER objects without an ownership and privilege lifecycle plan.
- Using triggers for complex application workflows that require external side effects.
- Forgetting that trigger side effects occur in the same statement/transaction context.

## Verification gates
Status: DRAFT
- Publication: NOT_PUBLISHED
- Independent editorial review: PENDING_INDEPENDENT_REVIEW
- MySQL trusted-runner execution: PENDING_TRUSTED_RUNNER
- Live MySQL 8.4/Flyway migration rehearsal: PENDING_MYSQL_FLYWAY

## Source sections checked
- [MySQL 8.4 Reference Manual — CREATE VIEW Statement](https://dev.mysql.com/doc/refman/8.4/en/create-view.html) — 15.1.23 CREATE VIEW Statement; ALGORITHM, DEFINER, SQL SECURITY and CHECK OPTION.
- [MySQL 8.4 Reference Manual — CREATE PROCEDURE and CREATE FUNCTION Statements](https://dev.mysql.com/doc/refman/8.4/en/create-procedure.html) — 15.1.17 CREATE PROCEDURE and CREATE FUNCTION Statements; parameters and characteristics.
- [MySQL 8.4 Reference Manual — CREATE TRIGGER Statement](https://dev.mysql.com/doc/refman/8.4/en/create-trigger.html) — 15.1.22 CREATE TRIGGER Statement; timing, events and OLD/NEW row references.
- [MySQL 8.4 Reference Manual — Stored Program Restrictions](https://dev.mysql.com/doc/refman/8.4/en/stored-program-restrictions.html) — 27.8 Restrictions on Stored Programs; transaction, dynamic SQL and trigger restrictions.

Source edition: MySQL 8.4 Reference Manual; MySQL 8.4.13 documentation snapshot; SQL behavior labelled as MySQL-specific where required. Sources opened and mapped: 2026-11-15. Source mapping is not independent editorial approval. SQL examples have not been executed in this environment.

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
