# Practical lab: Subqueries, CTEs and recursive queries in MySQL 8.4

## Measurable outcome
Choose between scalar, EXISTS, correlated and CTE forms and write bounded recursive traversal.

## Prerequisites
Joins, set operations, primary keys and hierarchical data.

## Lab SQL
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

## Guided procedure
1. Run the recursive CTE with the supplied sample hierarchy.
2. Add a second root and change the anchor selection.
3. Insert a cycle in a disposable test table and explain the recursion bound and duplicate risk.
4. Compare EXISTS with an equivalent join for existence-only filtering.
5. Use EXPLAIN to inspect the chosen plan rather than assuming CTE materialization.

## Challenge
Represent a category tree and return all descendants of one category with a depth column and explicit recursion bound. Define how the application prevents cycles and how it handles a category deleted during traversal.

## Evidence to capture
Record server version, SQL mode, storage engine, schema setup, exact statements, rows affected, result sets, warnings, errors and transaction cleanup. Use a disposable MySQL 8.4 schema; do not experiment with destructive statements on production data.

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
