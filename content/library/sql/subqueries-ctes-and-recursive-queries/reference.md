# Subqueries, CTEs and recursive queries — MySQL 8.4 reference

## Core contract
A subquery is a query nested in another SQL expression or table expression. Scalar subqueries return one column and at most one row; EXISTS tests whether a qualifying row exists; correlated subqueries refer to an outer query row. A common table expression (CTE) names a query expression for one statement. A recursive CTE uses an anchor member and recursive member and must have a termination condition.

## Worked MySQL 8.4 example
```sql
CREATE TEMPORARY TABLE employee_demo (id INT PRIMARY KEY, manager_id INT NULL, name VARCHAR(30));
INSERT INTO employee_demo VALUES (1,NULL,'Ari'),(2,1,'Mina'),(3,1,'Noor'),(4,2,'Zed');

WITH RECURSIVE org AS (
  SELECT id, manager_id, name, 0 AS depth FROM employee_demo WHERE id = 1
  UNION ALL
  SELECT e.id, e.manager_id, e.name, o.depth + 1
  FROM employee_demo AS e JOIN org AS o ON e.manager_id = o.id
  WHERE o.depth < 20
)
SELECT id, manager_id, name, depth FROM org ORDER BY depth, id;
```

## Why the example works
The anchor selects the root employee. Each recursive step finds direct reports of rows already in the CTE and increases depth. The depth predicate is a safety bound; it is not a substitute for validating cycles or choosing a correct graph model.

## Engineering implications
Recursive queries need termination and resource bounds. Cycles can cause repeated traversal until a configured recursion limit or an explicit cycle-prevention rule stops them. CTE materialization/merging and subquery optimization are optimizer decisions; do not infer execution cost solely from SQL shape.

## Verification questions
- Which schema/query invariant is being enforced?
- Which behavior is MySQL-specific?
- What concurrency or NULL case could invalidate a naive interpretation?

## Dialect and safety boundary
Recursive queries need termination and resource bounds. Cycles can cause repeated traversal until a configured recursion limit or an explicit cycle-prevention rule stops them. CTE materialization/merging and subquery optimization are optimizer decisions; do not infer execution cost solely from SQL shape.

## Common mistakes
- Assuming every scalar subquery will return one row without enforcing uniqueness.
- Writing recursion without a termination condition or cycle strategy.
- Assuming a CTE is always materialized as a temporary table.

## Verification gates
Status: DRAFT
- Publication: NOT_PUBLISHED
- Independent editorial review: PENDING_INDEPENDENT_REVIEW
- MySQL trusted-runner execution: PENDING_TRUSTED_RUNNER
- Live MySQL 8.4/Flyway migration rehearsal: PENDING_MYSQL_FLYWAY

## Source sections checked
- [MySQL 8.4 Reference Manual — Subqueries](https://dev.mysql.com/doc/refman/8.4/en/subqueries.html) — 15.2.15 Subqueries; scalar, row, table and correlated subqueries.
- [MySQL 8.4 Reference Manual — WITH (Common Table Expressions)](https://dev.mysql.com/doc/refman/8.4/en/with.html) — 15.2.20 WITH; Common Table Expressions; Recursive Common Table Expressions; recursion limits.

Source edition: MySQL 8.4 Reference Manual; MySQL 8.4.13 documentation snapshot; SQL behavior labelled as MySQL-specific where required. Sources opened and mapped: 2026-11-15. Source mapping is not independent editorial approval. SQL examples have not been executed in this environment.

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
