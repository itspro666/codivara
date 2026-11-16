# SQL interview: projection, filtering, ordering and stable pagination

## Interview question

An API returns a customer's paid orders, sorted by shipment time, and exposes page-based pagination. The implementation currently uses `SELECT *`, filters with a mixture of `AND` and `OR`, and orders only by `shipped_at`. Explain the correctness and maintainability risks, then propose a safer MySQL 8.4 query and a test strategy.

## Interview-ready answer

Use an explicit select list, parameterized predicates with deliberate parentheses, and a deterministic `ORDER BY` that ends with a unique key. Add `LIMIT` only after defining the sort order. Handle `NULL` with `IS NULL`/`IS NOT NULL`, not `= NULL`. For frequently changing datasets or deep pages, evaluate keyset pagination rather than relying on large offsets. Validate the plan with `EXPLAIN` on representative data; do not infer performance from query syntax alone.

## Detailed answer

### 1. Define the output contract

`SELECT *` couples the API response to the table's current physical columns. A schema change can expose an unintended field, increase payload size or alter the response shape. Explicit projection makes the returned fields and calculated expressions reviewable.

### 2. Make filtering logic unambiguous

SQL evaluates `AND` more tightly than `OR`. A predicate such as `customer_id = ? AND status = 'PAID' OR total_amount >= ?` is grouped as `(customer_id = ? AND status = 'PAID') OR total_amount >= ?`. That can include expensive orders belonging to other customers. If the requirement is “this customer and (paid or above threshold),” write the parentheses explicitly. Bind values through the database driver; do not interpolate them into SQL text.

### 3. Require a total order for pagination

Ordering only by `shipped_at` leaves rows with equal timestamps tied. The server can return tied rows in either relative order, and offset pages can then duplicate or omit rows between requests. Add a unique tie-breaker such as `order_id`:

```sql
SELECT order_id, shipped_at, total_amount
FROM orders
WHERE customer_id = ?
  AND status = ?
ORDER BY shipped_at DESC, order_id DESC
LIMIT ? OFFSET ?;
```

This gives a deterministic order for a fixed database state. It does not make offset pagination immune to concurrent inserts/deletes. For deep pages or rapidly changing data, define a keyset cursor containing the complete ordering key. NULL ordering must be part of that cursor design; do not assume a nullable timestamp behaves like a non-null value.

### 4. Distinguish SQL semantics from optimizer behavior

`WHERE` filters rows; `ORDER BY` requests presentation order; `LIMIT` restricts the returned slice. The optimizer can choose a different physical plan while preserving semantics. Use `EXPLAIN` to inspect the chosen plan. Index design must account for predicate columns, ordering, selectivity, write overhead and actual workload; adding every conceivable index is not a sound optimization strategy.

### 5. Handle NULL explicitly

`NULL` represents an unknown/missing value. Ordinary comparisons with it do not produce true/false in the same way as ordinary values. Use `IS NULL` or `IS NOT NULL` for null tests. If the API must place undated orders last, encode and test that rule explicitly rather than relying on an accidental default ordering assumption.

## Example review checklist

- Is every returned field intentional?
- Are values bound as parameters?
- Are mixed `AND`/`OR` conditions parenthesized to match the business rule?
- Is the sort order complete and deterministic?
- Is there a defined NULL policy?
- Is pagination correct under concurrent writes?
- Does the index strategy have evidence from representative plans and measurements?

## Follow-up questions

1. Why does `ORDER BY created_at` alone fail to define a total order when timestamps can collide?
2. What is the difference between a deterministic sort for one database snapshot and stable pagination across concurrent writes?
3. Why can a placeholder bind a value but generally cannot stand in for a column identifier or `ASC`/`DESC` keyword?
4. What happens when `shipped_at = NULL` is used in a `WHERE` predicate, and what predicate should replace it?
5. How would you design a keyset cursor when the first ordering column is nullable?
6. What evidence would you collect before adding a composite index?

## Interviewer intent

The question tests whether the candidate can reason about result shape, predicate precedence, NULL semantics, ordering guarantees, pagination consistency and evidence-based optimization. It is a scenario-based assessment, not a claim that a particular employer asks this exact question.

## Source references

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
