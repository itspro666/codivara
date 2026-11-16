# Practical lab: Views, procedures, triggers and functions in MySQL 8.4

## Measurable outcome
Choose the right database abstraction and explain its security context, execution lifecycle and hidden effects.

## Prerequisites
SELECT, grouping, accounts/privileges, transactions and basic DDL.

## Lab SQL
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

## Guided procedure
1. Choose a disposable schema and run the setup against the dedicated regular base table; do not use production object names.
2. Create a view with SQL SECURITY INVOKER in the test schema.
3. Inspect SHOW CREATE VIEW and verify the effective account privileges.
4. Compare view and base-table access from a restricted user.
5. Add a simple audit trigger in a disposable schema and observe its transactional behavior.
6. List the restrictions and deployment concerns before creating stored procedures/functions.

## Challenge
Expose an order reporting view to a read-only role. Review DEFINER/INVOKER, grants, tenant boundaries and column exposure. Add a trigger only if its side effects are fully specified and testable.

## Evidence to capture
Record server version, SQL mode, storage engine, schema setup, exact statements, rows affected, result sets, warnings, errors and transaction cleanup. Use a disposable MySQL 8.4 schema; do not experiment with destructive statements on production data.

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
