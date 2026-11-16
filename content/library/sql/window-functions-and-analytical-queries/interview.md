# Window functions and analytical queries — MySQL 8.4 interview guide

## Interview question
How do window functions differ from GROUP BY, and why should frame and ordering rules be explicit?

## Short answer
GROUP BY collapses rows into one result per group; window functions calculate across a partition while preserving detail rows. PARTITION BY groups rows, ORDER BY defines window sequence and the frame specifies which rows contribute to frame-sensitive calculations.

## Detailed answer
A ranking function can number detail rows within a partition, while aggregate windows can calculate running or rolling measures. The window order does not guarantee final output order, so the outer query still needs ORDER BY. For deterministic ranking, add a unique tie-breaker. Explicit ROWS frames prevent ambiguity when a row-by-row running total is intended. Filter window output in an outer query or CTE.

## SQL to reason about
```sql
DROP TEMPORARY TABLE IF EXISTS order_window_demo;
CREATE TEMPORARY TABLE order_window_demo (
  order_id BIGINT PRIMARY KEY, customer_id BIGINT NOT NULL,
  placed_at DATETIME NOT NULL, total DECIMAL(12,2) NOT NULL
);
INSERT INTO order_window_demo VALUES
  (1,10,'2026-11-14 09:00:00',25.00),
  (2,10,'2026-11-14 09:00:00',10.00),
  (3,10,'2026-11-14 10:00:00',5.00),
  (4,20,'2026-11-14 11:00:00',7.50);

SELECT customer_id, order_id, placed_at, total,
       ROW_NUMBER() OVER (
         PARTITION BY customer_id
         ORDER BY placed_at DESC, order_id DESC
       ) AS newest_rank,
       SUM(total) OVER (
         PARTITION BY customer_id
         ORDER BY placed_at, order_id
         ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
       ) AS running_total
FROM order_window_demo
ORDER BY customer_id, placed_at, order_id;
```

## Follow-up questions
1. Does a window function reduce row count?
2. What is the difference between ROW_NUMBER and RANK?
3. Why is a unique tie-breaker important?
4. How does ROWS differ conceptually from RANGE?

## Evaluation rubric
A strong answer names the MySQL 8.4 dialect/version, explains the logical behavior, identifies a concrete failure/concurrency/NULL boundary, and proposes a test that distinguishes a correct design from an unsafe one.

## Dialect and safety boundary
Window ordering and output ordering are separate. A tie without a unique tie-breaker can yield nondeterministic ranking. Default frames can produce peer-aware behavior that differs from a physical row-by-row running total. Window functions are evaluated after WHERE/GROUP BY/HAVING and cannot generally be referenced in WHERE at the same query level; use a derived table or CTE to filter their result.

## Common mistakes
- Using ROW_NUMBER without a deterministic tie-breaker when stable ranking is required.
- Confusing PARTITION BY with GROUP BY; a window preserves row count.
- Omitting an explicit frame when row-by-row cumulative behavior is required.
- Expecting window results to be available in WHERE at the same query level.

## Verification gates
Status: DRAFT
- Publication: NOT_PUBLISHED
- Independent editorial review: PENDING_INDEPENDENT_REVIEW
- MySQL trusted-runner execution: PENDING_TRUSTED_RUNNER
- Live MySQL 8.4/Flyway migration rehearsal: PENDING_MYSQL_FLYWAY

## Source sections checked
- [MySQL 8.4 Reference Manual — Window Function Descriptions](https://dev.mysql.com/doc/refman/8.4/en/window-function-descriptions.html) — 14.20.1 Window Function Descriptions; ranking, navigation and value functions.
- [MySQL 8.4 Reference Manual — Window Function Concepts and Syntax](https://dev.mysql.com/doc/refman/8.4/en/window-functions-usage.html) — 14.20.2 Window Function Concepts and Syntax; OVER, PARTITION BY, ORDER BY and evaluation order.
- [MySQL 8.4 Reference Manual — Window Function Frame Specification](https://dev.mysql.com/doc/refman/8.4/en/window-functions-frames.html) — 14.20.3 Window Function Frame Specification; ROWS and RANGE frame boundaries.
- [MySQL 8.4 Reference Manual — Named Windows](https://dev.mysql.com/doc/refman/8.4/en/window-functions-named-windows.html) — 14.20.4 Named Windows; WINDOW clause and reuse.

Source edition: MySQL 8.4 Reference Manual; MySQL 8.4.13 documentation snapshot; SQL behavior labelled as MySQL-specific where required. Sources opened and mapped: 2026-11-15. Source mapping is not independent editorial approval. SQL examples have not been executed in this environment.
