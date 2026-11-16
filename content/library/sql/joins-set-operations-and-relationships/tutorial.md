# Practical lab: Joins, set operations and relationships in MySQL 8.4

## Measurable outcome
Predict join cardinality, preserve unmatched records correctly and select the intended set operator.

## Prerequisites
Primary/foreign keys, NULL semantics and SELECT filtering.

## Lab SQL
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

## Guided procedure
1. Run the setup and LEFT JOIN query.
2. Move `o.status = 'PAID'` into WHERE and compare the customer rows returned.
3. Add a second PAID order for one customer and observe one-to-many row multiplication.
4. Create a UNION and UNION ALL example with an overlapping row.
5. Inspect the foreign-key relationship and separately identify any uniqueness constraint needed for one-to-one cardinality.

## Challenge
Write a customer report that includes customers with no successful payments, counts successful payments without double-counting invoices, and returns a stable order. Include tests for zero, one and multiple matching rows.

## Evidence to capture
Record server version, SQL mode, storage engine, schema setup, exact statements, rows affected, result sets, warnings, errors and transaction cleanup. Use a disposable MySQL 8.4 schema; do not experiment with destructive statements on production data.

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
