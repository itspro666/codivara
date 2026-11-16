# Subqueries, CTEs and recursive queries — MySQL 8.4 interview guide

## Interview question
What are the anchor and recursive members of a recursive CTE, and why is termination essential?

## Short answer
The anchor member seeds the initial rows. The recursive member derives the next rows from the current CTE result. A stopping predicate or engine recursion limit is essential to prevent unbounded expansion, especially when graph data can contain cycles.

## Detailed answer
CTEs name query expressions and can improve readability. Recursive CTE evaluation repeatedly combines an anchor result with rows produced from the previous iteration according to the engine’s recursion rules. A correct hierarchy query needs stable keys, a deliberate traversal direction, termination bounds and a cycle policy. The optimizer may merge or materialize CTEs depending on the query and server version.

## SQL to reason about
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

## Follow-up questions
1. When is EXISTS clearer than a JOIN?
2. What happens when a scalar subquery returns multiple rows?
3. How do cycles affect recursive traversal?
4. Does WITH guarantee materialization?

## Evaluation rubric
A strong answer names the MySQL 8.4 dialect/version, explains the logical behavior, identifies a concrete failure/concurrency/NULL boundary, and proposes a test that distinguishes a correct design from an unsafe one.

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
