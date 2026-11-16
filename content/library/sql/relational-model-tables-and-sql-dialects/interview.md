# Relational model, tables and SQL dialects — MySQL 8.4 interview guide

## Interview question
What is the difference between relational concepts and SQL dialect behavior, and why is an ORDER BY clause required for deterministic result ordering?

## Short answer
Relational theory supplies logical concepts such as relations, attributes and keys; SQL engines implement additional typing, constraint, collation, transaction and query features. Without ORDER BY, row order is not guaranteed. Dialect and version are part of a reproducible query contract.

## Detailed answer
A schema must encode identity and invariants rather than rely only on application checks. SQL commonly preserves duplicate result rows unless DISTINCT is requested. Physical storage order is not a presentation guarantee. MySQL syntax and behavior—such as data types, upsert forms, collations and InnoDB locking—must be labelled and tested against the declared server version.

## SQL to reason about
```sql
CREATE TEMPORARY TABLE product_demo (
  product_id BIGINT PRIMARY KEY,
  sku VARCHAR(32) NOT NULL UNIQUE,
  active BOOLEAN NOT NULL DEFAULT TRUE,
  price DECIMAL(10,2) NOT NULL CHECK (price >= 0)
) ENGINE=InnoDB;

INSERT INTO product_demo (product_id, sku, active, price) VALUES
  (1, 'SKU-001', TRUE, 19.90),
  (2, 'SKU-002', TRUE, 25.00);

SELECT sku, price FROM product_demo WHERE active = TRUE ORDER BY sku;
```

## Follow-up questions
1. What does bag semantics mean in SQL?
2. Does a primary key guarantee display order?
3. Why use DECIMAL rather than FLOAT for money?
4. Which features in this example are engine-specific?

## Evaluation rubric
A strong answer names the MySQL 8.4 dialect/version, explains the logical behavior, identifies a concrete failure/concurrency/NULL boundary, and proposes a test that distinguishes a correct design from an unsafe one.

## Dialect and safety boundary
SQL tables have no intrinsic presentation order. A SELECT without ORDER BY may return rows in any order. Numeric precision, collation, JSON behavior, CHECK enforcement, identity generation and transaction semantics can differ across database products and versions. This example is MySQL 8.4, not universal SQL.

## Common mistakes
- Assuming rows are returned in insertion or primary-key order without ORDER BY.
- Treating SQL dialects as interchangeable when types, upserts, JSON and locking behavior differ.
- Using floating-point columns for exact financial amounts.

## Verification gates
Status: DRAFT
- Publication: NOT_PUBLISHED
- Independent editorial review: PENDING_INDEPENDENT_REVIEW
- MySQL trusted-runner execution: PENDING_TRUSTED_RUNNER
- Live MySQL 8.4/Flyway migration rehearsal: PENDING_MYSQL_FLYWAY

## Source sections checked
- [MySQL 8.4 Reference Manual — Overview of the MySQL Database Management System](https://dev.mysql.com/doc/refman/8.4/en/what-is-mysql.html) — 1.2.1 What Is MySQL?; relational database management system overview.
- [MySQL 8.4 Reference Manual — MySQL Standards Compliance](https://dev.mysql.com/doc/refman/8.4/en/compatibility.html) — 1.7.1 MySQL Extensions to Standard SQL; 1.7.2 MySQL Differences from Standard SQL; 1.7.3 How MySQL Deals with Constraints.
- [MySQL 8.4 Reference Manual — Data Types](https://dev.mysql.com/doc/refman/8.4/en/data-types.html) — Chapter 13 Data Types: numeric, date/time, string, spatial and JSON categories.
- [MySQL 8.4 Reference Manual — CREATE TABLE Statement](https://dev.mysql.com/doc/refman/8.4/en/create-table.html) — 15.1.20 CREATE TABLE Statement; column definitions, indexes, foreign keys and CHECK constraints.

Source edition: MySQL 8.4 Reference Manual; MySQL 8.4.13 documentation snapshot; SQL behavior labelled as MySQL-specific where required. Sources opened and mapped: 2026-11-15. Source mapping is not independent editorial approval. SQL examples have not been executed in this environment.
