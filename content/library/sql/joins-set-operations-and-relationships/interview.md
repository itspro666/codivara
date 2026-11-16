# Joins, set operations and relationships — MySQL 8.4 interview guide

## Interview question
Why can moving a filter from the ON clause to WHERE change a LEFT JOIN result?

## Short answer
A LEFT JOIN preserves unmatched left rows by adding NULLs for right-side columns. A right-side filter in WHERE runs after that NULL extension and may reject the unmatched rows. Keeping an optional-side matching condition in ON preserves those rows.

## Detailed answer
The ON predicate defines which right-side rows match a left row. For a left row with no match, the database emits one row with NULL right-side columns. A WHERE predicate that requires a right-side value to be true removes that row. Cardinality must also be understood: joining to multiple matches yields multiple output rows, which can inflate aggregates unless the query groups or pre-aggregates at the correct grain.

## SQL to reason about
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

## Follow-up questions
1. When should UNION ALL be preferred?
2. What is a many-to-many join?
3. How can joins inflate aggregate totals?
4. Does a foreign key imply uniqueness on the referencing column?

## Evaluation rubric
A strong answer names the MySQL 8.4 dialect/version, explains the logical behavior, identifies a concrete failure/concurrency/NULL boundary, and proposes a test that distinguishes a correct design from an unsafe one.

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
