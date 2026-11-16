# Practical lab: diagnose NULL behavior in MySQL 8.4

## Outcome

Distinguish NULL from zero, false and an empty string; use correct null predicates; identify a `NOT IN` null trap; and choose the correct aggregate for row counts versus known values.

## Prerequisites and safety

- MySQL Server 8.4 and a SQL client.
- A disposable local session. This lab creates a connection-scoped temporary table only.
- Do not run adapted examples against production tables without review.
- SQL and expected results are candidate teaching material; this checkpoint contains no live MySQL execution evidence.

## Step 1 — Create a fixture with distinct states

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
```

The fixture deliberately includes a NULL email and an empty email string. They are different values and should not be conflated.

## Step 2 — Compare the predicates

```sql
SELECT contact_id
FROM codivara_contacts
WHERE email IS NULL
ORDER BY contact_id;

SELECT contact_id
FROM codivara_contacts
WHERE email = NULL
ORDER BY contact_id;

SELECT contact_id
FROM codivara_contacts
WHERE email IS NOT NULL
ORDER BY contact_id;
```

Run each statement and record the actual rows. Explain why the second query is not a substitute for the first. Include the empty string row in your reasoning.

## Step 3 — Inspect three-valued logic

```sql
SELECT
    5 = 5 AS equal_values,
    5 = 6 AS unequal_values,
    5 = NULL AS compare_with_null,
    NULL = NULL AS compare_two_nulls,
    NOT (5 = NULL) AS negate_unknown;
```

Inspect the client rendering of NULL. Explain why `NOT UNKNOWN` does not become TRUE and why a WHERE clause does not retain an UNKNOWN predicate.

## Step 4 — Reproduce the NOT IN trap

```sql
CREATE TEMPORARY TABLE codivara_blocked_ids (
    blocked_id BIGINT NULL
);

INSERT INTO codivara_blocked_ids (blocked_id)
VALUES (4), (NULL);

SELECT contact_id
FROM codivara_contacts
WHERE contact_id NOT IN (
    SELECT blocked_id FROM codivara_blocked_ids
)
ORDER BY contact_id;

SELECT c.contact_id
FROM codivara_contacts AS c
WHERE NOT EXISTS (
    SELECT 1
    FROM codivara_blocked_ids AS b
    WHERE b.blocked_id = c.contact_id
)
ORDER BY c.contact_id;
```

Compare the actual results. Explain the NULL effect in `NOT IN`, then state the data-integrity assumptions under which an anti-join using `NOT EXISTS` expresses the intended rule. If the blocked key itself may be NULL, define whether that NULL has any business meaning.

## Step 5 — Choose the correct aggregate

```sql
SELECT COUNT(*) AS all_contacts,
       COUNT(email) AS known_email_values,
       COUNT(DISTINCT email) AS distinct_known_emails
FROM codivara_contacts;
```

Explain why the counts differ. Add another duplicate email and an additional NULL row, then repeat the query.

## Step 6 — Test MySQL's NULL-safe equality

```sql
SELECT contact_id
FROM codivara_contacts
WHERE email <=> NULL
ORDER BY contact_id;
```

This is MySQL-specific syntax. Explain what it compares and how you would express the same null test portably with `IS NULL`.

## Exercises

1. Add a nullable `last_login_at` field. Write separate queries for never logged in and logged in before a cutoff.
2. Create a `NOT IN` subquery that returns no rows, one matching key and one NULL. Explain each result.
3. Compare `COUNT(*)`, `COUNT(email)` and `COUNT(DISTINCT email)` after inserting duplicates and NULLs.
4. Decide whether `COALESCE(email, 'unknown')` is safe for a reporting export if `'unknown'` is also a possible real email value. Propose a representation that preserves the distinction.
5. Compare an `IS NULL` predicate with a function-wrapped predicate using `EXPLAIN` on representative indexed data. Do not generalize from the tiny temporary fixture.

## Verification record required before publication

- Execute the exact SQL source on a clean MySQL 8.4 server and record the full server patch/build and SQL mode.
- Capture stdout, stderr, diagnostics, exit status and exact output bytes for each step.
- Include NULL, empty-string, zero/false, duplicate, empty-subquery and NULL-containing-subquery cases.
- Hash the exact SQL and output bytes.
- Attach a passing trusted-runner record for the current SQL source hash.
- Obtain independent editorial review of the truth-table explanation and anti-join guidance.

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
