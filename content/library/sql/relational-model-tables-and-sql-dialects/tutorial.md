# Practical lab: Relational model, tables and SQL dialects in MySQL 8.4

## Measurable outcome
Model a small relation with database-enforced constraints and explain which semantics belong to MySQL 8.4.

## Prerequisites
Tables, primary keys, data types and basic SELECT syntax.

## Lab SQL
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

## Guided procedure
1. Run the temporary-table example in a MySQL 8.4 session.
2. Attempt to insert a duplicate SKU and a negative price; inspect the constraint errors.
3. Run the SELECT without ORDER BY and explain why its observed order is not guaranteed.
4. Compare BOOLEAN, DECIMAL and VARCHAR choices with the application domain.
5. Identify one MySQL extension in the schema/query and state how another SQL engine would differ.

## Challenge
Design a tenant-scoped product table with stable identity, unique tenant/SKU pair, nonnegative price and explicit character set/collation. Document the exact MySQL 8.4 contract and a portability note for another engine.

## Evidence to capture
Record server version, SQL mode, storage engine, schema setup, exact statements, rows affected, result sets, warnings, errors and transaction cleanup. Use a disposable MySQL 8.4 schema; do not experiment with destructive statements on production data.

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
