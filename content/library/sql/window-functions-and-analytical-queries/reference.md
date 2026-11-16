# Window functions and analytical queries — MySQL 8.4 reference

## Core contract
A window function computes a value over rows related to the current row without collapsing the result to one row per group. PARTITION BY defines groups; ORDER BY defines sequence within each partition; the frame determines which rows contribute for frame-sensitive functions. Ranking functions, navigation functions and aggregate windows solve different analytical tasks.

## Worked MySQL 8.4 example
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

## Why the example works
ROW_NUMBER ranks each customer’s orders with a deterministic tie-breaker. The explicit ROWS frame calculates a running total in chronological order; the outer ORDER BY independently defines final display order.

## Engineering implications
Window ordering and output ordering are separate. A tie without a unique tie-breaker can yield nondeterministic ranking. Default frames can produce peer-aware behavior that differs from a physical row-by-row running total. Window functions are evaluated after WHERE/GROUP BY/HAVING and cannot generally be referenced in WHERE at the same query level; use a derived table or CTE to filter their result.

## Verification questions
- Which schema/query invariant is being enforced?
- Which behavior is MySQL-specific?
- What concurrency or NULL case could invalidate a naive interpretation?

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

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
