# Aggregate functions, GROUP BY and HAVING — MySQL 8.4 reference

## Core contract
Aggregate functions reduce sets of rows to summary values. GROUP BY partitions input rows into groups; HAVING filters groups after aggregation, while WHERE filters source rows before grouping. COUNT(*) counts rows; COUNT(expression) excludes rows where the expression is NULL. Under MySQL ONLY_FULL_GROUP_BY, nonaggregated selected expressions must be grouped or functionally dependent on grouped columns.

## Worked MySQL 8.4 example
```sql
CREATE TEMPORARY TABLE sales_demo (id INT PRIMARY KEY, region VARCHAR(16), amount DECIMAL(10,2), refunded_at DATETIME NULL);
INSERT INTO sales_demo VALUES
  (1,'NORTH',100.00,NULL),(2,'NORTH',50.00,NULL),
  (3,'SOUTH',75.00,NULL),(4,'SOUTH',20.00,'2026-01-01 00:00:00');

SELECT region, COUNT(*) AS row_count, COUNT(refunded_at) AS refunded_count,
       SUM(amount) AS gross_amount
FROM sales_demo
WHERE amount > 0
GROUP BY region
HAVING SUM(amount) >= 100
ORDER BY region;
```

## Why the example works
WHERE reduces the input rows before grouping; COUNT(refunded_at) counts only non-NULL refund timestamps; HAVING evaluates the aggregate per region. The ORDER BY makes the presentation stable.

## Engineering implications
An aggregate query must declare its grouping grain. Joining facts to a one-to-many dimension can duplicate facts before aggregation. NULL handling differs by aggregate; SUM over no non-NULL values can return NULL. Financial totals require appropriate DECIMAL scale and rounding policy.

## Verification questions
- Which schema/query invariant is being enforced?
- Which behavior is MySQL-specific?
- What concurrency or NULL case could invalidate a naive interpretation?

## Dialect and safety boundary
An aggregate query must declare its grouping grain. Joining facts to a one-to-many dimension can duplicate facts before aggregation. NULL handling differs by aggregate; SUM over no non-NULL values can return NULL. Financial totals require appropriate DECIMAL scale and rounding policy.

## Common mistakes
- Using HAVING as a substitute for row-level WHERE filters when no aggregate condition exists.
- Selecting arbitrary nonaggregated columns while relying on permissive SQL modes.
- Assuming COUNT(column) counts NULL values.

## Verification gates
Status: DRAFT
- Publication: NOT_PUBLISHED
- Independent editorial review: PENDING_INDEPENDENT_REVIEW
- MySQL trusted-runner execution: PENDING_TRUSTED_RUNNER
- Live MySQL 8.4/Flyway migration rehearsal: PENDING_MYSQL_FLYWAY

## Source sections checked
- [MySQL 8.4 Reference Manual — Aggregate Function Descriptions](https://dev.mysql.com/doc/refman/8.4/en/aggregate-functions.html) — 14.19.1 Aggregate Function Descriptions; NULL handling and aggregate/window usage.
- [MySQL 8.4 Reference Manual — MySQL Handling of GROUP BY](https://dev.mysql.com/doc/refman/8.4/en/group-by-handling.html) — 14.19.3 MySQL Handling of GROUP BY; ONLY_FULL_GROUP_BY and functional dependence.
- [MySQL 8.4 Reference Manual — GROUP BY Modifiers](https://dev.mysql.com/doc/refman/8.4/en/group-by-modifiers.html) — 14.19.2 GROUP BY Modifiers; WITH ROLLUP and GROUPING().

Source edition: MySQL 8.4 Reference Manual; MySQL 8.4.13 documentation snapshot; SQL behavior labelled as MySQL-specific where required. Sources opened and mapped: 2026-11-15. Source mapping is not independent editorial approval. SQL examples have not been executed in this environment.

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
