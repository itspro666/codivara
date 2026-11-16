# Indexes, query plans and optimization — MySQL 8.4 reference

## Core contract
An index is an access structure that can reduce rows examined or provide ordering, but it adds storage and write-maintenance cost. InnoDB secondary-index entries include the primary-key value. Composite indexes are generally most useful from their leftmost prefix; column order must align with selective predicates and required ordering. EXPLAIN shows the optimizer’s chosen plan, not a permanent promise.

## Worked MySQL 8.4 example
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

## Why the example works
The composite index starts with the two equality predicates and includes the ordering column, giving the optimizer an access path that may reduce filtering and sorting work. The actual plan depends on data distribution, statistics, selectivity and chosen access direction.

## Engineering implications
A plausible index can still be ignored when it is not selective or statistics are stale. Functions/casts on indexed columns can prevent straightforward range access. Leading wildcard LIKE patterns often cannot use a conventional B-tree prefix range. EXPLAIN ANALYZE executes the statement and should be used carefully on production workloads.

## Verification questions
- Which schema/query invariant is being enforced?
- Which behavior is MySQL-specific?
- What concurrency or NULL case could invalidate a naive interpretation?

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

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
