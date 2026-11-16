# NULL semantics and three-valued logic in MySQL 8.4

## Meaning of NULL

`NULL` represents a missing or unknown value; it is not the same as numeric zero, an empty string or a false Boolean value. In SQL predicate evaluation, a comparison involving `NULL` commonly yields `UNKNOWN` rather than `TRUE` or `FALSE`. A `WHERE` clause retains only rows for which its predicate is true, so both false and unknown rows are filtered out.

This article describes MySQL 8.4 behavior. The SQL three-valued-logic model is broadly shared, but operators such as MySQL's NULL-safe equality operator `<=>`, coercion rules and type-specific details must be treated as dialect-specific.

## Testing for missing values

Use `IS NULL` and `IS NOT NULL`:

```sql
SELECT customer_id
FROM customers
WHERE phone_number IS NULL;
```

Do not write `phone_number = NULL` or `phone_number <> NULL` to test for missing values. Ordinary equality and inequality comparisons with `NULL` do not return true for a null operand.

MySQL also provides the NULL-safe equality operator `<=>`. It returns true when both operands are NULL and false when exactly one is NULL. It is a MySQL-specific operator and should not be presented as portable standard SQL syntax:

```sql
SELECT NULL <=> NULL AS both_missing,
       10 <=> NULL AS one_missing,
       10 <=> 10 AS equal_non_null;
```

## Three-valued predicate reasoning

A useful truth table for a simple comparison is:

| Expression | Result |
|---|---|
| `5 = 5` | TRUE |
| `5 = 6` | FALSE |
| `5 = NULL` | UNKNOWN (`NULL`) |
| `NULL = NULL` | UNKNOWN (`NULL`) |

`NOT UNKNOWN` is still UNKNOWN. This matters for negated predicates and especially `NOT IN` when the candidate list or subquery can contain NULL. For example, if a `NOT IN` list contains a NULL and no equality match is found, the predicate may be UNKNOWN rather than TRUE. Prefer `NOT EXISTS` for anti-join logic when nullable values can occur, and write the correlation predicate carefully.

## Aggregates and grouping

Most aggregate functions ignore NULL arguments. `COUNT(*)` counts rows, while `COUNT(column_name)` counts rows where that expression is non-NULL. `COUNT(DISTINCT column_name)` counts distinct non-NULL values. MySQL treats NULL values as equal for `GROUP BY`, so NULL keys form one group.

Do not use `COUNT(nullable_column)` when the requirement is to count rows; use `COUNT(*)` unless the intended metric is specifically the count of non-NULL values.

## Replacing or preserving missing values

`COALESCE(a, b, ...)` returns the first non-NULL argument. It is useful for display defaults and carefully defined calculations, but replacing NULL with a sentinel can erase the distinction between “unknown” and a real value. Choose a fallback only when the business meaning supports it.

Avoid using `COALESCE` indiscriminately in predicates on indexed columns. Wrapping an indexed column in a function can affect index access; inspect the actual plan before making a performance claim.

## Worked fixture

```sql
CREATE TEMPORARY TABLE codivara_contacts (
    contact_id BIGINT PRIMARY KEY,
    email VARCHAR(255) NULL,
    opted_in BOOLEAN NOT NULL
);

INSERT INTO codivara_contacts (contact_id, email, opted_in)
VALUES (1, 'a@example.test', TRUE),
       (2, NULL, TRUE),
       (3, '', FALSE),
       (4, 'd@example.test', FALSE);

-- Missing email only; the empty string is a present value.
SELECT contact_id
FROM codivara_contacts
WHERE email IS NULL
ORDER BY contact_id;

-- Count rows and count known email values separately.
SELECT COUNT(*) AS all_contacts,
       COUNT(email) AS contacts_with_non_null_email
FROM codivara_contacts;

-- MySQL-specific NULL-safe equality.
SELECT contact_id
FROM codivara_contacts
WHERE email <=> NULL
ORDER BY contact_id;
```

No observed output is asserted here. Execute the exact bytes on the pinned MySQL 8.4 server before attaching runtime evidence.

## Common defects

- Treating `NULL`, `0`, `FALSE` and `''` as interchangeable.
- Using `= NULL` or `<> NULL` instead of `IS NULL`/`IS NOT NULL`.
- Assuming `NOT IN` is safe when the subquery can return NULL.
- Using `COUNT(column)` when the intended metric is row count.
- Replacing missing values with a sentinel that is also a valid domain value.
- Assuming MySQL's `<=>` operator is portable SQL.
- Forgetting that `NULL` values form a group under MySQL `GROUP BY` semantics.

## Review checklist

1. Is NULL semantically different from an empty string, zero or false in this domain?
2. Are null tests written with `IS NULL`/`IS NOT NULL`?
3. Can a `NOT IN` subquery return NULL? If so, should the query use `NOT EXISTS`?
4. Does the aggregate need to count rows or non-NULL values?
5. Is a fallback value semantically safe?
6. Are MySQL-only operators clearly labelled?
7. Are NULL boundary cases present in the tests?

Primary source: https://dev.mysql.com/doc/refman/8.4/en/

## Official MySQL 8.4 source locations

- [5.3.4.6 Working with NULL Values](https://dev.mysql.com/doc/refman/8.4/en/working-with-null.html): NULL as an unknown value, comparison behavior and grouping.
- [14.4.2 Comparison Functions and Operators](https://dev.mysql.com/doc/refman/8.4/en/comparison-operators.html): `<=>` and comparison operator semantics.
- [14.19.1 Aggregate Function Descriptions](https://dev.mysql.com/doc/refman/8.4/en/aggregate-functions.html): aggregate behavior, including NULL handling.

These official pages were opened during Session 1 research. Independent editorial approval remains pending.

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
