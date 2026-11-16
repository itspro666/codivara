# Relational model, tables and SQL dialects — MySQL 8.4 reference

## Core contract
Relational schemas describe relations as tables with rows and columns, but practical SQL engines also expose constraints, types, indexes, collations and vendor-specific behavior. SQL result sets commonly use bag semantics: duplicate rows can remain unless a distinct operation is requested. Portability requires identifying the dialect and testing semantics, not merely avoiding unfamiliar keywords.

## Worked MySQL 8.4 example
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

## Why the example works
The primary key provides row identity, the unique key protects SKU uniqueness, NOT NULL and CHECK constrain values, and the query declares a deterministic order. The table is temporary to keep the lab isolated from permanent schemas.

## Engineering implications
SQL tables have no intrinsic presentation order. A SELECT without ORDER BY may return rows in any order. Numeric precision, collation, JSON behavior, CHECK enforcement, identity generation and transaction semantics can differ across database products and versions. This example is MySQL 8.4, not universal SQL.

## Verification questions
- Which schema/query invariant is being enforced?
- Which behavior is MySQL-specific?
- What concurrency or NULL case could invalidate a naive interpretation?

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

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
