# Indexes, query plans and optimization — MySQL 8.4 interview guide

## Interview question
How should a composite index be designed and verified in MySQL 8.4?

## Short answer
Start from the query predicates and ordering, select a composite column order that supports the most useful leftmost prefix, then confirm with EXPLAIN and measured workloads. Indexes improve some reads but add space and write costs.

## Detailed answer
A query plan depends on data distribution, statistics, selectivity and available access paths. Put equality columns and range/order columns in an order that matches actual query patterns, but verify rather than following simplistic recipes. Compare estimated and actual row counts, examine filesort/temporary-table use, and measure p95 latency, write amplification and index size on representative data.

## SQL to reason about
```sql
DROP TEMPORARY TABLE IF EXISTS order_plan_demo;
CREATE TEMPORARY TABLE order_plan_demo (
  id BIGINT PRIMARY KEY, tenant_id BIGINT NOT NULL,
  status VARCHAR(16) NOT NULL, created_at DATETIME NOT NULL, total DECIMAL(12,2) NOT NULL,
  KEY ix_tenant_status_created (tenant_id, status, created_at)
) ENGINE=InnoDB;
INSERT INTO order_plan_demo VALUES
  (1,42,'PAID','2026-11-14 09:00:00',18.50),
  (2,42,'PAID','2026-11-14 10:00:00',27.25),
  (3,42,'VOID','2026-11-14 11:00:00',12.00),
  (4,99,'PAID','2026-11-14 12:00:00',44.00);

EXPLAIN
SELECT id, total, created_at
FROM order_plan_demo
WHERE tenant_id = 42 AND status = 'PAID'
ORDER BY created_at DESC
LIMIT 20;
```

## Follow-up questions
1. What is the leftmost-prefix principle?
2. Why might the optimizer ignore an index?
3. What is the difference between EXPLAIN and EXPLAIN ANALYZE?
4. Why can too many indexes hurt writes?

## Evaluation rubric
A strong answer names the MySQL 8.4 dialect/version, explains the logical behavior, identifies a concrete failure/concurrency/NULL boundary, and proposes a test that distinguishes a correct design from an unsafe one.

## Dialect and safety boundary
A plausible index can still be ignored when it is not selective or statistics are stale. Functions/casts on indexed columns can prevent straightforward range access. Leading wildcard LIKE patterns often cannot use a conventional B-tree prefix range. EXPLAIN ANALYZE executes the statement and should be used carefully on production workloads.

## Common mistakes
- Adding indexes without measuring read/write workload and storage cost.
- Ignoring column order in a composite index.
- Treating EXPLAIN estimates as actual runtime measurements.
- Using EXPLAIN ANALYZE on a query with side effects or expensive production impact without safeguards.

## Verification gates
Status: DRAFT
- Publication: NOT_PUBLISHED
- Independent editorial review: PENDING_INDEPENDENT_REVIEW
- MySQL trusted-runner execution: PENDING_TRUSTED_RUNNER
- Live MySQL 8.4/Flyway migration rehearsal: PENDING_MYSQL_FLYWAY

## Source sections checked
- [MySQL 8.4 Reference Manual — Optimization and Indexes](https://dev.mysql.com/doc/refman/8.4/en/optimization-indexes.html) — 10.3.1 How MySQL Uses Indexes; 10.3.6 Multiple-Column Indexes; 10.3.7 Verifying Index Usage.
- [MySQL 8.4 Reference Manual — Optimizing Queries with EXPLAIN](https://dev.mysql.com/doc/refman/8.4/en/using-explain.html) — 10.8.1 Optimizing Queries with EXPLAIN; 10.8.2 EXPLAIN Output Format.

Source edition: MySQL 8.4 Reference Manual; MySQL 8.4.13 documentation snapshot; SQL behavior labelled as MySQL-specific where required. Sources opened and mapped: 2026-11-15. Source mapping is not independent editorial approval. SQL examples have not been executed in this environment.
