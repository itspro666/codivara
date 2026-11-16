# SQL interview: NULL, three-valued logic and anti-joins

## Interview question

A customer table contains nullable email addresses. A developer uses `email = NULL` to find missing addresses and uses `customer_id NOT IN (SELECT customer_id FROM blocked_customers)` to exclude blocked customers. The subquery can contain NULL. Explain both defects and propose safer queries and tests.

## Interview-ready answer

Use `IS NULL` to test for missing values; ordinary equality with NULL evaluates to UNKNOWN, not TRUE. SQL predicates use TRUE, FALSE and UNKNOWN, and WHERE retains only TRUE rows. A NULL in a `NOT IN` result can make nonmatching comparisons UNKNOWN, unexpectedly filtering rows. Use `NOT EXISTS` with a carefully defined correlation and explicit business rules for nullable keys. Distinguish `COUNT(*)` from `COUNT(nullable_column)`, and label MySQL's `<=>` as a dialect-specific NULL-safe equality operator.

## Detailed answer

### 1. NULL is not an ordinary value

NULL represents a missing or unknown value. It is not interchangeable with zero, false or an empty string. A comparison such as `email = NULL` does not evaluate to TRUE for a NULL email; it evaluates to UNKNOWN. Therefore the correct predicate for missing emails is `email IS NULL`.

### 2. SQL predicates use three truth values

For ordinary comparisons, the result can be TRUE, FALSE or UNKNOWN. Negating UNKNOWN leaves UNKNOWN. WHERE keeps rows only when the predicate is TRUE, so UNKNOWN rows are not selected. This affects compound predicates, negation and anti-join patterns.

### 3. Why NOT IN can surprise

`NOT IN` is conceptually a conjunction of inequality comparisons. If the list/subquery contains NULL, a candidate value that does not match any non-NULL value still has an UNKNOWN comparison with NULL. The overall predicate can therefore be UNKNOWN instead of TRUE. This is a common reason an apparently valid anti-join returns no rows or fewer rows than expected.

A correlated `NOT EXISTS` expresses the absence of a matching row without using the nullable subquery result as a list of values:

```sql
SELECT c.customer_id
FROM customers AS c
WHERE NOT EXISTS (
    SELECT 1
    FROM blocked_customers AS b
    WHERE b.customer_id = c.customer_id
);
```

The author still must define what a NULL key means. If both sides can contain NULL and NULL should count as a match, ordinary equality in the correlation is not sufficient; the intended null-matching rule must be explicit. Do not silently change semantics by swapping operators.

### 4. Aggregates have different counting rules

`COUNT(*)` counts rows. `COUNT(email)` counts non-NULL email values. `COUNT(DISTINCT email)` counts distinct non-NULL email values. MySQL documents that aggregate functions generally ignore NULL arguments. The selected aggregate must match the metric being reported.

### 5. MySQL-specific operator

MySQL's `<=>` is NULL-safe equality: it treats two NULL operands as equal and a NULL/non-NULL pair as unequal. It is useful in MySQL-specific code, but `IS NULL` is clearer for a simple null test and more portable across SQL implementations.

## Follow-up questions

1. Why does `NULL = NULL` not evaluate to TRUE under ordinary SQL equality?
2. Why does `NOT UNKNOWN` remain UNKNOWN?
3. When can `NOT IN` and `NOT EXISTS` produce different results?
4. If both join keys are nullable, what exact business rule determines whether NULL should match NULL?
5. Why can `COUNT(*)` and `COUNT(column)` return different values?
6. What portability issue arises if an application uses MySQL's `<=>` operator?

## Interviewer intent

Tests precise reasoning about NULL semantics, three-valued logic, anti-join correctness, aggregate counting and dialect portability. It is a scenario-based question and is not attributed to a named employer.

## Sources

- [5.3.4.6 Working with NULL Values](https://dev.mysql.com/doc/refman/8.4/en/working-with-null.html)
- [14.4.2 Comparison Functions and Operators](https://dev.mysql.com/doc/refman/8.4/en/comparison-operators.html)
- [14.19.1 Aggregate Function Descriptions](https://dev.mysql.com/doc/refman/8.4/en/aggregate-functions.html)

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
