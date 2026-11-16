# Joins, set operations and relationships — MySQL 8.4 reference

## Core contract
A join combines row sources using a predicate or common column names. An INNER JOIN retains matched pairs; an outer join additionally preserves unmatched rows from one side. Predicate placement matters: a right-table condition in WHERE can eliminate NULL-extended rows and turn a LEFT JOIN into an effective inner filter. UNION combines result sets; UNION ALL preserves duplicates.

## Worked MySQL 8.4 example
```sql
CREATE TEMPORARY TABLE customer_demo (id INT PRIMARY KEY, name VARCHAR(40));
CREATE TEMPORARY TABLE order_demo (id INT PRIMARY KEY, customer_id INT, status VARCHAR(12));
INSERT INTO customer_demo VALUES (1,'Ari'),(2,'Mina'),(3,'Noor');
INSERT INTO order_demo VALUES (10,1,'PAID'),(11,1,'VOID'),(12,2,'VOID');

SELECT c.id, c.name, o.id AS paid_order_id
FROM customer_demo AS c
LEFT JOIN order_demo AS o
  ON o.customer_id = c.id AND o.status = 'PAID'
ORDER BY c.id, o.id;
```

## Why the example works
The filter for paid orders belongs in ON when all customers must remain in the result. Customers with no paid order receive NULL in the order columns. Moving `o.status='PAID'` to WHERE rejects those rows because the predicate becomes UNKNOWN for the NULL-extended row.

## Engineering implications
A join can multiply rows when the join key is not unique. Aggregating after an accidental many-to-many join can inflate totals. Verify cardinality, use constraints to express intended uniqueness, and pre-aggregate where necessary. UNION requires compatible column counts/types; UNION removes duplicates while UNION ALL does not.

## Verification questions
- Which schema/query invariant is being enforced?
- Which behavior is MySQL-specific?
- What concurrency or NULL case could invalidate a naive interpretation?

## Dialect and safety boundary
A join can multiply rows when the join key is not unique. Aggregating after an accidental many-to-many join can inflate totals. Verify cardinality, use constraints to express intended uniqueness, and pre-aggregate where necessary. UNION requires compatible column counts/types; UNION removes duplicates while UNION ALL does not.

## Common mistakes
- Moving an optional-side predicate from ON to WHERE without considering outer-join preservation.
- Assuming a foreign key guarantees one-to-one cardinality.
- Using UNION when duplicate preservation is required or UNION ALL when deduplication is required.

## Verification gates
Status: DRAFT
- Publication: NOT_PUBLISHED
- Independent editorial review: PENDING_INDEPENDENT_REVIEW
- MySQL trusted-runner execution: PENDING_TRUSTED_RUNNER
- Live MySQL 8.4/Flyway migration rehearsal: PENDING_MYSQL_FLYWAY

## Source sections checked
- [MySQL 8.4 Reference Manual — JOIN Clause](https://dev.mysql.com/doc/refman/8.4/en/join.html) — 15.2.13.2 JOIN Clause; INNER/CROSS/LEFT/RIGHT/NATURAL joins, ON and USING.
- [MySQL 8.4 Reference Manual — Set Operations with UNION, INTERSECT, and EXCEPT](https://dev.mysql.com/doc/refman/8.4/en/set-operations.html) — 15.2.14 Set Operations with UNION, INTERSECT, and EXCEPT; result ordering and parentheses.
- [MySQL 8.4 Reference Manual — FOREIGN KEY Constraints](https://dev.mysql.com/doc/refman/8.4/en/create-table-foreign-keys.html) — 15.1.20.5 FOREIGN KEY Constraints; referential actions and enforcement.

Source edition: MySQL 8.4 Reference Manual; MySQL 8.4.13 documentation snapshot; SQL behavior labelled as MySQL-specific where required. Sources opened and mapped: 2026-11-15. Source mapping is not independent editorial approval. SQL examples have not been executed in this environment.

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
