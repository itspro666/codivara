# Constraints, keys and data integrity — MySQL 8.4 interview guide

## Interview question
Why are database constraints required even when an application validates the same inputs?

## Short answer
Application checks improve user feedback but can race or be bypassed by other writers. Constraints enforce invariants atomically at the database boundary. Primary/unique keys, foreign keys, NOT NULL and CHECK each protect different properties.

## Detailed answer
A service can validate an email before insert, but concurrent requests can both pass the check; the unique constraint resolves the race. A foreign key prevents dangling child references, while CHECK protects row-local conditions and NOT NULL rejects missing values. Deletion actions must reflect retention and ownership rules, not convenience alone.

## SQL to reason about
```sql
-- Run only in a disposable schema; these are persistent InnoDB tables because MySQL does not allow foreign keys on TEMPORARY tables.
DROP TABLE IF EXISTS invoice_integrity_demo;
DROP TABLE IF EXISTS customer_integrity_demo;
CREATE TABLE customer_integrity_demo (
  customer_id BIGINT PRIMARY KEY,
  email VARCHAR(254) NOT NULL UNIQUE,
  credit_limit DECIMAL(12,2) NOT NULL CHECK (credit_limit >= 0)
) ENGINE=InnoDB;

CREATE TABLE invoice_integrity_demo (
  invoice_id BIGINT PRIMARY KEY,
  customer_id BIGINT NOT NULL,
  total DECIMAL(12,2) NOT NULL CHECK (total >= 0),
  CONSTRAINT fk_invoice_customer FOREIGN KEY (customer_id)
    REFERENCES customer_integrity_demo(customer_id) ON DELETE RESTRICT
) ENGINE=InnoDB;

INSERT INTO customer_integrity_demo VALUES (1, 'ari@example.test', 500.00);
INSERT INTO invoice_integrity_demo VALUES (100, 1, 49.95);
SELECT c.email, i.invoice_id, i.total FROM customer_integrity_demo c
JOIN invoice_integrity_demo i ON i.customer_id = c.customer_id;
```

## Follow-up questions
1. Can a CHECK constraint replace NOT NULL?
2. What happens on a foreign-key violation?
3. When is ON DELETE CASCADE appropriate?
4. Why does a uniqueness check in application code have a race?

## Evaluation rubric
A strong answer names the MySQL 8.4 dialect/version, explains the logical behavior, identifies a concrete failure/concurrency/NULL boundary, and proposes a test that distinguishes a correct design from an unsafe one.

## Dialect and safety boundary
A CHECK condition that evaluates UNKNOWN due to NULL does not replace NOT NULL. MySQL 8.4 does not permit foreign-key constraints on TEMPORARY parent or child tables, so the lab uses ordinary InnoDB tables inside a disposable schema. Foreign-key actions and indexing requirements depend on engine and schema details. Disabling foreign_key_checks is not a normal data-fix mechanism; it can permit inconsistent data that must be separately validated.

## Common mistakes
- Relying only on front-end validation instead of a database constraint.
- Defining a foreign key on a MySQL TEMPORARY table; MySQL does not permit this.
- Assuming CHECK implies NOT NULL.
- Choosing ON DELETE CASCADE without considering historical/audit retention.
- Assuming a foreign key automatically makes its child column unique.

## Verification gates
Status: DRAFT
- Publication: NOT_PUBLISHED
- Independent editorial review: PENDING_INDEPENDENT_REVIEW
- MySQL trusted-runner execution: PENDING_TRUSTED_RUNNER
- Live MySQL 8.4/Flyway migration rehearsal: PENDING_MYSQL_FLYWAY

## Source sections checked
- [MySQL 8.4 Reference Manual — CREATE TABLE Statement](https://dev.mysql.com/doc/refman/8.4/en/create-table.html) — 15.1.20 CREATE TABLE Statement; indexes, foreign keys and CHECK constraints.
- [MySQL 8.4 Reference Manual — FOREIGN KEY Constraints](https://dev.mysql.com/doc/refman/8.4/en/create-table-foreign-keys.html) — 15.1.20.5 FOREIGN KEY Constraints; foreign_key_checks and referential actions.
- [MySQL 8.4 Reference Manual — CHECK Constraints](https://dev.mysql.com/doc/refman/8.4/en/create-table-check-constraints.html) — 15.1.20.6 CHECK Constraints; permitted expressions and enforcement.

Source edition: MySQL 8.4 Reference Manual; MySQL 8.4.13 documentation snapshot; SQL behavior labelled as MySQL-specific where required. Sources opened and mapped: 2026-11-15. Source mapping is not independent editorial approval. SQL examples have not been executed in this environment.
