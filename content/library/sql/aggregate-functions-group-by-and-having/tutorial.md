# Practical lab: Aggregate functions, GROUP BY and HAVING in MySQL 8.4

## Measurable outcome
Build aggregate queries with a clear grouping grain and correct NULL/filter semantics.

## Prerequisites
SELECT, WHERE, joins, NULL and numeric types.

## Lab SQL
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

## Guided procedure
1. Run the sales example with ONLY_FULL_GROUP_BY enabled.
2. Compare COUNT(*) with COUNT(refunded_at).
3. Move the amount predicate to HAVING and explain the changed stage.
4. Join the sales rows to a multi-match table and detect duplicated fact amounts.
5. Test the empty-input case for COUNT and SUM.

## Challenge
Create a monthly revenue summary by tenant and currency. Exclude cancelled orders before grouping, compute paid and refunded counts, apply a revenue threshold with HAVING, and define how NULL amounts and currency rounding are handled.

## Evidence to capture
Record server version, SQL mode, storage engine, schema setup, exact statements, rows affected, result sets, warnings, errors and transaction cleanup. Use a disposable MySQL 8.4 schema; do not experiment with destructive statements on production data.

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
