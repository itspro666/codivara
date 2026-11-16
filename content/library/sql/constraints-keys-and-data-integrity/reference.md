# Constraints, keys and data integrity — MySQL 8.4 reference

## Core contract
A primary key identifies each row; a unique constraint prevents duplicate candidate values; a foreign key enforces a referential relationship; NOT NULL rejects missing values; and CHECK constrains row values. Constraints are the final integrity boundary even when the application performs earlier validation. In MySQL, use an engine that supports the required constraint behavior and verify enforcement on the declared version.

## Worked MySQL 8.4 example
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

## Why the example works
The schema enforces unique customer email, nonnegative money-like values and an existing parent customer for each invoice. `ON DELETE RESTRICT` prevents removing a customer that still has referencing invoices.

## Engineering implications
A CHECK condition that evaluates UNKNOWN due to NULL does not replace NOT NULL. MySQL 8.4 does not permit foreign-key constraints on TEMPORARY parent or child tables, so the lab uses ordinary InnoDB tables inside a disposable schema. Foreign-key actions and indexing requirements depend on engine and schema details. Disabling foreign_key_checks is not a normal data-fix mechanism; it can permit inconsistent data that must be separately validated.

## Verification questions
- Which schema/query invariant is being enforced?
- Which behavior is MySQL-specific?
- What concurrency or NULL case could invalidate a naive interpretation?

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

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
