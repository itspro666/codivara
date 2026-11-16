# Practical lab: build a deterministic order-search query in MySQL 8.4

## Outcome

Build a parameter-ready query that returns only paid orders for one customer, calculates a derived value, handles tied timestamps deterministically and limits the result set. You will also identify why a query without a complete `ORDER BY` is not safe for pagination.

## Prerequisites and safety

- MySQL Server 8.4 and a MySQL client or an approved SQL IDE.
- A disposable local schema/session. The lab creates only a `TEMPORARY` table; do not adapt it directly against production data.
- Use a fresh connection for a clean run. Temporary tables are connection-scoped.
- The statements below are candidate teaching SQL. Their output has not been runtime-verified in this checkpoint.

## Step 1 — Create a minimal fixture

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
```

The primary key makes `order_id` unique. `shipped_at` is nullable so the fixture includes a missing timestamp. Two paid orders share the same timestamp so the lab can test tie-breaking.

## Step 2 — Project only the required values

```sql
SELECT order_id,
       total_amount,
       total_amount * 0.10 AS estimated_tax
FROM codivara_orders;
```

Inspect the output columns. `estimated_tax` is an expression, not a stored column. The query deliberately avoids `SELECT *`, so adding a fixture column will not silently expand the result shape.

## Step 3 — Filter input rows

```sql
SELECT order_id, total_amount
FROM codivara_orders
WHERE customer_id = 7
  AND status = 'PAID';
```

The pending order and the other customer's order should not satisfy both predicates. In application code, replace literal values with bound parameters supplied by the database driver. Do not build the SQL by concatenating a customer-supplied value.

## Step 4 — Make ordering deterministic

```sql
SELECT order_id, total_amount, shipped_at
FROM codivara_orders
WHERE customer_id = 7
  AND status = 'PAID'
ORDER BY shipped_at DESC, order_id DESC
LIMIT 10 OFFSET 0;
```

The timestamp alone is not unique in this fixture. `order_id` is a unique tie-breaker. Remove `order_id` from `ORDER BY` and repeat the query: the database is not required to preserve a stable order among equal timestamps. Do not treat one observed order as a guarantee.

## Step 5 — Investigate boundaries

Run each query independently and record the actual result or diagnostic from the pinned MySQL server:

```sql
-- Empty-result boundary
SELECT order_id
FROM codivara_orders
WHERE customer_id = -1
ORDER BY order_id;

-- NULL boundary: IS NULL is the intended predicate
SELECT order_id
FROM codivara_orders
WHERE shipped_at IS NULL
ORDER BY order_id;

-- Deliberately incorrect NULL comparison: inspect why this does not match NULL rows
SELECT order_id
FROM codivara_orders
WHERE shipped_at = NULL;

-- OR/AND precedence: compare with and without explicit parentheses
SELECT order_id
FROM codivara_orders
WHERE customer_id = 7 AND status = 'PAID' OR total_amount >= 200;

SELECT order_id
FROM codivara_orders
WHERE customer_id = 7 AND (status = 'PAID' OR total_amount >= 200);
```

Do not infer the exact output from this text. Capture the actual rows and diagnostics after executing on the pinned MySQL 8.4 build.

## Step 6 — Add a plan investigation

```sql
EXPLAIN
SELECT order_id, total_amount, shipped_at
FROM codivara_orders
WHERE customer_id = 7
  AND status = 'PAID'
ORDER BY shipped_at DESC, order_id DESC
LIMIT 10;
```

Explain what the plan reports for the temporary fixture, but do not claim that a plan on four rows predicts production performance. A meaningful performance investigation requires representative cardinality, distribution, indexes, server configuration and repeated measurements.

## Exercises

1. Add an `order_id` above the current range with the same `shipped_at` timestamp. Explain why the tie-breaker determines the relative order.
2. Add a paid order with `shipped_at = NULL`. Check MySQL's NULL ordering behavior and decide whether the product requirement needs an explicit NULL-ordering expression.
3. Replace offset pagination with keyset pagination using the last `(shipped_at, order_id)` pair from the previous page. Define how the query should behave when the cursor timestamp is NULL before writing the predicate.
4. In a driver-based application, parameterize `customer_id`, status and the amount threshold. Explain why an `ORDER BY` column name selected by a user must be mapped through an allow-list rather than inserted as an ordinary parameter.

## Verification record required before publication

- Run the exact SQL bytes against a clean MySQL 8.4 instance.
- Record server version, SQL mode, storage engine, command/client, stdout, stderr, diagnostics and exit status.
- Capture and hash the exact source and output bytes.
- Include normal, empty, NULL, tied-sort-key and deliberate-error cases.
- Attach trusted-runner identity and a passing result for the exact code hash.
- Obtain independent editorial review of the tutorial's correctness and pedagogical clarity.

## Sources

- [15.2.13 SELECT Statement](https://dev.mysql.com/doc/refman/8.4/en/select.html)
- [5.3.4.6 Working with NULL Values](https://dev.mysql.com/doc/refman/8.4/en/working-with-null.html)
- [14.4.2 Comparison Functions and Operators](https://dev.mysql.com/doc/refman/8.4/en/comparison-operators.html)
- [10.8.1 Optimizing Queries with EXPLAIN](https://dev.mysql.com/doc/refman/8.4/en/using-explain.html)

---

Status: DRAFT
Publication: NOT_PUBLISHED
Language: SQL
Dialect: MySQL 8.4
Source review: Exact official sections identified and opened; independent editorial review pending
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW


## Release and verification gates

- Content status: DRAFT; not published.
- Independent technical/editorial review: PENDING.
- MySQL 8.4 trusted-runner execution: PENDING; no execution result is claimed in this authoring environment.
- Flyway migration validation on a clean database and an existing V41 database: PENDING.
- Source-section approval: PENDING independent review.
