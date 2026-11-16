# SELECT, projection, filtering and ordering in MySQL 8.4

## Purpose

A `SELECT` statement describes a result relation derived from one or more table expressions. Its select list determines the expressions returned; `FROM` supplies row sources; `WHERE` filters input rows; and `ORDER BY` requests a presentation order. `LIMIT` restricts how many rows are returned. These clauses have distinct jobs and should not be treated as interchangeable stages.

This article uses **MySQL 8.4** syntax. The broad relational ideas are shared by SQL systems, but details such as `LIMIT`, identifier rules, expression behavior, SQL modes and optimizer choices are dialect-specific.

## Logical model

For reasoning about a query, use this simplified logical model:

1. `FROM` and joins establish the row source.
2. `WHERE` removes rows whose predicate is not true. A predicate evaluating to `UNKNOWN` (for example, a comparison involving `NULL`) is not retained.
3. The select list computes the output expressions for the surviving rows.
4. `ORDER BY` requests a sort of the resulting rows.
5. `LIMIT` and `OFFSET` restrict the returned slice.

This is a reasoning model, not a promise about the physical execution order. MySQL's optimizer may transform the plan while preserving the query's required semantics.

## Projection and aliases

Projection is the selection of output columns or expressions. Prefer an explicit select list over `SELECT *` in application-facing queries: it makes the output contract visible, avoids accidental exposure of newly added columns, and reduces unnecessary data transfer.

```sql
SELECT order_id,
       customer_id,
       total_amount * 0.10 AS estimated_tax
FROM orders;
```

The alias `estimated_tax` names the output expression. Do not assume aliases are available in every clause: MySQL has clause-specific name-resolution rules. Keep expressions explicit when alias resolution could be ambiguous.

## Filtering

`WHERE` accepts predicates over input rows. Combine predicates deliberately with parentheses when mixing `AND` and `OR`:

```sql
SELECT order_id, total_amount
FROM orders
WHERE status = 'PAID'
  AND (total_amount >= 100.00 OR priority = 'EXPRESS');
```

Use a parameterized statement in application code rather than concatenating untrusted values into SQL text. The SQL text above is a teaching query; the application must bind the status and threshold as parameters using its database driver.

`WHERE` is not the place for aggregate filtering. Conditions on grouped aggregate results belong in `HAVING` after grouping.

## Ordering and deterministic pagination

A result without `ORDER BY` has no guaranteed presentation order. If an application paginates, the ordering should be deterministic. Include a unique tie-breaker after the business sort key:

```sql
SELECT order_id, created_at, total_amount
FROM orders
WHERE customer_id = 42
ORDER BY created_at DESC, order_id DESC
LIMIT 20 OFFSET 0;
```

Ordering only by `created_at` is insufficient when multiple rows share the same timestamp. A unique final key makes ties deterministic for a fixed database state. Offset pagination can still shift when concurrent inserts or deletes occur; keyset pagination is often preferable for deep or frequently changing result sets.

MySQL's `LIMIT` accepts nonnegative integer arguments. An offset is zero-based. Bind values through supported prepared-statement parameters rather than string concatenation.

## Worked fixture

The following disposable fixture demonstrates projection, filtering, a nullable field, a tie in the sort key and deterministic ordering. It uses a temporary table so the table is scoped to the connection.

```sql
CREATE TEMPORARY TABLE codivara_orders (
    order_id BIGINT PRIMARY KEY,
    customer_id BIGINT NOT NULL,
    status VARCHAR(16) NOT NULL,
    total_amount DECIMAL(10, 2) NOT NULL,
    shipped_at DATETIME NULL
);

INSERT INTO codivara_orders
    (order_id, customer_id, status, total_amount, shipped_at)
VALUES
    (101, 7, 'PAID', 125.00, '2026-01-10 09:00:00'),
    (102, 7, 'PAID', 125.00, '2026-01-10 09:00:00'),
    (103, 7, 'PENDING', 80.00, NULL),
    (104, 8, 'PAID', 210.00, '2026-01-11 12:30:00');

SELECT order_id,
       total_amount,
       total_amount * 0.10 AS estimated_tax
FROM codivara_orders
WHERE customer_id = 7
  AND status = 'PAID'
ORDER BY shipped_at DESC, order_id DESC
LIMIT 10;
```

Do not attach observed output until this exact script has been run against the pinned MySQL 8.4 server and the result bytes have been captured.

## Boundary conditions and common defects

- **No `ORDER BY`:** the server is free to return rows in any order. An index scan that appears stable in development is not an ordering contract.
- **Tied sort keys:** add a unique tie-breaker for stable pagination.
- **`NULL`:** `column = NULL` does not test for missing values. Use `IS NULL` or `IS NOT NULL`; comparisons involving `NULL` can evaluate to `UNKNOWN`.
- **Predicate precedence:** `AND` binds more tightly than `OR`; use parentheses to express the intended grouping.
- **Aggregate filtering:** use `HAVING` for predicates on aggregate results, not `WHERE`.
- **Large offsets:** high `OFFSET` values can require the server to find and discard many preceding rows. Measure the actual plan and consider keyset pagination.
- **Application security:** parameter binding protects values; identifiers and sort directions generally require an allow-list because they cannot be treated as ordinary value parameters.
- **Projection drift:** `SELECT *` can silently change an API's returned shape when the table evolves.

## Design checklist

1. Name every returned column or expression explicitly.
2. Bind data values through the driver; never interpolate untrusted input.
3. Make `AND`/`OR` grouping explicit.
4. Distinguish `WHERE` from `HAVING`.
5. Add `ORDER BY` whenever row order matters.
6. Add a unique tie-breaker when paginating.
7. Test empty results, `NULL`, tied sort keys, minimum/maximum thresholds and invalid parameter values.
8. Inspect `EXPLAIN` on representative data before making performance claims.

Primary source: https://dev.mysql.com/doc/refman/8.4/en/

## Official MySQL 8.4 source locations

- [15.2.13 SELECT Statement](https://dev.mysql.com/doc/refman/8.4/en/select.html): select list, `FROM`, `WHERE`, `GROUP BY`, `HAVING`, `ORDER BY` and `LIMIT`.
- [14.4.2 Comparison Functions and Operators](https://dev.mysql.com/doc/refman/8.4/en/comparison-operators.html): comparison and NULL-safe operators.
- [5.3.4.6 Working with NULL Values](https://dev.mysql.com/doc/refman/8.4/en/working-with-null.html): NULL comparisons and `IS NULL` predicates.
- [10.8.1 Optimizing Queries with EXPLAIN](https://dev.mysql.com/doc/refman/8.4/en/using-explain.html): inspect optimizer plans rather than inferring execution from SQL text.

These official pages were opened during Session 1 source research. This is not independent editorial approval.

---

Status: DRAFT
Publication: NOT_PUBLISHED
Language: SQL
Dialect: MySQL 8.4
Source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW


## Release and verification gates

- Content status: DRAFT; not published.
- Independent technical/editorial review: PENDING.
- MySQL 8.4 trusted-runner execution: PENDING; no execution result is claimed in this authoring environment.
- Flyway migration validation on a clean database and an existing V41 database: PENDING.
- Source-section approval: PENDING independent review.

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
