-- Codivara V42: substantive MySQL 8.4 SQL learning drafts for the 10 remaining topics.

-- UPDATE-only: preserves all content/source IDs and relationships.

-- All content and source review states remain DRAFT/PENDING. No publication promotion.

-- Rehearse on clean and existing MySQL 8.4 schemas after verified backup.

SET NAMES utf8mb4;

UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Relational model, tables and SQL dialects — MySQL 8.4 reference',
    x.content_markdown='# Relational model, tables and SQL dialects — MySQL 8.4 reference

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
  (1, ''SKU-001'', TRUE, 19.90),
  (2, ''SKU-002'', TRUE, 25.00);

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
',
    x.status='DRAFT', x.review_status='DRAFT'
WHERE l.slug='sql' AND t.slug='relational-model-tables-and-sql-dialects' AND x.slug='relational-model-tables-and-sql-dialects-reference' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='MySQL 8.4 Reference Manual — Overview of the MySQL Database Management System', s.source_url='https://dev.mysql.com/doc/refman/8.4/en/what-is-mysql.html', s.source_section_hint='1.2.1 What Is MySQL?; relational database management system overview',
    s.source_version='MySQL 8.4', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='REFERENCE' AND s.content_id=(SELECT id FROM language_reference_articles WHERE language_id=(SELECT id FROM languages WHERE slug='sql') AND slug='relational-model-tables-and-sql-dialects-reference')
  AND s.source_url='https://dev.mysql.com/doc/refman/8.4/en/';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Relational model, tables and SQL dialects — MySQL 8.4 tutorial',
    x.content_markdown='# Practical lab: Relational model, tables and SQL dialects in MySQL 8.4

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
  (1, ''SKU-001'', TRUE, 19.90),
  (2, ''SKU-002'', TRUE, 25.00);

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
',
    x.status='DRAFT', x.review_status='DRAFT'
WHERE l.slug='sql' AND t.slug='relational-model-tables-and-sql-dialects' AND x.slug='relational-model-tables-and-sql-dialects-practical-lab' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='MySQL 8.4 Reference Manual — Overview of the MySQL Database Management System', s.source_url='https://dev.mysql.com/doc/refman/8.4/en/what-is-mysql.html', s.source_section_hint='1.2.1 What Is MySQL?; relational database management system overview',
    s.source_version='MySQL 8.4', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='TUTORIAL' AND s.content_id=(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug='sql') AND slug='relational-model-tables-and-sql-dialects-practical-lab')
  AND s.source_url='https://dev.mysql.com/doc/refman/8.4/en/';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Relational model, tables and SQL dialects — MySQL 8.4 interview',
    x.question_text='What is the difference between relational concepts and SQL dialect behavior, and why is an ORDER BY clause required for deterministic result ordering?',
    x.short_answer='Relational theory supplies logical concepts such as relations, attributes and keys; SQL engines implement additional typing, constraint, collation, transaction and query features. Without ORDER BY, row order is not guaranteed. Dialect and version are part of a reproducible query contract.',
    x.detailed_answer='A schema must encode identity and invariants rather than rely only on application checks. SQL commonly preserves duplicate result rows unless DISTINCT is requested. Physical storage order is not a presentation guarantee. MySQL syntax and behavior—such as data types, upsert forms, collations and InnoDB locking—must be labelled and tested against the declared server version.

## SQL to reason about
```sql
CREATE TEMPORARY TABLE product_demo (
  product_id BIGINT PRIMARY KEY,
  sku VARCHAR(32) NOT NULL UNIQUE,
  active BOOLEAN NOT NULL DEFAULT TRUE,
  price DECIMAL(10,2) NOT NULL CHECK (price >= 0)
) ENGINE=InnoDB;

INSERT INTO product_demo (product_id, sku, active, price) VALUES
  (1, ''SKU-001'', TRUE, 19.90),
  (2, ''SKU-002'', TRUE, 25.00);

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

Source edition: MySQL 8.4 Reference Manual; MySQL 8.4.13 documentation snapshot; SQL behavior labelled as MySQL-specific where required. Sources opened and mapped: 2026-11-15. Source mapping is not independent editorial approval. SQL examples have not been executed in this environment.',
    x.code_example='```sql
CREATE TEMPORARY TABLE product_demo (
  product_id BIGINT PRIMARY KEY,
  sku VARCHAR(32) NOT NULL UNIQUE,
  active BOOLEAN NOT NULL DEFAULT TRUE,
  price DECIMAL(10,2) NOT NULL CHECK (price >= 0)
) ENGINE=InnoDB;

INSERT INTO product_demo (product_id, sku, active, price) VALUES
  (1, ''SKU-001'', TRUE, 19.90),
  (2, ''SKU-002'', TRUE, 25.00);

SELECT sku, price FROM product_demo WHERE active = TRUE ORDER BY sku;
```',
    x.follow_up_questions='1. What does bag semantics mean in SQL?
2. Does a primary key guarantee display order?
3. Why use DECIMAL rather than FLOAT for money?
4. Which features in this example are engine-specific?',
    x.status='DRAFT', x.review_status='DRAFT'
WHERE l.slug='sql' AND t.slug='relational-model-tables-and-sql-dialects' AND x.slug='relational-model-tables-and-sql-dialects-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='MySQL 8.4 Reference Manual — Overview of the MySQL Database Management System', s.source_url='https://dev.mysql.com/doc/refman/8.4/en/what-is-mysql.html', s.source_section_hint='1.2.1 What Is MySQL?; relational database management system overview',
    s.source_version='MySQL 8.4', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='INTERVIEW' AND s.content_id=(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug='sql') AND slug='relational-model-tables-and-sql-dialects-interview')
  AND s.source_url='https://dev.mysql.com/doc/refman/8.4/en/';

UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Joins, set operations and relationships — MySQL 8.4 reference',
    x.content_markdown='# Joins, set operations and relationships — MySQL 8.4 reference

## Core contract
A join combines row sources using a predicate or common column names. An INNER JOIN retains matched pairs; an outer join additionally preserves unmatched rows from one side. Predicate placement matters: a right-table condition in WHERE can eliminate NULL-extended rows and turn a LEFT JOIN into an effective inner filter. UNION combines result sets; UNION ALL preserves duplicates.

## Worked MySQL 8.4 example
```sql
CREATE TEMPORARY TABLE customer_demo (id INT PRIMARY KEY, name VARCHAR(40));
CREATE TEMPORARY TABLE order_demo (id INT PRIMARY KEY, customer_id INT, status VARCHAR(12));
INSERT INTO customer_demo VALUES (1,''Ari''),(2,''Mina''),(3,''Noor'');
INSERT INTO order_demo VALUES (10,1,''PAID''),(11,1,''VOID''),(12,2,''VOID'');

SELECT c.id, c.name, o.id AS paid_order_id
FROM customer_demo AS c
LEFT JOIN order_demo AS o
  ON o.customer_id = c.id AND o.status = ''PAID''
ORDER BY c.id, o.id;
```

## Why the example works
The filter for paid orders belongs in ON when all customers must remain in the result. Customers with no paid order receive NULL in the order columns. Moving `o.status=''PAID''` to WHERE rejects those rows because the predicate becomes UNKNOWN for the NULL-extended row.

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
',
    x.status='DRAFT', x.review_status='DRAFT'
WHERE l.slug='sql' AND t.slug='joins-set-operations-and-relationships' AND x.slug='joins-set-operations-and-relationships-reference' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='MySQL 8.4 Reference Manual — JOIN Clause', s.source_url='https://dev.mysql.com/doc/refman/8.4/en/join.html', s.source_section_hint='15.2.13.2 JOIN Clause; INNER/CROSS/LEFT/RIGHT/NATURAL joins, ON and USING',
    s.source_version='MySQL 8.4', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='REFERENCE' AND s.content_id=(SELECT id FROM language_reference_articles WHERE language_id=(SELECT id FROM languages WHERE slug='sql') AND slug='joins-set-operations-and-relationships-reference')
  AND s.source_url='https://dev.mysql.com/doc/refman/8.4/en/';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Joins, set operations and relationships — MySQL 8.4 tutorial',
    x.content_markdown='# Practical lab: Joins, set operations and relationships in MySQL 8.4

## Measurable outcome
Predict join cardinality, preserve unmatched records correctly and select the intended set operator.

## Prerequisites
Primary/foreign keys, NULL semantics and SELECT filtering.

## Lab SQL
```sql
CREATE TEMPORARY TABLE customer_demo (id INT PRIMARY KEY, name VARCHAR(40));
CREATE TEMPORARY TABLE order_demo (id INT PRIMARY KEY, customer_id INT, status VARCHAR(12));
INSERT INTO customer_demo VALUES (1,''Ari''),(2,''Mina''),(3,''Noor'');
INSERT INTO order_demo VALUES (10,1,''PAID''),(11,1,''VOID''),(12,2,''VOID'');

SELECT c.id, c.name, o.id AS paid_order_id
FROM customer_demo AS c
LEFT JOIN order_demo AS o
  ON o.customer_id = c.id AND o.status = ''PAID''
ORDER BY c.id, o.id;
```

## Guided procedure
1. Run the setup and LEFT JOIN query.
2. Move `o.status = ''PAID''` into WHERE and compare the customer rows returned.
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
',
    x.status='DRAFT', x.review_status='DRAFT'
WHERE l.slug='sql' AND t.slug='joins-set-operations-and-relationships' AND x.slug='joins-set-operations-and-relationships-practical-lab' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='MySQL 8.4 Reference Manual — JOIN Clause', s.source_url='https://dev.mysql.com/doc/refman/8.4/en/join.html', s.source_section_hint='15.2.13.2 JOIN Clause; INNER/CROSS/LEFT/RIGHT/NATURAL joins, ON and USING',
    s.source_version='MySQL 8.4', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='TUTORIAL' AND s.content_id=(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug='sql') AND slug='joins-set-operations-and-relationships-practical-lab')
  AND s.source_url='https://dev.mysql.com/doc/refman/8.4/en/';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Joins, set operations and relationships — MySQL 8.4 interview',
    x.question_text='Why can moving a filter from the ON clause to WHERE change a LEFT JOIN result?',
    x.short_answer='A LEFT JOIN preserves unmatched left rows by adding NULLs for right-side columns. A right-side filter in WHERE runs after that NULL extension and may reject the unmatched rows. Keeping an optional-side matching condition in ON preserves those rows.',
    x.detailed_answer='The ON predicate defines which right-side rows match a left row. For a left row with no match, the database emits one row with NULL right-side columns. A WHERE predicate that requires a right-side value to be true removes that row. Cardinality must also be understood: joining to multiple matches yields multiple output rows, which can inflate aggregates unless the query groups or pre-aggregates at the correct grain.

## SQL to reason about
```sql
CREATE TEMPORARY TABLE customer_demo (id INT PRIMARY KEY, name VARCHAR(40));
CREATE TEMPORARY TABLE order_demo (id INT PRIMARY KEY, customer_id INT, status VARCHAR(12));
INSERT INTO customer_demo VALUES (1,''Ari''),(2,''Mina''),(3,''Noor'');
INSERT INTO order_demo VALUES (10,1,''PAID''),(11,1,''VOID''),(12,2,''VOID'');

SELECT c.id, c.name, o.id AS paid_order_id
FROM customer_demo AS c
LEFT JOIN order_demo AS o
  ON o.customer_id = c.id AND o.status = ''PAID''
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

Source edition: MySQL 8.4 Reference Manual; MySQL 8.4.13 documentation snapshot; SQL behavior labelled as MySQL-specific where required. Sources opened and mapped: 2026-11-15. Source mapping is not independent editorial approval. SQL examples have not been executed in this environment.',
    x.code_example='```sql
CREATE TEMPORARY TABLE customer_demo (id INT PRIMARY KEY, name VARCHAR(40));
CREATE TEMPORARY TABLE order_demo (id INT PRIMARY KEY, customer_id INT, status VARCHAR(12));
INSERT INTO customer_demo VALUES (1,''Ari''),(2,''Mina''),(3,''Noor'');
INSERT INTO order_demo VALUES (10,1,''PAID''),(11,1,''VOID''),(12,2,''VOID'');

SELECT c.id, c.name, o.id AS paid_order_id
FROM customer_demo AS c
LEFT JOIN order_demo AS o
  ON o.customer_id = c.id AND o.status = ''PAID''
ORDER BY c.id, o.id;
```',
    x.follow_up_questions='1. When should UNION ALL be preferred?
2. What is a many-to-many join?
3. How can joins inflate aggregate totals?
4. Does a foreign key imply uniqueness on the referencing column?',
    x.status='DRAFT', x.review_status='DRAFT'
WHERE l.slug='sql' AND t.slug='joins-set-operations-and-relationships' AND x.slug='joins-set-operations-and-relationships-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='MySQL 8.4 Reference Manual — JOIN Clause', s.source_url='https://dev.mysql.com/doc/refman/8.4/en/join.html', s.source_section_hint='15.2.13.2 JOIN Clause; INNER/CROSS/LEFT/RIGHT/NATURAL joins, ON and USING',
    s.source_version='MySQL 8.4', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='INTERVIEW' AND s.content_id=(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug='sql') AND slug='joins-set-operations-and-relationships-interview')
  AND s.source_url='https://dev.mysql.com/doc/refman/8.4/en/';

UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Aggregate functions, GROUP BY and HAVING — MySQL 8.4 reference',
    x.content_markdown='# Aggregate functions, GROUP BY and HAVING — MySQL 8.4 reference

## Core contract
Aggregate functions reduce sets of rows to summary values. GROUP BY partitions input rows into groups; HAVING filters groups after aggregation, while WHERE filters source rows before grouping. COUNT(*) counts rows; COUNT(expression) excludes rows where the expression is NULL. Under MySQL ONLY_FULL_GROUP_BY, nonaggregated selected expressions must be grouped or functionally dependent on grouped columns.

## Worked MySQL 8.4 example
```sql
CREATE TEMPORARY TABLE sales_demo (id INT PRIMARY KEY, region VARCHAR(16), amount DECIMAL(10,2), refunded_at DATETIME NULL);
INSERT INTO sales_demo VALUES
  (1,''NORTH'',100.00,NULL),(2,''NORTH'',50.00,NULL),
  (3,''SOUTH'',75.00,NULL),(4,''SOUTH'',20.00,''2026-01-01 00:00:00'');

SELECT region, COUNT(*) AS row_count, COUNT(refunded_at) AS refunded_count,
       SUM(amount) AS gross_amount
FROM sales_demo
WHERE amount > 0
GROUP BY region
HAVING SUM(amount) >= 100
ORDER BY region;
```

## Why the example works
WHERE reduces the input rows before grouping; COUNT(refunded_at) counts only non-NULL refund timestamps; HAVING evaluates the aggregate per region. The ORDER BY makes the presentation stable.

## Engineering implications
An aggregate query must declare its grouping grain. Joining facts to a one-to-many dimension can duplicate facts before aggregation. NULL handling differs by aggregate; SUM over no non-NULL values can return NULL. Financial totals require appropriate DECIMAL scale and rounding policy.

## Verification questions
- Which schema/query invariant is being enforced?
- Which behavior is MySQL-specific?
- What concurrency or NULL case could invalidate a naive interpretation?

## Dialect and safety boundary
An aggregate query must declare its grouping grain. Joining facts to a one-to-many dimension can duplicate facts before aggregation. NULL handling differs by aggregate; SUM over no non-NULL values can return NULL. Financial totals require appropriate DECIMAL scale and rounding policy.

## Common mistakes
- Using HAVING as a substitute for row-level WHERE filters when no aggregate condition exists.
- Selecting arbitrary nonaggregated columns while relying on permissive SQL modes.
- Assuming COUNT(column) counts NULL values.

## Verification gates
Status: DRAFT
- Publication: NOT_PUBLISHED
- Independent editorial review: PENDING_INDEPENDENT_REVIEW
- MySQL trusted-runner execution: PENDING_TRUSTED_RUNNER
- Live MySQL 8.4/Flyway migration rehearsal: PENDING_MYSQL_FLYWAY

## Source sections checked
- [MySQL 8.4 Reference Manual — Aggregate Function Descriptions](https://dev.mysql.com/doc/refman/8.4/en/aggregate-functions.html) — 14.19.1 Aggregate Function Descriptions; NULL handling and aggregate/window usage.
- [MySQL 8.4 Reference Manual — MySQL Handling of GROUP BY](https://dev.mysql.com/doc/refman/8.4/en/group-by-handling.html) — 14.19.3 MySQL Handling of GROUP BY; ONLY_FULL_GROUP_BY and functional dependence.
- [MySQL 8.4 Reference Manual — GROUP BY Modifiers](https://dev.mysql.com/doc/refman/8.4/en/group-by-modifiers.html) — 14.19.2 GROUP BY Modifiers; WITH ROLLUP and GROUPING().

Source edition: MySQL 8.4 Reference Manual; MySQL 8.4.13 documentation snapshot; SQL behavior labelled as MySQL-specific where required. Sources opened and mapped: 2026-11-15. Source mapping is not independent editorial approval. SQL examples have not been executed in this environment.
',
    x.status='DRAFT', x.review_status='DRAFT'
WHERE l.slug='sql' AND t.slug='aggregate-functions-group-by-and-having' AND x.slug='aggregate-functions-group-by-and-having-reference' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='MySQL 8.4 Reference Manual — Aggregate Function Descriptions', s.source_url='https://dev.mysql.com/doc/refman/8.4/en/aggregate-functions.html', s.source_section_hint='14.19.1 Aggregate Function Descriptions; NULL handling and aggregate/window usage',
    s.source_version='MySQL 8.4', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='REFERENCE' AND s.content_id=(SELECT id FROM language_reference_articles WHERE language_id=(SELECT id FROM languages WHERE slug='sql') AND slug='aggregate-functions-group-by-and-having-reference')
  AND s.source_url='https://dev.mysql.com/doc/refman/8.4/en/';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Aggregate functions, GROUP BY and HAVING — MySQL 8.4 tutorial',
    x.content_markdown='# Practical lab: Aggregate functions, GROUP BY and HAVING in MySQL 8.4

## Measurable outcome
Build aggregate queries with a clear grouping grain and correct NULL/filter semantics.

## Prerequisites
SELECT, WHERE, joins, NULL and numeric types.

## Lab SQL
```sql
CREATE TEMPORARY TABLE sales_demo (id INT PRIMARY KEY, region VARCHAR(16), amount DECIMAL(10,2), refunded_at DATETIME NULL);
INSERT INTO sales_demo VALUES
  (1,''NORTH'',100.00,NULL),(2,''NORTH'',50.00,NULL),
  (3,''SOUTH'',75.00,NULL),(4,''SOUTH'',20.00,''2026-01-01 00:00:00'');

SELECT region, COUNT(*) AS row_count, COUNT(refunded_at) AS refunded_count,
       SUM(amount) AS gross_amount
FROM sales_demo
WHERE amount > 0
GROUP BY region
HAVING SUM(amount) >= 100
ORDER BY region;
```

## Guided procedure
1. Run the sales example with ONLY_FULL_GROUP_BY enabled.
2. Compare COUNT(*) with COUNT(refunded_at).
3. Move the amount predicate to HAVING and explain the changed stage.
4. Join the sales rows to a multi-match table and detect duplicated fact amounts.
5. Test the empty-input case for COUNT and SUM.

## Challenge
Create a monthly revenue summary by tenant and currency. Exclude cancelled orders before grouping, compute paid and refunded counts, apply a revenue threshold with HAVING, and define how NULL amounts and currency rounding are handled.

## Evidence to capture
Record server version, SQL mode, storage engine, schema setup, exact statements, rows affected, result sets, warnings, errors and transaction cleanup. Use a disposable MySQL 8.4 schema; do not experiment with destructive statements on production data.

## Dialect and safety boundary
An aggregate query must declare its grouping grain. Joining facts to a one-to-many dimension can duplicate facts before aggregation. NULL handling differs by aggregate; SUM over no non-NULL values can return NULL. Financial totals require appropriate DECIMAL scale and rounding policy.

## Common mistakes
- Using HAVING as a substitute for row-level WHERE filters when no aggregate condition exists.
- Selecting arbitrary nonaggregated columns while relying on permissive SQL modes.
- Assuming COUNT(column) counts NULL values.

## Verification gates
Status: DRAFT
- Publication: NOT_PUBLISHED
- Independent editorial review: PENDING_INDEPENDENT_REVIEW
- MySQL trusted-runner execution: PENDING_TRUSTED_RUNNER
- Live MySQL 8.4/Flyway migration rehearsal: PENDING_MYSQL_FLYWAY

## Source sections checked
- [MySQL 8.4 Reference Manual — Aggregate Function Descriptions](https://dev.mysql.com/doc/refman/8.4/en/aggregate-functions.html) — 14.19.1 Aggregate Function Descriptions; NULL handling and aggregate/window usage.
- [MySQL 8.4 Reference Manual — MySQL Handling of GROUP BY](https://dev.mysql.com/doc/refman/8.4/en/group-by-handling.html) — 14.19.3 MySQL Handling of GROUP BY; ONLY_FULL_GROUP_BY and functional dependence.
- [MySQL 8.4 Reference Manual — GROUP BY Modifiers](https://dev.mysql.com/doc/refman/8.4/en/group-by-modifiers.html) — 14.19.2 GROUP BY Modifiers; WITH ROLLUP and GROUPING().

Source edition: MySQL 8.4 Reference Manual; MySQL 8.4.13 documentation snapshot; SQL behavior labelled as MySQL-specific where required. Sources opened and mapped: 2026-11-15. Source mapping is not independent editorial approval. SQL examples have not been executed in this environment.
',
    x.status='DRAFT', x.review_status='DRAFT'
WHERE l.slug='sql' AND t.slug='aggregate-functions-group-by-and-having' AND x.slug='aggregate-functions-group-by-and-having-practical-lab' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='MySQL 8.4 Reference Manual — Aggregate Function Descriptions', s.source_url='https://dev.mysql.com/doc/refman/8.4/en/aggregate-functions.html', s.source_section_hint='14.19.1 Aggregate Function Descriptions; NULL handling and aggregate/window usage',
    s.source_version='MySQL 8.4', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='TUTORIAL' AND s.content_id=(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug='sql') AND slug='aggregate-functions-group-by-and-having-practical-lab')
  AND s.source_url='https://dev.mysql.com/doc/refman/8.4/en/';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Aggregate functions, GROUP BY and HAVING — MySQL 8.4 interview',
    x.question_text='What is the difference between WHERE and HAVING, and how do COUNT(*) and COUNT(column) differ?',
    x.short_answer='WHERE filters rows before grouping; HAVING filters groups after aggregate calculations. COUNT(*) counts input rows, while COUNT(expression) counts rows where that expression is not NULL.',
    x.detailed_answer='Aggregation is correct only when the input rows have the intended grain. A join can duplicate facts and inflate SUM/COUNT. WHERE belongs to row-level filtering; HAVING belongs to aggregate conditions. MySQL SQL mode ONLY_FULL_GROUP_BY rejects ambiguous nonaggregated selected values unless grouping or functional dependency makes them deterministic.

## SQL to reason about
```sql
CREATE TEMPORARY TABLE sales_demo (id INT PRIMARY KEY, region VARCHAR(16), amount DECIMAL(10,2), refunded_at DATETIME NULL);
INSERT INTO sales_demo VALUES
  (1,''NORTH'',100.00,NULL),(2,''NORTH'',50.00,NULL),
  (3,''SOUTH'',75.00,NULL),(4,''SOUTH'',20.00,''2026-01-01 00:00:00'');

SELECT region, COUNT(*) AS row_count, COUNT(refunded_at) AS refunded_count,
       SUM(amount) AS gross_amount
FROM sales_demo
WHERE amount > 0
GROUP BY region
HAVING SUM(amount) >= 100
ORDER BY region;
```

## Follow-up questions
1. What does ONLY_FULL_GROUP_BY protect against?
2. How does COUNT(DISTINCT value) behave?
3. Why can a many-to-many join inflate sums?
4. What does SUM return when no non-NULL values exist?

## Evaluation rubric
A strong answer names the MySQL 8.4 dialect/version, explains the logical behavior, identifies a concrete failure/concurrency/NULL boundary, and proposes a test that distinguishes a correct design from an unsafe one.

## Dialect and safety boundary
An aggregate query must declare its grouping grain. Joining facts to a one-to-many dimension can duplicate facts before aggregation. NULL handling differs by aggregate; SUM over no non-NULL values can return NULL. Financial totals require appropriate DECIMAL scale and rounding policy.

## Common mistakes
- Using HAVING as a substitute for row-level WHERE filters when no aggregate condition exists.
- Selecting arbitrary nonaggregated columns while relying on permissive SQL modes.
- Assuming COUNT(column) counts NULL values.

## Verification gates
Status: DRAFT
- Publication: NOT_PUBLISHED
- Independent editorial review: PENDING_INDEPENDENT_REVIEW
- MySQL trusted-runner execution: PENDING_TRUSTED_RUNNER
- Live MySQL 8.4/Flyway migration rehearsal: PENDING_MYSQL_FLYWAY

## Source sections checked
- [MySQL 8.4 Reference Manual — Aggregate Function Descriptions](https://dev.mysql.com/doc/refman/8.4/en/aggregate-functions.html) — 14.19.1 Aggregate Function Descriptions; NULL handling and aggregate/window usage.
- [MySQL 8.4 Reference Manual — MySQL Handling of GROUP BY](https://dev.mysql.com/doc/refman/8.4/en/group-by-handling.html) — 14.19.3 MySQL Handling of GROUP BY; ONLY_FULL_GROUP_BY and functional dependence.
- [MySQL 8.4 Reference Manual — GROUP BY Modifiers](https://dev.mysql.com/doc/refman/8.4/en/group-by-modifiers.html) — 14.19.2 GROUP BY Modifiers; WITH ROLLUP and GROUPING().

Source edition: MySQL 8.4 Reference Manual; MySQL 8.4.13 documentation snapshot; SQL behavior labelled as MySQL-specific where required. Sources opened and mapped: 2026-11-15. Source mapping is not independent editorial approval. SQL examples have not been executed in this environment.',
    x.code_example='```sql
CREATE TEMPORARY TABLE sales_demo (id INT PRIMARY KEY, region VARCHAR(16), amount DECIMAL(10,2), refunded_at DATETIME NULL);
INSERT INTO sales_demo VALUES
  (1,''NORTH'',100.00,NULL),(2,''NORTH'',50.00,NULL),
  (3,''SOUTH'',75.00,NULL),(4,''SOUTH'',20.00,''2026-01-01 00:00:00'');

SELECT region, COUNT(*) AS row_count, COUNT(refunded_at) AS refunded_count,
       SUM(amount) AS gross_amount
FROM sales_demo
WHERE amount > 0
GROUP BY region
HAVING SUM(amount) >= 100
ORDER BY region;
```',
    x.follow_up_questions='1. What does ONLY_FULL_GROUP_BY protect against?
2. How does COUNT(DISTINCT value) behave?
3. Why can a many-to-many join inflate sums?
4. What does SUM return when no non-NULL values exist?',
    x.status='DRAFT', x.review_status='DRAFT'
WHERE l.slug='sql' AND t.slug='aggregate-functions-group-by-and-having' AND x.slug='aggregate-functions-group-by-and-having-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='MySQL 8.4 Reference Manual — Aggregate Function Descriptions', s.source_url='https://dev.mysql.com/doc/refman/8.4/en/aggregate-functions.html', s.source_section_hint='14.19.1 Aggregate Function Descriptions; NULL handling and aggregate/window usage',
    s.source_version='MySQL 8.4', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='INTERVIEW' AND s.content_id=(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug='sql') AND slug='aggregate-functions-group-by-and-having-interview')
  AND s.source_url='https://dev.mysql.com/doc/refman/8.4/en/';

UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Subqueries, CTEs and recursive queries — MySQL 8.4 reference',
    x.content_markdown='# Subqueries, CTEs and recursive queries — MySQL 8.4 reference

## Core contract
A subquery is a query nested in another SQL expression or table expression. Scalar subqueries return one column and at most one row; EXISTS tests whether a qualifying row exists; correlated subqueries refer to an outer query row. A common table expression (CTE) names a query expression for one statement. A recursive CTE uses an anchor member and recursive member and must have a termination condition.

## Worked MySQL 8.4 example
```sql
CREATE TEMPORARY TABLE employee_demo (id INT PRIMARY KEY, manager_id INT NULL, name VARCHAR(30));
INSERT INTO employee_demo VALUES (1,NULL,''Ari''),(2,1,''Mina''),(3,1,''Noor''),(4,2,''Zed'');

WITH RECURSIVE org AS (
  SELECT id, manager_id, name, 0 AS depth FROM employee_demo WHERE id = 1
  UNION ALL
  SELECT e.id, e.manager_id, e.name, o.depth + 1
  FROM employee_demo AS e JOIN org AS o ON e.manager_id = o.id
  WHERE o.depth < 20
)
SELECT id, manager_id, name, depth FROM org ORDER BY depth, id;
```

## Why the example works
The anchor selects the root employee. Each recursive step finds direct reports of rows already in the CTE and increases depth. The depth predicate is a safety bound; it is not a substitute for validating cycles or choosing a correct graph model.

## Engineering implications
Recursive queries need termination and resource bounds. Cycles can cause repeated traversal until a configured recursion limit or an explicit cycle-prevention rule stops them. CTE materialization/merging and subquery optimization are optimizer decisions; do not infer execution cost solely from SQL shape.

## Verification questions
- Which schema/query invariant is being enforced?
- Which behavior is MySQL-specific?
- What concurrency or NULL case could invalidate a naive interpretation?

## Dialect and safety boundary
Recursive queries need termination and resource bounds. Cycles can cause repeated traversal until a configured recursion limit or an explicit cycle-prevention rule stops them. CTE materialization/merging and subquery optimization are optimizer decisions; do not infer execution cost solely from SQL shape.

## Common mistakes
- Assuming every scalar subquery will return one row without enforcing uniqueness.
- Writing recursion without a termination condition or cycle strategy.
- Assuming a CTE is always materialized as a temporary table.

## Verification gates
Status: DRAFT
- Publication: NOT_PUBLISHED
- Independent editorial review: PENDING_INDEPENDENT_REVIEW
- MySQL trusted-runner execution: PENDING_TRUSTED_RUNNER
- Live MySQL 8.4/Flyway migration rehearsal: PENDING_MYSQL_FLYWAY

## Source sections checked
- [MySQL 8.4 Reference Manual — Subqueries](https://dev.mysql.com/doc/refman/8.4/en/subqueries.html) — 15.2.15 Subqueries; scalar, row, table and correlated subqueries.
- [MySQL 8.4 Reference Manual — WITH (Common Table Expressions)](https://dev.mysql.com/doc/refman/8.4/en/with.html) — 15.2.20 WITH; Common Table Expressions; Recursive Common Table Expressions; recursion limits.

Source edition: MySQL 8.4 Reference Manual; MySQL 8.4.13 documentation snapshot; SQL behavior labelled as MySQL-specific where required. Sources opened and mapped: 2026-11-15. Source mapping is not independent editorial approval. SQL examples have not been executed in this environment.
',
    x.status='DRAFT', x.review_status='DRAFT'
WHERE l.slug='sql' AND t.slug='subqueries-ctes-and-recursive-queries' AND x.slug='subqueries-ctes-and-recursive-queries-reference' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='MySQL 8.4 Reference Manual — Subqueries', s.source_url='https://dev.mysql.com/doc/refman/8.4/en/subqueries.html', s.source_section_hint='15.2.15 Subqueries; scalar, row, table and correlated subqueries',
    s.source_version='MySQL 8.4', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='REFERENCE' AND s.content_id=(SELECT id FROM language_reference_articles WHERE language_id=(SELECT id FROM languages WHERE slug='sql') AND slug='subqueries-ctes-and-recursive-queries-reference')
  AND s.source_url='https://dev.mysql.com/doc/refman/8.4/en/';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Subqueries, CTEs and recursive queries — MySQL 8.4 tutorial',
    x.content_markdown='# Practical lab: Subqueries, CTEs and recursive queries in MySQL 8.4

## Measurable outcome
Choose between scalar, EXISTS, correlated and CTE forms and write bounded recursive traversal.

## Prerequisites
Joins, set operations, primary keys and hierarchical data.

## Lab SQL
```sql
CREATE TEMPORARY TABLE employee_demo (id INT PRIMARY KEY, manager_id INT NULL, name VARCHAR(30));
INSERT INTO employee_demo VALUES (1,NULL,''Ari''),(2,1,''Mina''),(3,1,''Noor''),(4,2,''Zed'');

WITH RECURSIVE org AS (
  SELECT id, manager_id, name, 0 AS depth FROM employee_demo WHERE id = 1
  UNION ALL
  SELECT e.id, e.manager_id, e.name, o.depth + 1
  FROM employee_demo AS e JOIN org AS o ON e.manager_id = o.id
  WHERE o.depth < 20
)
SELECT id, manager_id, name, depth FROM org ORDER BY depth, id;
```

## Guided procedure
1. Run the recursive CTE with the supplied sample hierarchy.
2. Add a second root and change the anchor selection.
3. Insert a cycle in a disposable test table and explain the recursion bound and duplicate risk.
4. Compare EXISTS with an equivalent join for existence-only filtering.
5. Use EXPLAIN to inspect the chosen plan rather than assuming CTE materialization.

## Challenge
Represent a category tree and return all descendants of one category with a depth column and explicit recursion bound. Define how the application prevents cycles and how it handles a category deleted during traversal.

## Evidence to capture
Record server version, SQL mode, storage engine, schema setup, exact statements, rows affected, result sets, warnings, errors and transaction cleanup. Use a disposable MySQL 8.4 schema; do not experiment with destructive statements on production data.

## Dialect and safety boundary
Recursive queries need termination and resource bounds. Cycles can cause repeated traversal until a configured recursion limit or an explicit cycle-prevention rule stops them. CTE materialization/merging and subquery optimization are optimizer decisions; do not infer execution cost solely from SQL shape.

## Common mistakes
- Assuming every scalar subquery will return one row without enforcing uniqueness.
- Writing recursion without a termination condition or cycle strategy.
- Assuming a CTE is always materialized as a temporary table.

## Verification gates
Status: DRAFT
- Publication: NOT_PUBLISHED
- Independent editorial review: PENDING_INDEPENDENT_REVIEW
- MySQL trusted-runner execution: PENDING_TRUSTED_RUNNER
- Live MySQL 8.4/Flyway migration rehearsal: PENDING_MYSQL_FLYWAY

## Source sections checked
- [MySQL 8.4 Reference Manual — Subqueries](https://dev.mysql.com/doc/refman/8.4/en/subqueries.html) — 15.2.15 Subqueries; scalar, row, table and correlated subqueries.
- [MySQL 8.4 Reference Manual — WITH (Common Table Expressions)](https://dev.mysql.com/doc/refman/8.4/en/with.html) — 15.2.20 WITH; Common Table Expressions; Recursive Common Table Expressions; recursion limits.

Source edition: MySQL 8.4 Reference Manual; MySQL 8.4.13 documentation snapshot; SQL behavior labelled as MySQL-specific where required. Sources opened and mapped: 2026-11-15. Source mapping is not independent editorial approval. SQL examples have not been executed in this environment.
',
    x.status='DRAFT', x.review_status='DRAFT'
WHERE l.slug='sql' AND t.slug='subqueries-ctes-and-recursive-queries' AND x.slug='subqueries-ctes-and-recursive-queries-practical-lab' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='MySQL 8.4 Reference Manual — Subqueries', s.source_url='https://dev.mysql.com/doc/refman/8.4/en/subqueries.html', s.source_section_hint='15.2.15 Subqueries; scalar, row, table and correlated subqueries',
    s.source_version='MySQL 8.4', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='TUTORIAL' AND s.content_id=(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug='sql') AND slug='subqueries-ctes-and-recursive-queries-practical-lab')
  AND s.source_url='https://dev.mysql.com/doc/refman/8.4/en/';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Subqueries, CTEs and recursive queries — MySQL 8.4 interview',
    x.question_text='What are the anchor and recursive members of a recursive CTE, and why is termination essential?',
    x.short_answer='The anchor member seeds the initial rows. The recursive member derives the next rows from the current CTE result. A stopping predicate or engine recursion limit is essential to prevent unbounded expansion, especially when graph data can contain cycles.',
    x.detailed_answer='CTEs name query expressions and can improve readability. Recursive CTE evaluation repeatedly combines an anchor result with rows produced from the previous iteration according to the engine’s recursion rules. A correct hierarchy query needs stable keys, a deliberate traversal direction, termination bounds and a cycle policy. The optimizer may merge or materialize CTEs depending on the query and server version.

## SQL to reason about
```sql
CREATE TEMPORARY TABLE employee_demo (id INT PRIMARY KEY, manager_id INT NULL, name VARCHAR(30));
INSERT INTO employee_demo VALUES (1,NULL,''Ari''),(2,1,''Mina''),(3,1,''Noor''),(4,2,''Zed'');

WITH RECURSIVE org AS (
  SELECT id, manager_id, name, 0 AS depth FROM employee_demo WHERE id = 1
  UNION ALL
  SELECT e.id, e.manager_id, e.name, o.depth + 1
  FROM employee_demo AS e JOIN org AS o ON e.manager_id = o.id
  WHERE o.depth < 20
)
SELECT id, manager_id, name, depth FROM org ORDER BY depth, id;
```

## Follow-up questions
1. When is EXISTS clearer than a JOIN?
2. What happens when a scalar subquery returns multiple rows?
3. How do cycles affect recursive traversal?
4. Does WITH guarantee materialization?

## Evaluation rubric
A strong answer names the MySQL 8.4 dialect/version, explains the logical behavior, identifies a concrete failure/concurrency/NULL boundary, and proposes a test that distinguishes a correct design from an unsafe one.

## Dialect and safety boundary
Recursive queries need termination and resource bounds. Cycles can cause repeated traversal until a configured recursion limit or an explicit cycle-prevention rule stops them. CTE materialization/merging and subquery optimization are optimizer decisions; do not infer execution cost solely from SQL shape.

## Common mistakes
- Assuming every scalar subquery will return one row without enforcing uniqueness.
- Writing recursion without a termination condition or cycle strategy.
- Assuming a CTE is always materialized as a temporary table.

## Verification gates
Status: DRAFT
- Publication: NOT_PUBLISHED
- Independent editorial review: PENDING_INDEPENDENT_REVIEW
- MySQL trusted-runner execution: PENDING_TRUSTED_RUNNER
- Live MySQL 8.4/Flyway migration rehearsal: PENDING_MYSQL_FLYWAY

## Source sections checked
- [MySQL 8.4 Reference Manual — Subqueries](https://dev.mysql.com/doc/refman/8.4/en/subqueries.html) — 15.2.15 Subqueries; scalar, row, table and correlated subqueries.
- [MySQL 8.4 Reference Manual — WITH (Common Table Expressions)](https://dev.mysql.com/doc/refman/8.4/en/with.html) — 15.2.20 WITH; Common Table Expressions; Recursive Common Table Expressions; recursion limits.

Source edition: MySQL 8.4 Reference Manual; MySQL 8.4.13 documentation snapshot; SQL behavior labelled as MySQL-specific where required. Sources opened and mapped: 2026-11-15. Source mapping is not independent editorial approval. SQL examples have not been executed in this environment.',
    x.code_example='```sql
CREATE TEMPORARY TABLE employee_demo (id INT PRIMARY KEY, manager_id INT NULL, name VARCHAR(30));
INSERT INTO employee_demo VALUES (1,NULL,''Ari''),(2,1,''Mina''),(3,1,''Noor''),(4,2,''Zed'');

WITH RECURSIVE org AS (
  SELECT id, manager_id, name, 0 AS depth FROM employee_demo WHERE id = 1
  UNION ALL
  SELECT e.id, e.manager_id, e.name, o.depth + 1
  FROM employee_demo AS e JOIN org AS o ON e.manager_id = o.id
  WHERE o.depth < 20
)
SELECT id, manager_id, name, depth FROM org ORDER BY depth, id;
```',
    x.follow_up_questions='1. When is EXISTS clearer than a JOIN?
2. What happens when a scalar subquery returns multiple rows?
3. How do cycles affect recursive traversal?
4. Does WITH guarantee materialization?',
    x.status='DRAFT', x.review_status='DRAFT'
WHERE l.slug='sql' AND t.slug='subqueries-ctes-and-recursive-queries' AND x.slug='subqueries-ctes-and-recursive-queries-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='MySQL 8.4 Reference Manual — Subqueries', s.source_url='https://dev.mysql.com/doc/refman/8.4/en/subqueries.html', s.source_section_hint='15.2.15 Subqueries; scalar, row, table and correlated subqueries',
    s.source_version='MySQL 8.4', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='INTERVIEW' AND s.content_id=(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug='sql') AND slug='subqueries-ctes-and-recursive-queries-interview')
  AND s.source_url='https://dev.mysql.com/doc/refman/8.4/en/';

UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='INSERT, UPDATE, DELETE and MERGE — MySQL 8.4 reference',
    x.content_markdown='# INSERT, UPDATE, DELETE and MERGE — MySQL 8.4 reference

## Core contract
INSERT creates rows, UPDATE changes existing rows and DELETE removes rows. MySQL 8.4 does not provide a general MERGE statement. `INSERT ... ON DUPLICATE KEY UPDATE` is a MySQL upsert extension; `REPLACE` has delete-then-insert semantics and is not a portable synonym for MERGE. Use transactions and explicit predicates for multi-step changes.

## Worked MySQL 8.4 example
```sql
CREATE TEMPORARY TABLE daily_total_demo (day_key DATE PRIMARY KEY, amount DECIMAL(12,2) NOT NULL);

INSERT INTO daily_total_demo (day_key, amount)
VALUES (''2026-11-15'', 12.50) AS incoming
ON DUPLICATE KEY UPDATE amount = daily_total_demo.amount + incoming.amount;

UPDATE daily_total_demo SET amount = amount + 1.00 WHERE day_key = ''2026-11-15'';
DELETE FROM daily_total_demo WHERE day_key < ''2026-01-01'';
SELECT day_key, amount FROM daily_total_demo ORDER BY day_key;
```

## Why the example works
The primary key determines the duplicate-key conflict. The incoming row alias is used by MySQL’s upsert syntax, then a bounded UPDATE and DELETE demonstrate separate row-changing operations.

## Engineering implications
Upsert behavior depends on the unique keys that conflict and can activate update triggers. REPLACE deletes conflicting rows before inserting a replacement, which can affect foreign keys, triggers and auto-increment values. Never issue an UPDATE or DELETE without a tested WHERE clause when a full-table change is not intended.

## Verification questions
- Which schema/query invariant is being enforced?
- Which behavior is MySQL-specific?
- What concurrency or NULL case could invalidate a naive interpretation?

## Dialect and safety boundary
Upsert behavior depends on the unique keys that conflict and can activate update triggers. REPLACE deletes conflicting rows before inserting a replacement, which can affect foreign keys, triggers and auto-increment values. Never issue an UPDATE or DELETE without a tested WHERE clause when a full-table change is not intended.

## Common mistakes
- Claiming MySQL supports a general MERGE statement.
- Treating REPLACE as a harmless update.
- Using deprecated `VALUES(column)` references in newer MySQL examples instead of a row alias where appropriate.
- Executing multi-step writes without a transaction or idempotency design.

## Verification gates
Status: DRAFT
- Publication: NOT_PUBLISHED
- Independent editorial review: PENDING_INDEPENDENT_REVIEW
- MySQL trusted-runner execution: PENDING_TRUSTED_RUNNER
- Live MySQL 8.4/Flyway migration rehearsal: PENDING_MYSQL_FLYWAY

## Source sections checked
- [MySQL 8.4 Reference Manual — INSERT Statement](https://dev.mysql.com/doc/refman/8.4/en/insert.html) — 15.2.7 INSERT Statement; 15.2.7.2 INSERT ... ON DUPLICATE KEY UPDATE Statement.
- [MySQL 8.4 Reference Manual — UPDATE Statement](https://dev.mysql.com/doc/refman/8.4/en/update.html) — 15.2.17 UPDATE Statement; single-table and multiple-table syntax.
- [MySQL 8.4 Reference Manual — DELETE Statement](https://dev.mysql.com/doc/refman/8.4/en/delete.html) — 15.2.2 DELETE Statement; single-table and multiple-table syntax.
- [MySQL 8.4 Reference Manual — REPLACE Statement](https://dev.mysql.com/doc/refman/8.4/en/replace.html) — 15.2.12 REPLACE Statement; MySQL extension with delete-then-insert behavior.

Source edition: MySQL 8.4 Reference Manual; MySQL 8.4.13 documentation snapshot; SQL behavior labelled as MySQL-specific where required. Sources opened and mapped: 2026-11-15. Source mapping is not independent editorial approval. SQL examples have not been executed in this environment.
',
    x.status='DRAFT', x.review_status='DRAFT'
WHERE l.slug='sql' AND t.slug='insert-update-delete-and-merge' AND x.slug='insert-update-delete-and-merge-reference' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='MySQL 8.4 Reference Manual — INSERT Statement', s.source_url='https://dev.mysql.com/doc/refman/8.4/en/insert.html', s.source_section_hint='15.2.7 INSERT Statement; 15.2.7.2 INSERT ... ON DUPLICATE KEY UPDATE Statement',
    s.source_version='MySQL 8.4', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='REFERENCE' AND s.content_id=(SELECT id FROM language_reference_articles WHERE language_id=(SELECT id FROM languages WHERE slug='sql') AND slug='insert-update-delete-and-merge-reference')
  AND s.source_url='https://dev.mysql.com/doc/refman/8.4/en/';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='INSERT, UPDATE, DELETE and MERGE — MySQL 8.4 tutorial',
    x.content_markdown='# Practical lab: INSERT, UPDATE, DELETE and MERGE in MySQL 8.4

## Measurable outcome
Select a safe MySQL 8.4 DML strategy and explain why its semantics are not generic MERGE semantics.

## Prerequisites
Keys, constraints, transactions and basic INSERT/UPDATE/DELETE syntax.

## Lab SQL
```sql
CREATE TEMPORARY TABLE daily_total_demo (day_key DATE PRIMARY KEY, amount DECIMAL(12,2) NOT NULL);

INSERT INTO daily_total_demo (day_key, amount)
VALUES (''2026-11-15'', 12.50) AS incoming
ON DUPLICATE KEY UPDATE amount = daily_total_demo.amount + incoming.amount;

UPDATE daily_total_demo SET amount = amount + 1.00 WHERE day_key = ''2026-11-15'';
DELETE FROM daily_total_demo WHERE day_key < ''2026-01-01'';
SELECT day_key, amount FROM daily_total_demo ORDER BY day_key;
```

## Guided procedure
1. Run the temporary-table example twice and observe the duplicate-key update.
2. Change the primary key and add a second unique key; inspect which conflict triggers the upsert.
3. Compare the documented REPLACE behavior with an UPDATE statement.
4. Run the DELETE in a transaction and verify rollback before committing.
5. Add a test for duplicate request delivery and define application idempotency.

## Challenge
Implement an idempotent daily usage upsert keyed by account and date. Define how concurrent requests, multiple unique constraints, audit triggers and transaction rollback affect the outcome.

## Evidence to capture
Record server version, SQL mode, storage engine, schema setup, exact statements, rows affected, result sets, warnings, errors and transaction cleanup. Use a disposable MySQL 8.4 schema; do not experiment with destructive statements on production data.

## Dialect and safety boundary
Upsert behavior depends on the unique keys that conflict and can activate update triggers. REPLACE deletes conflicting rows before inserting a replacement, which can affect foreign keys, triggers and auto-increment values. Never issue an UPDATE or DELETE without a tested WHERE clause when a full-table change is not intended.

## Common mistakes
- Claiming MySQL supports a general MERGE statement.
- Treating REPLACE as a harmless update.
- Using deprecated `VALUES(column)` references in newer MySQL examples instead of a row alias where appropriate.
- Executing multi-step writes without a transaction or idempotency design.

## Verification gates
Status: DRAFT
- Publication: NOT_PUBLISHED
- Independent editorial review: PENDING_INDEPENDENT_REVIEW
- MySQL trusted-runner execution: PENDING_TRUSTED_RUNNER
- Live MySQL 8.4/Flyway migration rehearsal: PENDING_MYSQL_FLYWAY

## Source sections checked
- [MySQL 8.4 Reference Manual — INSERT Statement](https://dev.mysql.com/doc/refman/8.4/en/insert.html) — 15.2.7 INSERT Statement; 15.2.7.2 INSERT ... ON DUPLICATE KEY UPDATE Statement.
- [MySQL 8.4 Reference Manual — UPDATE Statement](https://dev.mysql.com/doc/refman/8.4/en/update.html) — 15.2.17 UPDATE Statement; single-table and multiple-table syntax.
- [MySQL 8.4 Reference Manual — DELETE Statement](https://dev.mysql.com/doc/refman/8.4/en/delete.html) — 15.2.2 DELETE Statement; single-table and multiple-table syntax.
- [MySQL 8.4 Reference Manual — REPLACE Statement](https://dev.mysql.com/doc/refman/8.4/en/replace.html) — 15.2.12 REPLACE Statement; MySQL extension with delete-then-insert behavior.

Source edition: MySQL 8.4 Reference Manual; MySQL 8.4.13 documentation snapshot; SQL behavior labelled as MySQL-specific where required. Sources opened and mapped: 2026-11-15. Source mapping is not independent editorial approval. SQL examples have not been executed in this environment.
',
    x.status='DRAFT', x.review_status='DRAFT'
WHERE l.slug='sql' AND t.slug='insert-update-delete-and-merge' AND x.slug='insert-update-delete-and-merge-practical-lab' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='MySQL 8.4 Reference Manual — INSERT Statement', s.source_url='https://dev.mysql.com/doc/refman/8.4/en/insert.html', s.source_section_hint='15.2.7 INSERT Statement; 15.2.7.2 INSERT ... ON DUPLICATE KEY UPDATE Statement',
    s.source_version='MySQL 8.4', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='TUTORIAL' AND s.content_id=(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug='sql') AND slug='insert-update-delete-and-merge-practical-lab')
  AND s.source_url='https://dev.mysql.com/doc/refman/8.4/en/';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='INSERT, UPDATE, DELETE and MERGE — MySQL 8.4 interview',
    x.question_text='Does MySQL 8.4 support MERGE, and how is INSERT ... ON DUPLICATE KEY UPDATE different from REPLACE?',
    x.short_answer='MySQL 8.4 does not have a general MERGE statement. `INSERT ... ON DUPLICATE KEY UPDATE` inserts a row or updates the conflicting row; `REPLACE` deletes conflicting rows then inserts a new row, which can trigger different referential and trigger effects.',
    x.detailed_answer='The upsert path is driven by a primary or unique-key conflict. The update branch changes the existing row; its effect on columns and triggers must be designed deliberately. REPLACE is not an update alias: its delete-then-insert behavior can invoke delete/insert effects and interact with foreign keys. For safe service writes, use explicit transaction boundaries, bounded predicates, concurrency tests and idempotency keys.

## SQL to reason about
```sql
CREATE TEMPORARY TABLE daily_total_demo (day_key DATE PRIMARY KEY, amount DECIMAL(12,2) NOT NULL);

INSERT INTO daily_total_demo (day_key, amount)
VALUES (''2026-11-15'', 12.50) AS incoming
ON DUPLICATE KEY UPDATE amount = daily_total_demo.amount + incoming.amount;

UPDATE daily_total_demo SET amount = amount + 1.00 WHERE day_key = ''2026-11-15'';
DELETE FROM daily_total_demo WHERE day_key < ''2026-01-01'';
SELECT day_key, amount FROM daily_total_demo ORDER BY day_key;
```

## Follow-up questions
1. What unique key controls an upsert conflict?
2. Why can REPLACE break foreign-key expectations?
3. How do you make a write endpoint idempotent?
4. Why should destructive DML be tested with rollback first?

## Evaluation rubric
A strong answer names the MySQL 8.4 dialect/version, explains the logical behavior, identifies a concrete failure/concurrency/NULL boundary, and proposes a test that distinguishes a correct design from an unsafe one.

## Dialect and safety boundary
Upsert behavior depends on the unique keys that conflict and can activate update triggers. REPLACE deletes conflicting rows before inserting a replacement, which can affect foreign keys, triggers and auto-increment values. Never issue an UPDATE or DELETE without a tested WHERE clause when a full-table change is not intended.

## Common mistakes
- Claiming MySQL supports a general MERGE statement.
- Treating REPLACE as a harmless update.
- Using deprecated `VALUES(column)` references in newer MySQL examples instead of a row alias where appropriate.
- Executing multi-step writes without a transaction or idempotency design.

## Verification gates
Status: DRAFT
- Publication: NOT_PUBLISHED
- Independent editorial review: PENDING_INDEPENDENT_REVIEW
- MySQL trusted-runner execution: PENDING_TRUSTED_RUNNER
- Live MySQL 8.4/Flyway migration rehearsal: PENDING_MYSQL_FLYWAY

## Source sections checked
- [MySQL 8.4 Reference Manual — INSERT Statement](https://dev.mysql.com/doc/refman/8.4/en/insert.html) — 15.2.7 INSERT Statement; 15.2.7.2 INSERT ... ON DUPLICATE KEY UPDATE Statement.
- [MySQL 8.4 Reference Manual — UPDATE Statement](https://dev.mysql.com/doc/refman/8.4/en/update.html) — 15.2.17 UPDATE Statement; single-table and multiple-table syntax.
- [MySQL 8.4 Reference Manual — DELETE Statement](https://dev.mysql.com/doc/refman/8.4/en/delete.html) — 15.2.2 DELETE Statement; single-table and multiple-table syntax.
- [MySQL 8.4 Reference Manual — REPLACE Statement](https://dev.mysql.com/doc/refman/8.4/en/replace.html) — 15.2.12 REPLACE Statement; MySQL extension with delete-then-insert behavior.

Source edition: MySQL 8.4 Reference Manual; MySQL 8.4.13 documentation snapshot; SQL behavior labelled as MySQL-specific where required. Sources opened and mapped: 2026-11-15. Source mapping is not independent editorial approval. SQL examples have not been executed in this environment.',
    x.code_example='```sql
CREATE TEMPORARY TABLE daily_total_demo (day_key DATE PRIMARY KEY, amount DECIMAL(12,2) NOT NULL);

INSERT INTO daily_total_demo (day_key, amount)
VALUES (''2026-11-15'', 12.50) AS incoming
ON DUPLICATE KEY UPDATE amount = daily_total_demo.amount + incoming.amount;

UPDATE daily_total_demo SET amount = amount + 1.00 WHERE day_key = ''2026-11-15'';
DELETE FROM daily_total_demo WHERE day_key < ''2026-01-01'';
SELECT day_key, amount FROM daily_total_demo ORDER BY day_key;
```',
    x.follow_up_questions='1. What unique key controls an upsert conflict?
2. Why can REPLACE break foreign-key expectations?
3. How do you make a write endpoint idempotent?
4. Why should destructive DML be tested with rollback first?',
    x.status='DRAFT', x.review_status='DRAFT'
WHERE l.slug='sql' AND t.slug='insert-update-delete-and-merge' AND x.slug='insert-update-delete-and-merge-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='MySQL 8.4 Reference Manual — INSERT Statement', s.source_url='https://dev.mysql.com/doc/refman/8.4/en/insert.html', s.source_section_hint='15.2.7 INSERT Statement; 15.2.7.2 INSERT ... ON DUPLICATE KEY UPDATE Statement',
    s.source_version='MySQL 8.4', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='INTERVIEW' AND s.content_id=(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug='sql') AND slug='insert-update-delete-and-merge-interview')
  AND s.source_url='https://dev.mysql.com/doc/refman/8.4/en/';

UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Constraints, keys and data integrity — MySQL 8.4 reference',
    x.content_markdown='# Constraints, keys and data integrity — MySQL 8.4 reference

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

INSERT INTO customer_integrity_demo VALUES (1, ''ari@example.test'', 500.00);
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
',
    x.status='DRAFT', x.review_status='DRAFT'
WHERE l.slug='sql' AND t.slug='constraints-keys-and-data-integrity' AND x.slug='constraints-keys-and-data-integrity-reference' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='MySQL 8.4 Reference Manual — CREATE TABLE Statement', s.source_url='https://dev.mysql.com/doc/refman/8.4/en/create-table.html', s.source_section_hint='15.1.20 CREATE TABLE Statement; indexes, foreign keys and CHECK constraints',
    s.source_version='MySQL 8.4', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='REFERENCE' AND s.content_id=(SELECT id FROM language_reference_articles WHERE language_id=(SELECT id FROM languages WHERE slug='sql') AND slug='constraints-keys-and-data-integrity-reference')
  AND s.source_url='https://dev.mysql.com/doc/refman/8.4/en/';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Constraints, keys and data integrity — MySQL 8.4 tutorial',
    x.content_markdown='# Practical lab: Constraints, keys and data integrity in MySQL 8.4

## Measurable outcome
Place core data invariants in MySQL schema constraints and select referential actions deliberately.

## Prerequisites
Relational keys, CREATE TABLE and transaction basics.

## Lab SQL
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

INSERT INTO customer_integrity_demo VALUES (1, ''ari@example.test'', 500.00);
INSERT INTO invoice_integrity_demo VALUES (100, 1, 49.95);
SELECT c.email, i.invoice_id, i.total FROM customer_integrity_demo c
JOIN invoice_integrity_demo i ON i.customer_id = c.customer_id;
```

## Guided procedure
1. Select a disposable MySQL schema; the parent and child tables are regular InnoDB tables because MySQL TEMPORARY tables cannot define foreign keys.
2. Create both demo tables and insert valid customer and invoice rows.
3. Attempt a duplicate email, a negative total and an invoice for a missing customer.
4. Attempt to delete a customer with an invoice and inspect RESTRICT behavior.
5. Document the business policy behind each constraint and referential action.

## Challenge
Design order and order-item tables with tenant ownership, unique order numbers per tenant, nonnegative quantities/prices, required parent references and a deliberate deletion policy that preserves financial history.

## Evidence to capture
Record server version, SQL mode, storage engine, schema setup, exact statements, rows affected, result sets, warnings, errors and transaction cleanup. Use a disposable MySQL 8.4 schema; do not experiment with destructive statements on production data.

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
',
    x.status='DRAFT', x.review_status='DRAFT'
WHERE l.slug='sql' AND t.slug='constraints-keys-and-data-integrity' AND x.slug='constraints-keys-and-data-integrity-practical-lab' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='MySQL 8.4 Reference Manual — CREATE TABLE Statement', s.source_url='https://dev.mysql.com/doc/refman/8.4/en/create-table.html', s.source_section_hint='15.1.20 CREATE TABLE Statement; indexes, foreign keys and CHECK constraints',
    s.source_version='MySQL 8.4', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='TUTORIAL' AND s.content_id=(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug='sql') AND slug='constraints-keys-and-data-integrity-practical-lab')
  AND s.source_url='https://dev.mysql.com/doc/refman/8.4/en/';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Constraints, keys and data integrity — MySQL 8.4 interview',
    x.question_text='Why are database constraints required even when an application validates the same inputs?',
    x.short_answer='Application checks improve user feedback but can race or be bypassed by other writers. Constraints enforce invariants atomically at the database boundary. Primary/unique keys, foreign keys, NOT NULL and CHECK each protect different properties.',
    x.detailed_answer='A service can validate an email before insert, but concurrent requests can both pass the check; the unique constraint resolves the race. A foreign key prevents dangling child references, while CHECK protects row-local conditions and NOT NULL rejects missing values. Deletion actions must reflect retention and ownership rules, not convenience alone.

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

INSERT INTO customer_integrity_demo VALUES (1, ''ari@example.test'', 500.00);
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

Source edition: MySQL 8.4 Reference Manual; MySQL 8.4.13 documentation snapshot; SQL behavior labelled as MySQL-specific where required. Sources opened and mapped: 2026-11-15. Source mapping is not independent editorial approval. SQL examples have not been executed in this environment.',
    x.code_example='```sql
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

INSERT INTO customer_integrity_demo VALUES (1, ''ari@example.test'', 500.00);
INSERT INTO invoice_integrity_demo VALUES (100, 1, 49.95);
SELECT c.email, i.invoice_id, i.total FROM customer_integrity_demo c
JOIN invoice_integrity_demo i ON i.customer_id = c.customer_id;
```',
    x.follow_up_questions='1. Can a CHECK constraint replace NOT NULL?
2. What happens on a foreign-key violation?
3. When is ON DELETE CASCADE appropriate?
4. Why does a uniqueness check in application code have a race?',
    x.status='DRAFT', x.review_status='DRAFT'
WHERE l.slug='sql' AND t.slug='constraints-keys-and-data-integrity' AND x.slug='constraints-keys-and-data-integrity-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='MySQL 8.4 Reference Manual — CREATE TABLE Statement', s.source_url='https://dev.mysql.com/doc/refman/8.4/en/create-table.html', s.source_section_hint='15.1.20 CREATE TABLE Statement; indexes, foreign keys and CHECK constraints',
    s.source_version='MySQL 8.4', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='INTERVIEW' AND s.content_id=(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug='sql') AND slug='constraints-keys-and-data-integrity-interview')
  AND s.source_url='https://dev.mysql.com/doc/refman/8.4/en/';

UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Transactions, isolation and locking — MySQL 8.4 reference',
    x.content_markdown='# Transactions, isolation and locking — MySQL 8.4 reference

## Core contract
A transaction groups changes so they commit or roll back together. InnoDB provides transactional behavior and isolation levels with MVCC and locking. REPEATABLE READ is the default InnoDB isolation level in typical MySQL 8.4 configurations; exact reads and locks depend on statement type, index access and isolation. `SELECT ... FOR UPDATE` is a locking read used inside a transaction for rows to be updated.

## Worked MySQL 8.4 example
```sql
-- Run in a disposable schema so two sessions can test the same InnoDB row.
DROP TABLE IF EXISTS inventory_lock_demo;
CREATE TABLE inventory_lock_demo (
  sku VARCHAR(32) PRIMARY KEY,
  available INT NOT NULL CHECK (available >= 0)
) ENGINE=InnoDB;
INSERT INTO inventory_lock_demo VALUES (''SKU-001'', 1);

START TRANSACTION;
SELECT available FROM inventory_lock_demo WHERE sku = ''SKU-001'' FOR UPDATE;
UPDATE inventory_lock_demo
SET available = available - 1
WHERE sku = ''SKU-001'' AND available > 0;
-- Read ROW_COUNT() immediately; ROLLBACK if it is not exactly 1.
SELECT ROW_COUNT() AS rows_changed;
COMMIT;
```

## Why the example works
The locking read serializes competing writers for the selected inventory row under the transaction. The conditional UPDATE is an additional invariant check. The application should commit only when exactly one unit was reserved and roll back otherwise.

## Engineering implications
Lock scope and contention depend on indexes, isolation level, predicates and access path. The lab uses a regular InnoDB table in a disposable schema so separate sessions contend on the same row; a TEMPORARY table is session-local and cannot demonstrate cross-session locking. Missing an appropriate index can broaden locking. Deadlocks are expected possibilities in concurrent systems and must be retried only with a bounded, idempotent transaction policy. DDL may cause implicit commits.

## Verification questions
- Which schema/query invariant is being enforced?
- Which behavior is MySQL-specific?
- What concurrency or NULL case could invalidate a naive interpretation?

## Dialect and safety boundary
Lock scope and contention depend on indexes, isolation level, predicates and access path. The lab uses a regular InnoDB table in a disposable schema so separate sessions contend on the same row; a TEMPORARY table is session-local and cannot demonstrate cross-session locking. Missing an appropriate index can broaden locking. Deadlocks are expected possibilities in concurrent systems and must be retried only with a bounded, idempotent transaction policy. DDL may cause implicit commits.

## Common mistakes
- Assuming every SELECT sees the latest committed value regardless of isolation.
- Running SELECT FOR UPDATE outside a transaction and assuming the lock remains.
- Retrying deadlocks without limiting retries or ensuring idempotency.
- Performing network calls while holding a database transaction open.

## Verification gates
Status: DRAFT
- Publication: NOT_PUBLISHED
- Independent editorial review: PENDING_INDEPENDENT_REVIEW
- MySQL trusted-runner execution: PENDING_TRUSTED_RUNNER
- Live MySQL 8.4/Flyway migration rehearsal: PENDING_MYSQL_FLYWAY

## Source sections checked
- [MySQL 8.4 Reference Manual — START TRANSACTION, COMMIT, and ROLLBACK Statements](https://dev.mysql.com/doc/refman/8.4/en/commit.html) — 15.3.1 START TRANSACTION, COMMIT, and ROLLBACK Statements; autocommit and implicit commits.
- [MySQL 8.4 Reference Manual — Transaction Isolation Levels](https://dev.mysql.com/doc/refman/8.4/en/innodb-transaction-isolation-levels.html) — 17.7.2.1 Transaction Isolation Levels; InnoDB isolation behavior and locking differences.
- [MySQL 8.4 Reference Manual — Consistent Nonlocking Reads](https://dev.mysql.com/doc/refman/8.4/en/innodb-consistent-read.html) — 17.7.2.3 Consistent Nonlocking Reads; MVCC snapshots and REPEATABLE READ.

Source edition: MySQL 8.4 Reference Manual; MySQL 8.4.13 documentation snapshot; SQL behavior labelled as MySQL-specific where required. Sources opened and mapped: 2026-11-15. Source mapping is not independent editorial approval. SQL examples have not been executed in this environment.
',
    x.status='DRAFT', x.review_status='DRAFT'
WHERE l.slug='sql' AND t.slug='transactions-isolation-and-locking' AND x.slug='transactions-isolation-and-locking-reference' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='MySQL 8.4 Reference Manual — START TRANSACTION, COMMIT, and ROLLBACK Statements', s.source_url='https://dev.mysql.com/doc/refman/8.4/en/commit.html', s.source_section_hint='15.3.1 START TRANSACTION, COMMIT, and ROLLBACK Statements; autocommit and implicit commits',
    s.source_version='MySQL 8.4', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='REFERENCE' AND s.content_id=(SELECT id FROM language_reference_articles WHERE language_id=(SELECT id FROM languages WHERE slug='sql') AND slug='transactions-isolation-and-locking-reference')
  AND s.source_url='https://dev.mysql.com/doc/refman/8.4/en/';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Transactions, isolation and locking — MySQL 8.4 tutorial',
    x.content_markdown='# Practical lab: Transactions, isolation and locking in MySQL 8.4

## Measurable outcome
Design a short transaction with a clear lock target, invariant check, rollback branch and retry policy.

## Prerequisites
InnoDB, primary/secondary indexes, DML and concurrent requests.

## Lab SQL
```sql
-- Run in a disposable schema so two sessions can test the same InnoDB row.
DROP TABLE IF EXISTS inventory_lock_demo;
CREATE TABLE inventory_lock_demo (
  sku VARCHAR(32) PRIMARY KEY,
  available INT NOT NULL CHECK (available >= 0)
) ENGINE=InnoDB;
INSERT INTO inventory_lock_demo VALUES (''SKU-001'', 1);

START TRANSACTION;
SELECT available FROM inventory_lock_demo WHERE sku = ''SKU-001'' FOR UPDATE;
UPDATE inventory_lock_demo
SET available = available - 1
WHERE sku = ''SKU-001'' AND available > 0;
-- Read ROW_COUNT() immediately; ROLLBACK if it is not exactly 1.
SELECT ROW_COUNT() AS rows_changed;
COMMIT;
```

## Guided procedure
1. Run the setup once in a disposable schema; keep the shared inventory_lock_demo table between sessions.
2. Start two sessions and attempt to reserve the final unit concurrently.
3. Inspect behavior with and without an index on the locking predicate.
4. Force a rollback and confirm the stock count is restored.
5. Capture a deadlock in a test environment and design a bounded retry with idempotency.

## Challenge
Implement an order reservation transaction that locks inventory in a consistent SKU order, decrements stock only when sufficient, persists the reservation and commits atomically. Define the error path and a safe deadlock retry strategy.

## Evidence to capture
Record server version, SQL mode, storage engine, schema setup, exact statements, rows affected, result sets, warnings, errors and transaction cleanup. Use a disposable MySQL 8.4 schema; do not experiment with destructive statements on production data.

## Dialect and safety boundary
Lock scope and contention depend on indexes, isolation level, predicates and access path. The lab uses a regular InnoDB table in a disposable schema so separate sessions contend on the same row; a TEMPORARY table is session-local and cannot demonstrate cross-session locking. Missing an appropriate index can broaden locking. Deadlocks are expected possibilities in concurrent systems and must be retried only with a bounded, idempotent transaction policy. DDL may cause implicit commits.

## Common mistakes
- Assuming every SELECT sees the latest committed value regardless of isolation.
- Running SELECT FOR UPDATE outside a transaction and assuming the lock remains.
- Retrying deadlocks without limiting retries or ensuring idempotency.
- Performing network calls while holding a database transaction open.

## Verification gates
Status: DRAFT
- Publication: NOT_PUBLISHED
- Independent editorial review: PENDING_INDEPENDENT_REVIEW
- MySQL trusted-runner execution: PENDING_TRUSTED_RUNNER
- Live MySQL 8.4/Flyway migration rehearsal: PENDING_MYSQL_FLYWAY

## Source sections checked
- [MySQL 8.4 Reference Manual — START TRANSACTION, COMMIT, and ROLLBACK Statements](https://dev.mysql.com/doc/refman/8.4/en/commit.html) — 15.3.1 START TRANSACTION, COMMIT, and ROLLBACK Statements; autocommit and implicit commits.
- [MySQL 8.4 Reference Manual — Transaction Isolation Levels](https://dev.mysql.com/doc/refman/8.4/en/innodb-transaction-isolation-levels.html) — 17.7.2.1 Transaction Isolation Levels; InnoDB isolation behavior and locking differences.
- [MySQL 8.4 Reference Manual — Consistent Nonlocking Reads](https://dev.mysql.com/doc/refman/8.4/en/innodb-consistent-read.html) — 17.7.2.3 Consistent Nonlocking Reads; MVCC snapshots and REPEATABLE READ.

Source edition: MySQL 8.4 Reference Manual; MySQL 8.4.13 documentation snapshot; SQL behavior labelled as MySQL-specific where required. Sources opened and mapped: 2026-11-15. Source mapping is not independent editorial approval. SQL examples have not been executed in this environment.
',
    x.status='DRAFT', x.review_status='DRAFT'
WHERE l.slug='sql' AND t.slug='transactions-isolation-and-locking' AND x.slug='transactions-isolation-and-locking-practical-lab' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='MySQL 8.4 Reference Manual — START TRANSACTION, COMMIT, and ROLLBACK Statements', s.source_url='https://dev.mysql.com/doc/refman/8.4/en/commit.html', s.source_section_hint='15.3.1 START TRANSACTION, COMMIT, and ROLLBACK Statements; autocommit and implicit commits',
    s.source_version='MySQL 8.4', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='TUTORIAL' AND s.content_id=(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug='sql') AND slug='transactions-isolation-and-locking-practical-lab')
  AND s.source_url='https://dev.mysql.com/doc/refman/8.4/en/';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Transactions, isolation and locking — MySQL 8.4 interview',
    x.question_text='What does SELECT ... FOR UPDATE do in an InnoDB transaction, and why do deadlocks still occur?',
    x.short_answer='It performs a locking read for rows selected by the query so competing transactions cannot modify them in conflicting ways until the transaction ends. Deadlocks can still occur when transactions acquire overlapping locks in different orders; applications need short transactions and bounded safe retries.',
    x.detailed_answer='Isolation governs visibility and locking governs conflicting operations. InnoDB uses MVCC for consistent reads and locks for writes/locking reads. The selected index and predicate influence the locked records/ranges. Keep transactions short, access shared resources in a consistent order, inspect deadlock reports and retry only transactions that can be safely replayed without duplicate external side effects.

## SQL to reason about
```sql
-- Run in a disposable schema so two sessions can test the same InnoDB row.
DROP TABLE IF EXISTS inventory_lock_demo;
CREATE TABLE inventory_lock_demo (
  sku VARCHAR(32) PRIMARY KEY,
  available INT NOT NULL CHECK (available >= 0)
) ENGINE=InnoDB;
INSERT INTO inventory_lock_demo VALUES (''SKU-001'', 1);

START TRANSACTION;
SELECT available FROM inventory_lock_demo WHERE sku = ''SKU-001'' FOR UPDATE;
UPDATE inventory_lock_demo
SET available = available - 1
WHERE sku = ''SKU-001'' AND available > 0;
-- Read ROW_COUNT() immediately; ROLLBACK if it is not exactly 1.
SELECT ROW_COUNT() AS rows_changed;
COMMIT;
```

## Follow-up questions
1. What is the difference between a consistent read and a locking read?
2. How can an index change lock footprint?
3. What is a deadlock and how should applications react?
4. Why should external HTTP requests not occur inside a long transaction?

## Evaluation rubric
A strong answer names the MySQL 8.4 dialect/version, explains the logical behavior, identifies a concrete failure/concurrency/NULL boundary, and proposes a test that distinguishes a correct design from an unsafe one.

## Dialect and safety boundary
Lock scope and contention depend on indexes, isolation level, predicates and access path. The lab uses a regular InnoDB table in a disposable schema so separate sessions contend on the same row; a TEMPORARY table is session-local and cannot demonstrate cross-session locking. Missing an appropriate index can broaden locking. Deadlocks are expected possibilities in concurrent systems and must be retried only with a bounded, idempotent transaction policy. DDL may cause implicit commits.

## Common mistakes
- Assuming every SELECT sees the latest committed value regardless of isolation.
- Running SELECT FOR UPDATE outside a transaction and assuming the lock remains.
- Retrying deadlocks without limiting retries or ensuring idempotency.
- Performing network calls while holding a database transaction open.

## Verification gates
Status: DRAFT
- Publication: NOT_PUBLISHED
- Independent editorial review: PENDING_INDEPENDENT_REVIEW
- MySQL trusted-runner execution: PENDING_TRUSTED_RUNNER
- Live MySQL 8.4/Flyway migration rehearsal: PENDING_MYSQL_FLYWAY

## Source sections checked
- [MySQL 8.4 Reference Manual — START TRANSACTION, COMMIT, and ROLLBACK Statements](https://dev.mysql.com/doc/refman/8.4/en/commit.html) — 15.3.1 START TRANSACTION, COMMIT, and ROLLBACK Statements; autocommit and implicit commits.
- [MySQL 8.4 Reference Manual — Transaction Isolation Levels](https://dev.mysql.com/doc/refman/8.4/en/innodb-transaction-isolation-levels.html) — 17.7.2.1 Transaction Isolation Levels; InnoDB isolation behavior and locking differences.
- [MySQL 8.4 Reference Manual — Consistent Nonlocking Reads](https://dev.mysql.com/doc/refman/8.4/en/innodb-consistent-read.html) — 17.7.2.3 Consistent Nonlocking Reads; MVCC snapshots and REPEATABLE READ.

Source edition: MySQL 8.4 Reference Manual; MySQL 8.4.13 documentation snapshot; SQL behavior labelled as MySQL-specific where required. Sources opened and mapped: 2026-11-15. Source mapping is not independent editorial approval. SQL examples have not been executed in this environment.',
    x.code_example='```sql
-- Run in a disposable schema so two sessions can test the same InnoDB row.
DROP TABLE IF EXISTS inventory_lock_demo;
CREATE TABLE inventory_lock_demo (
  sku VARCHAR(32) PRIMARY KEY,
  available INT NOT NULL CHECK (available >= 0)
) ENGINE=InnoDB;
INSERT INTO inventory_lock_demo VALUES (''SKU-001'', 1);

START TRANSACTION;
SELECT available FROM inventory_lock_demo WHERE sku = ''SKU-001'' FOR UPDATE;
UPDATE inventory_lock_demo
SET available = available - 1
WHERE sku = ''SKU-001'' AND available > 0;
-- Read ROW_COUNT() immediately; ROLLBACK if it is not exactly 1.
SELECT ROW_COUNT() AS rows_changed;
COMMIT;
```',
    x.follow_up_questions='1. What is the difference between a consistent read and a locking read?
2. How can an index change lock footprint?
3. What is a deadlock and how should applications react?
4. Why should external HTTP requests not occur inside a long transaction?',
    x.status='DRAFT', x.review_status='DRAFT'
WHERE l.slug='sql' AND t.slug='transactions-isolation-and-locking' AND x.slug='transactions-isolation-and-locking-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='MySQL 8.4 Reference Manual — START TRANSACTION, COMMIT, and ROLLBACK Statements', s.source_url='https://dev.mysql.com/doc/refman/8.4/en/commit.html', s.source_section_hint='15.3.1 START TRANSACTION, COMMIT, and ROLLBACK Statements; autocommit and implicit commits',
    s.source_version='MySQL 8.4', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='INTERVIEW' AND s.content_id=(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug='sql') AND slug='transactions-isolation-and-locking-interview')
  AND s.source_url='https://dev.mysql.com/doc/refman/8.4/en/';

UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Indexes, query plans and optimization — MySQL 8.4 reference',
    x.content_markdown='# Indexes, query plans and optimization — MySQL 8.4 reference

## Core contract
An index is an access structure that can reduce rows examined or provide ordering, but it adds storage and write-maintenance cost. InnoDB secondary-index entries include the primary-key value. Composite indexes are generally most useful from their leftmost prefix; column order must align with selective predicates and required ordering. EXPLAIN shows the optimizer’s chosen plan, not a permanent promise.

## Worked MySQL 8.4 example
```sql
DROP TEMPORARY TABLE IF EXISTS order_plan_demo;
CREATE TEMPORARY TABLE order_plan_demo (
  id BIGINT PRIMARY KEY, tenant_id BIGINT NOT NULL,
  status VARCHAR(16) NOT NULL, created_at DATETIME NOT NULL, total DECIMAL(12,2) NOT NULL,
  KEY ix_tenant_status_created (tenant_id, status, created_at)
) ENGINE=InnoDB;
INSERT INTO order_plan_demo VALUES
  (1,42,''PAID'',''2026-11-14 09:00:00'',18.50),
  (2,42,''PAID'',''2026-11-14 10:00:00'',27.25),
  (3,42,''VOID'',''2026-11-14 11:00:00'',12.00),
  (4,99,''PAID'',''2026-11-14 12:00:00'',44.00);

EXPLAIN
SELECT id, total, created_at
FROM order_plan_demo
WHERE tenant_id = 42 AND status = ''PAID''
ORDER BY created_at DESC
LIMIT 20;
```

## Why the example works
The composite index starts with the two equality predicates and includes the ordering column, giving the optimizer an access path that may reduce filtering and sorting work. The actual plan depends on data distribution, statistics, selectivity and chosen access direction.

## Engineering implications
A plausible index can still be ignored when it is not selective or statistics are stale. Functions/casts on indexed columns can prevent straightforward range access. Leading wildcard LIKE patterns often cannot use a conventional B-tree prefix range. EXPLAIN ANALYZE executes the statement and should be used carefully on production workloads.

## Verification questions
- Which schema/query invariant is being enforced?
- Which behavior is MySQL-specific?
- What concurrency or NULL case could invalidate a naive interpretation?

## Dialect and safety boundary
A plausible index can still be ignored when it is not selective or statistics are stale. Functions/casts on indexed columns can prevent straightforward range access. Leading wildcard LIKE patterns often cannot use a conventional B-tree prefix range. EXPLAIN ANALYZE executes the statement and should be used carefully on production workloads.

## Common mistakes
- Adding indexes without measuring read/write workload and storage cost.
- Ignoring column order in a composite index.
- Treating EXPLAIN estimates as actual runtime measurements.
- Using EXPLAIN ANALYZE on a query with side effects or expensive production impact without safeguards.

## Verification gates
Status: DRAFT
- Publication: NOT_PUBLISHED
- Independent editorial review: PENDING_INDEPENDENT_REVIEW
- MySQL trusted-runner execution: PENDING_TRUSTED_RUNNER
- Live MySQL 8.4/Flyway migration rehearsal: PENDING_MYSQL_FLYWAY

## Source sections checked
- [MySQL 8.4 Reference Manual — Optimization and Indexes](https://dev.mysql.com/doc/refman/8.4/en/optimization-indexes.html) — 10.3.1 How MySQL Uses Indexes; 10.3.6 Multiple-Column Indexes; 10.3.7 Verifying Index Usage.
- [MySQL 8.4 Reference Manual — Optimizing Queries with EXPLAIN](https://dev.mysql.com/doc/refman/8.4/en/using-explain.html) — 10.8.1 Optimizing Queries with EXPLAIN; 10.8.2 EXPLAIN Output Format.

Source edition: MySQL 8.4 Reference Manual; MySQL 8.4.13 documentation snapshot; SQL behavior labelled as MySQL-specific where required. Sources opened and mapped: 2026-11-15. Source mapping is not independent editorial approval. SQL examples have not been executed in this environment.
',
    x.status='DRAFT', x.review_status='DRAFT'
WHERE l.slug='sql' AND t.slug='indexes-query-plans-and-optimization' AND x.slug='indexes-query-plans-and-optimization-reference' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='MySQL 8.4 Reference Manual — Optimization and Indexes', s.source_url='https://dev.mysql.com/doc/refman/8.4/en/optimization-indexes.html', s.source_section_hint='10.3.1 How MySQL Uses Indexes; 10.3.6 Multiple-Column Indexes; 10.3.7 Verifying Index Usage',
    s.source_version='MySQL 8.4', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='REFERENCE' AND s.content_id=(SELECT id FROM language_reference_articles WHERE language_id=(SELECT id FROM languages WHERE slug='sql') AND slug='indexes-query-plans-and-optimization-reference')
  AND s.source_url='https://dev.mysql.com/doc/refman/8.4/en/';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Indexes, query plans and optimization — MySQL 8.4 tutorial',
    x.content_markdown='# Practical lab: Indexes, query plans and optimization in MySQL 8.4

## Measurable outcome
Propose an index from a real query shape and validate it with optimizer evidence and workload metrics.

## Prerequisites
B-tree indexes, WHERE, ORDER BY, cardinality and table statistics.

## Lab SQL
```sql
DROP TEMPORARY TABLE IF EXISTS order_plan_demo;
CREATE TEMPORARY TABLE order_plan_demo (
  id BIGINT PRIMARY KEY, tenant_id BIGINT NOT NULL,
  status VARCHAR(16) NOT NULL, created_at DATETIME NOT NULL, total DECIMAL(12,2) NOT NULL,
  KEY ix_tenant_status_created (tenant_id, status, created_at)
) ENGINE=InnoDB;
INSERT INTO order_plan_demo VALUES
  (1,42,''PAID'',''2026-11-14 09:00:00'',18.50),
  (2,42,''PAID'',''2026-11-14 10:00:00'',27.25),
  (3,42,''VOID'',''2026-11-14 11:00:00'',12.00),
  (4,99,''PAID'',''2026-11-14 12:00:00'',44.00);

EXPLAIN
SELECT id, total, created_at
FROM order_plan_demo
WHERE tenant_id = 42 AND status = ''PAID''
ORDER BY created_at DESC
LIMIT 20;
```

## Guided procedure
1. Create the example table and inspect EXPLAIN output.
2. Compare the plan before and after the composite index.
3. Test predicates that omit the leftmost tenant_id column.
4. Add realistic data volume and skew before drawing conclusions.
5. Record write overhead, storage cost and read latency in addition to estimated rows.

## Challenge
Tune a tenant-scoped order-history query. Compare candidate index orders, capture EXPLAIN and EXPLAIN ANALYZE in a disposable dataset, and document the trade-off between read latency and insert/update cost.

## Evidence to capture
Record server version, SQL mode, storage engine, schema setup, exact statements, rows affected, result sets, warnings, errors and transaction cleanup. Use a disposable MySQL 8.4 schema; do not experiment with destructive statements on production data.

## Dialect and safety boundary
A plausible index can still be ignored when it is not selective or statistics are stale. Functions/casts on indexed columns can prevent straightforward range access. Leading wildcard LIKE patterns often cannot use a conventional B-tree prefix range. EXPLAIN ANALYZE executes the statement and should be used carefully on production workloads.

## Common mistakes
- Adding indexes without measuring read/write workload and storage cost.
- Ignoring column order in a composite index.
- Treating EXPLAIN estimates as actual runtime measurements.
- Using EXPLAIN ANALYZE on a query with side effects or expensive production impact without safeguards.

## Verification gates
Status: DRAFT
- Publication: NOT_PUBLISHED
- Independent editorial review: PENDING_INDEPENDENT_REVIEW
- MySQL trusted-runner execution: PENDING_TRUSTED_RUNNER
- Live MySQL 8.4/Flyway migration rehearsal: PENDING_MYSQL_FLYWAY

## Source sections checked
- [MySQL 8.4 Reference Manual — Optimization and Indexes](https://dev.mysql.com/doc/refman/8.4/en/optimization-indexes.html) — 10.3.1 How MySQL Uses Indexes; 10.3.6 Multiple-Column Indexes; 10.3.7 Verifying Index Usage.
- [MySQL 8.4 Reference Manual — Optimizing Queries with EXPLAIN](https://dev.mysql.com/doc/refman/8.4/en/using-explain.html) — 10.8.1 Optimizing Queries with EXPLAIN; 10.8.2 EXPLAIN Output Format.

Source edition: MySQL 8.4 Reference Manual; MySQL 8.4.13 documentation snapshot; SQL behavior labelled as MySQL-specific where required. Sources opened and mapped: 2026-11-15. Source mapping is not independent editorial approval. SQL examples have not been executed in this environment.
',
    x.status='DRAFT', x.review_status='DRAFT'
WHERE l.slug='sql' AND t.slug='indexes-query-plans-and-optimization' AND x.slug='indexes-query-plans-and-optimization-practical-lab' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='MySQL 8.4 Reference Manual — Optimization and Indexes', s.source_url='https://dev.mysql.com/doc/refman/8.4/en/optimization-indexes.html', s.source_section_hint='10.3.1 How MySQL Uses Indexes; 10.3.6 Multiple-Column Indexes; 10.3.7 Verifying Index Usage',
    s.source_version='MySQL 8.4', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='TUTORIAL' AND s.content_id=(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug='sql') AND slug='indexes-query-plans-and-optimization-practical-lab')
  AND s.source_url='https://dev.mysql.com/doc/refman/8.4/en/';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Indexes, query plans and optimization — MySQL 8.4 interview',
    x.question_text='How should a composite index be designed and verified in MySQL 8.4?',
    x.short_answer='Start from the query predicates and ordering, select a composite column order that supports the most useful leftmost prefix, then confirm with EXPLAIN and measured workloads. Indexes improve some reads but add space and write costs.',
    x.detailed_answer='A query plan depends on data distribution, statistics, selectivity and available access paths. Put equality columns and range/order columns in an order that matches actual query patterns, but verify rather than following simplistic recipes. Compare estimated and actual row counts, examine filesort/temporary-table use, and measure p95 latency, write amplification and index size on representative data.

## SQL to reason about
```sql
DROP TEMPORARY TABLE IF EXISTS order_plan_demo;
CREATE TEMPORARY TABLE order_plan_demo (
  id BIGINT PRIMARY KEY, tenant_id BIGINT NOT NULL,
  status VARCHAR(16) NOT NULL, created_at DATETIME NOT NULL, total DECIMAL(12,2) NOT NULL,
  KEY ix_tenant_status_created (tenant_id, status, created_at)
) ENGINE=InnoDB;
INSERT INTO order_plan_demo VALUES
  (1,42,''PAID'',''2026-11-14 09:00:00'',18.50),
  (2,42,''PAID'',''2026-11-14 10:00:00'',27.25),
  (3,42,''VOID'',''2026-11-14 11:00:00'',12.00),
  (4,99,''PAID'',''2026-11-14 12:00:00'',44.00);

EXPLAIN
SELECT id, total, created_at
FROM order_plan_demo
WHERE tenant_id = 42 AND status = ''PAID''
ORDER BY created_at DESC
LIMIT 20;
```

## Follow-up questions
1. What is the leftmost-prefix principle?
2. Why might the optimizer ignore an index?
3. What is the difference between EXPLAIN and EXPLAIN ANALYZE?
4. Why can too many indexes hurt writes?

## Evaluation rubric
A strong answer names the MySQL 8.4 dialect/version, explains the logical behavior, identifies a concrete failure/concurrency/NULL boundary, and proposes a test that distinguishes a correct design from an unsafe one.

## Dialect and safety boundary
A plausible index can still be ignored when it is not selective or statistics are stale. Functions/casts on indexed columns can prevent straightforward range access. Leading wildcard LIKE patterns often cannot use a conventional B-tree prefix range. EXPLAIN ANALYZE executes the statement and should be used carefully on production workloads.

## Common mistakes
- Adding indexes without measuring read/write workload and storage cost.
- Ignoring column order in a composite index.
- Treating EXPLAIN estimates as actual runtime measurements.
- Using EXPLAIN ANALYZE on a query with side effects or expensive production impact without safeguards.

## Verification gates
Status: DRAFT
- Publication: NOT_PUBLISHED
- Independent editorial review: PENDING_INDEPENDENT_REVIEW
- MySQL trusted-runner execution: PENDING_TRUSTED_RUNNER
- Live MySQL 8.4/Flyway migration rehearsal: PENDING_MYSQL_FLYWAY

## Source sections checked
- [MySQL 8.4 Reference Manual — Optimization and Indexes](https://dev.mysql.com/doc/refman/8.4/en/optimization-indexes.html) — 10.3.1 How MySQL Uses Indexes; 10.3.6 Multiple-Column Indexes; 10.3.7 Verifying Index Usage.
- [MySQL 8.4 Reference Manual — Optimizing Queries with EXPLAIN](https://dev.mysql.com/doc/refman/8.4/en/using-explain.html) — 10.8.1 Optimizing Queries with EXPLAIN; 10.8.2 EXPLAIN Output Format.

Source edition: MySQL 8.4 Reference Manual; MySQL 8.4.13 documentation snapshot; SQL behavior labelled as MySQL-specific where required. Sources opened and mapped: 2026-11-15. Source mapping is not independent editorial approval. SQL examples have not been executed in this environment.',
    x.code_example='```sql
DROP TEMPORARY TABLE IF EXISTS order_plan_demo;
CREATE TEMPORARY TABLE order_plan_demo (
  id BIGINT PRIMARY KEY, tenant_id BIGINT NOT NULL,
  status VARCHAR(16) NOT NULL, created_at DATETIME NOT NULL, total DECIMAL(12,2) NOT NULL,
  KEY ix_tenant_status_created (tenant_id, status, created_at)
) ENGINE=InnoDB;
INSERT INTO order_plan_demo VALUES
  (1,42,''PAID'',''2026-11-14 09:00:00'',18.50),
  (2,42,''PAID'',''2026-11-14 10:00:00'',27.25),
  (3,42,''VOID'',''2026-11-14 11:00:00'',12.00),
  (4,99,''PAID'',''2026-11-14 12:00:00'',44.00);

EXPLAIN
SELECT id, total, created_at
FROM order_plan_demo
WHERE tenant_id = 42 AND status = ''PAID''
ORDER BY created_at DESC
LIMIT 20;
```',
    x.follow_up_questions='1. What is the leftmost-prefix principle?
2. Why might the optimizer ignore an index?
3. What is the difference between EXPLAIN and EXPLAIN ANALYZE?
4. Why can too many indexes hurt writes?',
    x.status='DRAFT', x.review_status='DRAFT'
WHERE l.slug='sql' AND t.slug='indexes-query-plans-and-optimization' AND x.slug='indexes-query-plans-and-optimization-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='MySQL 8.4 Reference Manual — Optimization and Indexes', s.source_url='https://dev.mysql.com/doc/refman/8.4/en/optimization-indexes.html', s.source_section_hint='10.3.1 How MySQL Uses Indexes; 10.3.6 Multiple-Column Indexes; 10.3.7 Verifying Index Usage',
    s.source_version='MySQL 8.4', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='INTERVIEW' AND s.content_id=(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug='sql') AND slug='indexes-query-plans-and-optimization-interview')
  AND s.source_url='https://dev.mysql.com/doc/refman/8.4/en/';

UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Views, procedures, triggers and functions — MySQL 8.4 reference',
    x.content_markdown='# Views, procedures, triggers and functions — MySQL 8.4 reference

## Core contract
A view stores a query definition over base tables and can expose a stable projection; it does not automatically provide row-level authorization. MySQL views cannot use session TEMPORARY tables as their base objects, so the lab uses a regular table in a disposable schema. Stored procedures/functions encapsulate database logic with parameter, characteristic and privilege behavior. Triggers run in response to table events and can introduce hidden write effects. DEFINER and INVOKER security modes affect privilege context and must be reviewed explicitly.

## Worked MySQL 8.4 example
```sql
-- Run only in a disposable schema. Views use regular base tables, not TEMPORARY tables.
DROP VIEW IF EXISTS paid_order_summary_demo;
DROP TABLE IF EXISTS view_order_demo;
CREATE TABLE view_order_demo (
  order_id BIGINT PRIMARY KEY, customer_id BIGINT NOT NULL,
  status VARCHAR(16) NOT NULL, total DECIMAL(12,2) NOT NULL
) ENGINE=InnoDB;
INSERT INTO view_order_demo VALUES (1,10,''PAID'',25.00),(2,10,''VOID'',5.00),(3,20,''PAID'',40.00);

CREATE OR REPLACE
SQL SECURITY INVOKER
VIEW paid_order_summary_demo AS
SELECT customer_id, COUNT(*) AS paid_orders, SUM(total) AS paid_total
FROM view_order_demo
WHERE status = ''PAID''
GROUP BY customer_id;

-- Inspect the view definition and its security mode before granting access.
SHOW CREATE VIEW paid_order_summary_demo;
SELECT * FROM paid_order_summary_demo ORDER BY customer_id;
```

## Why the example works
The view packages a reusable projection and grouping query. SQL SECURITY INVOKER makes privilege checks use the invoking account rather than implicitly relying on the creator’s privileges. The view’s filtering is not a substitute for tenant-scoped authorization in every calling query.

## Engineering implications
Views are definitions over regular base tables and have restrictions on allowed statements and referenced objects. Views can be mergeable or materialized internally depending on definition and optimizer behavior. Stored programs have restrictions on transaction control and dynamic SQL depending on object type. Triggers execute as part of the modifying statement and can change row/locking behavior; hidden side effects complicate auditing and retries.

## Verification questions
- Which schema/query invariant is being enforced?
- Which behavior is MySQL-specific?
- What concurrency or NULL case could invalidate a naive interpretation?

## Dialect and safety boundary
Views are definitions over regular base tables and have restrictions on allowed statements and referenced objects. Views can be mergeable or materialized internally depending on definition and optimizer behavior. Stored programs have restrictions on transaction control and dynamic SQL depending on object type. Triggers execute as part of the modifying statement and can change row/locking behavior; hidden side effects complicate auditing and retries.

## Common mistakes
- Assuming a view automatically enforces tenant authorization.
- Creating DEFINER objects without an ownership and privilege lifecycle plan.
- Using triggers for complex application workflows that require external side effects.
- Forgetting that trigger side effects occur in the same statement/transaction context.

## Verification gates
Status: DRAFT
- Publication: NOT_PUBLISHED
- Independent editorial review: PENDING_INDEPENDENT_REVIEW
- MySQL trusted-runner execution: PENDING_TRUSTED_RUNNER
- Live MySQL 8.4/Flyway migration rehearsal: PENDING_MYSQL_FLYWAY

## Source sections checked
- [MySQL 8.4 Reference Manual — CREATE VIEW Statement](https://dev.mysql.com/doc/refman/8.4/en/create-view.html) — 15.1.23 CREATE VIEW Statement; ALGORITHM, DEFINER, SQL SECURITY and CHECK OPTION.
- [MySQL 8.4 Reference Manual — CREATE PROCEDURE and CREATE FUNCTION Statements](https://dev.mysql.com/doc/refman/8.4/en/create-procedure.html) — 15.1.17 CREATE PROCEDURE and CREATE FUNCTION Statements; parameters and characteristics.
- [MySQL 8.4 Reference Manual — CREATE TRIGGER Statement](https://dev.mysql.com/doc/refman/8.4/en/create-trigger.html) — 15.1.22 CREATE TRIGGER Statement; timing, events and OLD/NEW row references.
- [MySQL 8.4 Reference Manual — Stored Program Restrictions](https://dev.mysql.com/doc/refman/8.4/en/stored-program-restrictions.html) — 27.8 Restrictions on Stored Programs; transaction, dynamic SQL and trigger restrictions.

Source edition: MySQL 8.4 Reference Manual; MySQL 8.4.13 documentation snapshot; SQL behavior labelled as MySQL-specific where required. Sources opened and mapped: 2026-11-15. Source mapping is not independent editorial approval. SQL examples have not been executed in this environment.
',
    x.status='DRAFT', x.review_status='DRAFT'
WHERE l.slug='sql' AND t.slug='views-procedures-triggers-and-functions' AND x.slug='views-procedures-triggers-and-functions-reference' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='MySQL 8.4 Reference Manual — CREATE VIEW Statement', s.source_url='https://dev.mysql.com/doc/refman/8.4/en/create-view.html', s.source_section_hint='15.1.23 CREATE VIEW Statement; ALGORITHM, DEFINER, SQL SECURITY and CHECK OPTION',
    s.source_version='MySQL 8.4', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='REFERENCE' AND s.content_id=(SELECT id FROM language_reference_articles WHERE language_id=(SELECT id FROM languages WHERE slug='sql') AND slug='views-procedures-triggers-and-functions-reference')
  AND s.source_url='https://dev.mysql.com/doc/refman/8.4/en/';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Views, procedures, triggers and functions — MySQL 8.4 tutorial',
    x.content_markdown='# Practical lab: Views, procedures, triggers and functions in MySQL 8.4

## Measurable outcome
Choose the right database abstraction and explain its security context, execution lifecycle and hidden effects.

## Prerequisites
SELECT, grouping, accounts/privileges, transactions and basic DDL.

## Lab SQL
```sql
-- Run only in a disposable schema. Views use regular base tables, not TEMPORARY tables.
DROP VIEW IF EXISTS paid_order_summary_demo;
DROP TABLE IF EXISTS view_order_demo;
CREATE TABLE view_order_demo (
  order_id BIGINT PRIMARY KEY, customer_id BIGINT NOT NULL,
  status VARCHAR(16) NOT NULL, total DECIMAL(12,2) NOT NULL
) ENGINE=InnoDB;
INSERT INTO view_order_demo VALUES (1,10,''PAID'',25.00),(2,10,''VOID'',5.00),(3,20,''PAID'',40.00);

CREATE OR REPLACE
SQL SECURITY INVOKER
VIEW paid_order_summary_demo AS
SELECT customer_id, COUNT(*) AS paid_orders, SUM(total) AS paid_total
FROM view_order_demo
WHERE status = ''PAID''
GROUP BY customer_id;

-- Inspect the view definition and its security mode before granting access.
SHOW CREATE VIEW paid_order_summary_demo;
SELECT * FROM paid_order_summary_demo ORDER BY customer_id;
```

## Guided procedure
1. Choose a disposable schema and run the setup against the dedicated regular base table; do not use production object names.
2. Create a view with SQL SECURITY INVOKER in the test schema.
3. Inspect SHOW CREATE VIEW and verify the effective account privileges.
4. Compare view and base-table access from a restricted user.
5. Add a simple audit trigger in a disposable schema and observe its transactional behavior.
6. List the restrictions and deployment concerns before creating stored procedures/functions.

## Challenge
Expose an order reporting view to a read-only role. Review DEFINER/INVOKER, grants, tenant boundaries and column exposure. Add a trigger only if its side effects are fully specified and testable.

## Evidence to capture
Record server version, SQL mode, storage engine, schema setup, exact statements, rows affected, result sets, warnings, errors and transaction cleanup. Use a disposable MySQL 8.4 schema; do not experiment with destructive statements on production data.

## Dialect and safety boundary
Views are definitions over regular base tables and have restrictions on allowed statements and referenced objects. Views can be mergeable or materialized internally depending on definition and optimizer behavior. Stored programs have restrictions on transaction control and dynamic SQL depending on object type. Triggers execute as part of the modifying statement and can change row/locking behavior; hidden side effects complicate auditing and retries.

## Common mistakes
- Assuming a view automatically enforces tenant authorization.
- Creating DEFINER objects without an ownership and privilege lifecycle plan.
- Using triggers for complex application workflows that require external side effects.
- Forgetting that trigger side effects occur in the same statement/transaction context.

## Verification gates
Status: DRAFT
- Publication: NOT_PUBLISHED
- Independent editorial review: PENDING_INDEPENDENT_REVIEW
- MySQL trusted-runner execution: PENDING_TRUSTED_RUNNER
- Live MySQL 8.4/Flyway migration rehearsal: PENDING_MYSQL_FLYWAY

## Source sections checked
- [MySQL 8.4 Reference Manual — CREATE VIEW Statement](https://dev.mysql.com/doc/refman/8.4/en/create-view.html) — 15.1.23 CREATE VIEW Statement; ALGORITHM, DEFINER, SQL SECURITY and CHECK OPTION.
- [MySQL 8.4 Reference Manual — CREATE PROCEDURE and CREATE FUNCTION Statements](https://dev.mysql.com/doc/refman/8.4/en/create-procedure.html) — 15.1.17 CREATE PROCEDURE and CREATE FUNCTION Statements; parameters and characteristics.
- [MySQL 8.4 Reference Manual — CREATE TRIGGER Statement](https://dev.mysql.com/doc/refman/8.4/en/create-trigger.html) — 15.1.22 CREATE TRIGGER Statement; timing, events and OLD/NEW row references.
- [MySQL 8.4 Reference Manual — Stored Program Restrictions](https://dev.mysql.com/doc/refman/8.4/en/stored-program-restrictions.html) — 27.8 Restrictions on Stored Programs; transaction, dynamic SQL and trigger restrictions.

Source edition: MySQL 8.4 Reference Manual; MySQL 8.4.13 documentation snapshot; SQL behavior labelled as MySQL-specific where required. Sources opened and mapped: 2026-11-15. Source mapping is not independent editorial approval. SQL examples have not been executed in this environment.
',
    x.status='DRAFT', x.review_status='DRAFT'
WHERE l.slug='sql' AND t.slug='views-procedures-triggers-and-functions' AND x.slug='views-procedures-triggers-and-functions-practical-lab' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='MySQL 8.4 Reference Manual — CREATE VIEW Statement', s.source_url='https://dev.mysql.com/doc/refman/8.4/en/create-view.html', s.source_section_hint='15.1.23 CREATE VIEW Statement; ALGORITHM, DEFINER, SQL SECURITY and CHECK OPTION',
    s.source_version='MySQL 8.4', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='TUTORIAL' AND s.content_id=(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug='sql') AND slug='views-procedures-triggers-and-functions-practical-lab')
  AND s.source_url='https://dev.mysql.com/doc/refman/8.4/en/';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Views, procedures, triggers and functions — MySQL 8.4 interview',
    x.question_text='Why is SQL SECURITY INVOKER important, and what risks do triggers introduce?',
    x.short_answer='INVOKER evaluates object access using the caller’s privileges, while DEFINER uses the definer security context. Triggers add implicit effects to DML, which can complicate ordering, locking, auditability and retries. Neither views nor triggers alone implement complete application authorization.',
    x.detailed_answer='Views encapsulate a query contract. Their security mode and grants determine who can use them and under what privilege context. Stored programs have explicit parameter and characteristic rules, and triggers execute as part of row changes. Security and operations reviews should include definer account lifecycle, privilege minimization, trigger side effects, transaction coupling, migration ordering and recovery behavior.

## SQL to reason about
```sql
-- Run only in a disposable schema. Views use regular base tables, not TEMPORARY tables.
DROP VIEW IF EXISTS paid_order_summary_demo;
DROP TABLE IF EXISTS view_order_demo;
CREATE TABLE view_order_demo (
  order_id BIGINT PRIMARY KEY, customer_id BIGINT NOT NULL,
  status VARCHAR(16) NOT NULL, total DECIMAL(12,2) NOT NULL
) ENGINE=InnoDB;
INSERT INTO view_order_demo VALUES (1,10,''PAID'',25.00),(2,10,''VOID'',5.00),(3,20,''PAID'',40.00);

CREATE OR REPLACE
SQL SECURITY INVOKER
VIEW paid_order_summary_demo AS
SELECT customer_id, COUNT(*) AS paid_orders, SUM(total) AS paid_total
FROM view_order_demo
WHERE status = ''PAID''
GROUP BY customer_id;

-- Inspect the view definition and its security mode before granting access.
SHOW CREATE VIEW paid_order_summary_demo;
SELECT * FROM paid_order_summary_demo ORDER BY customer_id;
```

## Follow-up questions
1. What is the difference between SQL SECURITY DEFINER and INVOKER?
2. Can a view replace tenant authorization?
3. Why can triggers complicate a retryable API write?
4. What should be reviewed before deploying stored routines?

## Evaluation rubric
A strong answer names the MySQL 8.4 dialect/version, explains the logical behavior, identifies a concrete failure/concurrency/NULL boundary, and proposes a test that distinguishes a correct design from an unsafe one.

## Dialect and safety boundary
Views are definitions over regular base tables and have restrictions on allowed statements and referenced objects. Views can be mergeable or materialized internally depending on definition and optimizer behavior. Stored programs have restrictions on transaction control and dynamic SQL depending on object type. Triggers execute as part of the modifying statement and can change row/locking behavior; hidden side effects complicate auditing and retries.

## Common mistakes
- Assuming a view automatically enforces tenant authorization.
- Creating DEFINER objects without an ownership and privilege lifecycle plan.
- Using triggers for complex application workflows that require external side effects.
- Forgetting that trigger side effects occur in the same statement/transaction context.

## Verification gates
Status: DRAFT
- Publication: NOT_PUBLISHED
- Independent editorial review: PENDING_INDEPENDENT_REVIEW
- MySQL trusted-runner execution: PENDING_TRUSTED_RUNNER
- Live MySQL 8.4/Flyway migration rehearsal: PENDING_MYSQL_FLYWAY

## Source sections checked
- [MySQL 8.4 Reference Manual — CREATE VIEW Statement](https://dev.mysql.com/doc/refman/8.4/en/create-view.html) — 15.1.23 CREATE VIEW Statement; ALGORITHM, DEFINER, SQL SECURITY and CHECK OPTION.
- [MySQL 8.4 Reference Manual — CREATE PROCEDURE and CREATE FUNCTION Statements](https://dev.mysql.com/doc/refman/8.4/en/create-procedure.html) — 15.1.17 CREATE PROCEDURE and CREATE FUNCTION Statements; parameters and characteristics.
- [MySQL 8.4 Reference Manual — CREATE TRIGGER Statement](https://dev.mysql.com/doc/refman/8.4/en/create-trigger.html) — 15.1.22 CREATE TRIGGER Statement; timing, events and OLD/NEW row references.
- [MySQL 8.4 Reference Manual — Stored Program Restrictions](https://dev.mysql.com/doc/refman/8.4/en/stored-program-restrictions.html) — 27.8 Restrictions on Stored Programs; transaction, dynamic SQL and trigger restrictions.

Source edition: MySQL 8.4 Reference Manual; MySQL 8.4.13 documentation snapshot; SQL behavior labelled as MySQL-specific where required. Sources opened and mapped: 2026-11-15. Source mapping is not independent editorial approval. SQL examples have not been executed in this environment.',
    x.code_example='```sql
-- Run only in a disposable schema. Views use regular base tables, not TEMPORARY tables.
DROP VIEW IF EXISTS paid_order_summary_demo;
DROP TABLE IF EXISTS view_order_demo;
CREATE TABLE view_order_demo (
  order_id BIGINT PRIMARY KEY, customer_id BIGINT NOT NULL,
  status VARCHAR(16) NOT NULL, total DECIMAL(12,2) NOT NULL
) ENGINE=InnoDB;
INSERT INTO view_order_demo VALUES (1,10,''PAID'',25.00),(2,10,''VOID'',5.00),(3,20,''PAID'',40.00);

CREATE OR REPLACE
SQL SECURITY INVOKER
VIEW paid_order_summary_demo AS
SELECT customer_id, COUNT(*) AS paid_orders, SUM(total) AS paid_total
FROM view_order_demo
WHERE status = ''PAID''
GROUP BY customer_id;

-- Inspect the view definition and its security mode before granting access.
SHOW CREATE VIEW paid_order_summary_demo;
SELECT * FROM paid_order_summary_demo ORDER BY customer_id;
```',
    x.follow_up_questions='1. What is the difference between SQL SECURITY DEFINER and INVOKER?
2. Can a view replace tenant authorization?
3. Why can triggers complicate a retryable API write?
4. What should be reviewed before deploying stored routines?',
    x.status='DRAFT', x.review_status='DRAFT'
WHERE l.slug='sql' AND t.slug='views-procedures-triggers-and-functions' AND x.slug='views-procedures-triggers-and-functions-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='MySQL 8.4 Reference Manual — CREATE VIEW Statement', s.source_url='https://dev.mysql.com/doc/refman/8.4/en/create-view.html', s.source_section_hint='15.1.23 CREATE VIEW Statement; ALGORITHM, DEFINER, SQL SECURITY and CHECK OPTION',
    s.source_version='MySQL 8.4', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='INTERVIEW' AND s.content_id=(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug='sql') AND slug='views-procedures-triggers-and-functions-interview')
  AND s.source_url='https://dev.mysql.com/doc/refman/8.4/en/';

UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Window functions and analytical queries — MySQL 8.4 reference',
    x.content_markdown='# Window functions and analytical queries — MySQL 8.4 reference

## Core contract
A window function computes a value over rows related to the current row without collapsing the result to one row per group. PARTITION BY defines groups; ORDER BY defines sequence within each partition; the frame determines which rows contribute for frame-sensitive functions. Ranking functions, navigation functions and aggregate windows solve different analytical tasks.

## Worked MySQL 8.4 example
```sql
DROP TEMPORARY TABLE IF EXISTS order_window_demo;
CREATE TEMPORARY TABLE order_window_demo (
  order_id BIGINT PRIMARY KEY, customer_id BIGINT NOT NULL,
  placed_at DATETIME NOT NULL, total DECIMAL(12,2) NOT NULL
);
INSERT INTO order_window_demo VALUES
  (1,10,''2026-11-14 09:00:00'',25.00),
  (2,10,''2026-11-14 09:00:00'',10.00),
  (3,10,''2026-11-14 10:00:00'',5.00),
  (4,20,''2026-11-14 11:00:00'',7.50);

SELECT customer_id, order_id, placed_at, total,
       ROW_NUMBER() OVER (
         PARTITION BY customer_id
         ORDER BY placed_at DESC, order_id DESC
       ) AS newest_rank,
       SUM(total) OVER (
         PARTITION BY customer_id
         ORDER BY placed_at, order_id
         ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
       ) AS running_total
FROM order_window_demo
ORDER BY customer_id, placed_at, order_id;
```

## Why the example works
ROW_NUMBER ranks each customer’s orders with a deterministic tie-breaker. The explicit ROWS frame calculates a running total in chronological order; the outer ORDER BY independently defines final display order.

## Engineering implications
Window ordering and output ordering are separate. A tie without a unique tie-breaker can yield nondeterministic ranking. Default frames can produce peer-aware behavior that differs from a physical row-by-row running total. Window functions are evaluated after WHERE/GROUP BY/HAVING and cannot generally be referenced in WHERE at the same query level; use a derived table or CTE to filter their result.

## Verification questions
- Which schema/query invariant is being enforced?
- Which behavior is MySQL-specific?
- What concurrency or NULL case could invalidate a naive interpretation?

## Dialect and safety boundary
Window ordering and output ordering are separate. A tie without a unique tie-breaker can yield nondeterministic ranking. Default frames can produce peer-aware behavior that differs from a physical row-by-row running total. Window functions are evaluated after WHERE/GROUP BY/HAVING and cannot generally be referenced in WHERE at the same query level; use a derived table or CTE to filter their result.

## Common mistakes
- Using ROW_NUMBER without a deterministic tie-breaker when stable ranking is required.
- Confusing PARTITION BY with GROUP BY; a window preserves row count.
- Omitting an explicit frame when row-by-row cumulative behavior is required.
- Expecting window results to be available in WHERE at the same query level.

## Verification gates
Status: DRAFT
- Publication: NOT_PUBLISHED
- Independent editorial review: PENDING_INDEPENDENT_REVIEW
- MySQL trusted-runner execution: PENDING_TRUSTED_RUNNER
- Live MySQL 8.4/Flyway migration rehearsal: PENDING_MYSQL_FLYWAY

## Source sections checked
- [MySQL 8.4 Reference Manual — Window Function Descriptions](https://dev.mysql.com/doc/refman/8.4/en/window-function-descriptions.html) — 14.20.1 Window Function Descriptions; ranking, navigation and value functions.
- [MySQL 8.4 Reference Manual — Window Function Concepts and Syntax](https://dev.mysql.com/doc/refman/8.4/en/window-functions-usage.html) — 14.20.2 Window Function Concepts and Syntax; OVER, PARTITION BY, ORDER BY and evaluation order.
- [MySQL 8.4 Reference Manual — Window Function Frame Specification](https://dev.mysql.com/doc/refman/8.4/en/window-functions-frames.html) — 14.20.3 Window Function Frame Specification; ROWS and RANGE frame boundaries.
- [MySQL 8.4 Reference Manual — Named Windows](https://dev.mysql.com/doc/refman/8.4/en/window-functions-named-windows.html) — 14.20.4 Named Windows; WINDOW clause and reuse.

Source edition: MySQL 8.4 Reference Manual; MySQL 8.4.13 documentation snapshot; SQL behavior labelled as MySQL-specific where required. Sources opened and mapped: 2026-11-15. Source mapping is not independent editorial approval. SQL examples have not been executed in this environment.
',
    x.status='DRAFT', x.review_status='DRAFT'
WHERE l.slug='sql' AND t.slug='window-functions-and-analytical-queries' AND x.slug='window-functions-and-analytical-queries-reference' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='MySQL 8.4 Reference Manual — Window Function Descriptions', s.source_url='https://dev.mysql.com/doc/refman/8.4/en/window-function-descriptions.html', s.source_section_hint='14.20.1 Window Function Descriptions; ranking, navigation and value functions',
    s.source_version='MySQL 8.4', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='REFERENCE' AND s.content_id=(SELECT id FROM language_reference_articles WHERE language_id=(SELECT id FROM languages WHERE slug='sql') AND slug='window-functions-and-analytical-queries-reference')
  AND s.source_url='https://dev.mysql.com/doc/refman/8.4/en/';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Window functions and analytical queries — MySQL 8.4 tutorial',
    x.content_markdown='# Practical lab: Window functions and analytical queries in MySQL 8.4

## Measurable outcome
Write analytical queries with explicit partitions, order and frames, and preserve the intended row grain.

## Prerequisites
Aggregates, joins, ordering, CTEs and MySQL 8.4 window functions.

## Lab SQL
```sql
DROP TEMPORARY TABLE IF EXISTS order_window_demo;
CREATE TEMPORARY TABLE order_window_demo (
  order_id BIGINT PRIMARY KEY, customer_id BIGINT NOT NULL,
  placed_at DATETIME NOT NULL, total DECIMAL(12,2) NOT NULL
);
INSERT INTO order_window_demo VALUES
  (1,10,''2026-11-14 09:00:00'',25.00),
  (2,10,''2026-11-14 09:00:00'',10.00),
  (3,10,''2026-11-14 10:00:00'',5.00),
  (4,20,''2026-11-14 11:00:00'',7.50);

SELECT customer_id, order_id, placed_at, total,
       ROW_NUMBER() OVER (
         PARTITION BY customer_id
         ORDER BY placed_at DESC, order_id DESC
       ) AS newest_rank,
       SUM(total) OVER (
         PARTITION BY customer_id
         ORDER BY placed_at, order_id
         ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
       ) AS running_total
FROM order_window_demo
ORDER BY customer_id, placed_at, order_id;
```

## Guided procedure
1. Run the query on a dataset with multiple orders per customer.
2. Add two rows with identical timestamps and verify the order_id tie-breaker.
3. Remove the explicit ROWS frame and compare peer behavior.
4. Wrap the query in a CTE and filter `newest_rank = 1`.
5. Compare the row count with a GROUP BY version and explain why a window keeps detail rows.

## Challenge
Create a leaderboard showing each user’s latest completed attempt, best score, rank within a topic and running completion count. Define ties, NULL scores and frame boundaries explicitly.

## Evidence to capture
Record server version, SQL mode, storage engine, schema setup, exact statements, rows affected, result sets, warnings, errors and transaction cleanup. Use a disposable MySQL 8.4 schema; do not experiment with destructive statements on production data.

## Dialect and safety boundary
Window ordering and output ordering are separate. A tie without a unique tie-breaker can yield nondeterministic ranking. Default frames can produce peer-aware behavior that differs from a physical row-by-row running total. Window functions are evaluated after WHERE/GROUP BY/HAVING and cannot generally be referenced in WHERE at the same query level; use a derived table or CTE to filter their result.

## Common mistakes
- Using ROW_NUMBER without a deterministic tie-breaker when stable ranking is required.
- Confusing PARTITION BY with GROUP BY; a window preserves row count.
- Omitting an explicit frame when row-by-row cumulative behavior is required.
- Expecting window results to be available in WHERE at the same query level.

## Verification gates
Status: DRAFT
- Publication: NOT_PUBLISHED
- Independent editorial review: PENDING_INDEPENDENT_REVIEW
- MySQL trusted-runner execution: PENDING_TRUSTED_RUNNER
- Live MySQL 8.4/Flyway migration rehearsal: PENDING_MYSQL_FLYWAY

## Source sections checked
- [MySQL 8.4 Reference Manual — Window Function Descriptions](https://dev.mysql.com/doc/refman/8.4/en/window-function-descriptions.html) — 14.20.1 Window Function Descriptions; ranking, navigation and value functions.
- [MySQL 8.4 Reference Manual — Window Function Concepts and Syntax](https://dev.mysql.com/doc/refman/8.4/en/window-functions-usage.html) — 14.20.2 Window Function Concepts and Syntax; OVER, PARTITION BY, ORDER BY and evaluation order.
- [MySQL 8.4 Reference Manual — Window Function Frame Specification](https://dev.mysql.com/doc/refman/8.4/en/window-functions-frames.html) — 14.20.3 Window Function Frame Specification; ROWS and RANGE frame boundaries.
- [MySQL 8.4 Reference Manual — Named Windows](https://dev.mysql.com/doc/refman/8.4/en/window-functions-named-windows.html) — 14.20.4 Named Windows; WINDOW clause and reuse.

Source edition: MySQL 8.4 Reference Manual; MySQL 8.4.13 documentation snapshot; SQL behavior labelled as MySQL-specific where required. Sources opened and mapped: 2026-11-15. Source mapping is not independent editorial approval. SQL examples have not been executed in this environment.
',
    x.status='DRAFT', x.review_status='DRAFT'
WHERE l.slug='sql' AND t.slug='window-functions-and-analytical-queries' AND x.slug='window-functions-and-analytical-queries-practical-lab' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='MySQL 8.4 Reference Manual — Window Function Descriptions', s.source_url='https://dev.mysql.com/doc/refman/8.4/en/window-function-descriptions.html', s.source_section_hint='14.20.1 Window Function Descriptions; ranking, navigation and value functions',
    s.source_version='MySQL 8.4', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='TUTORIAL' AND s.content_id=(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug='sql') AND slug='window-functions-and-analytical-queries-practical-lab')
  AND s.source_url='https://dev.mysql.com/doc/refman/8.4/en/';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Window functions and analytical queries — MySQL 8.4 interview',
    x.question_text='How do window functions differ from GROUP BY, and why should frame and ordering rules be explicit?',
    x.short_answer='GROUP BY collapses rows into one result per group; window functions calculate across a partition while preserving detail rows. PARTITION BY groups rows, ORDER BY defines window sequence and the frame specifies which rows contribute to frame-sensitive calculations.',
    x.detailed_answer='A ranking function can number detail rows within a partition, while aggregate windows can calculate running or rolling measures. The window order does not guarantee final output order, so the outer query still needs ORDER BY. For deterministic ranking, add a unique tie-breaker. Explicit ROWS frames prevent ambiguity when a row-by-row running total is intended. Filter window output in an outer query or CTE.

## SQL to reason about
```sql
DROP TEMPORARY TABLE IF EXISTS order_window_demo;
CREATE TEMPORARY TABLE order_window_demo (
  order_id BIGINT PRIMARY KEY, customer_id BIGINT NOT NULL,
  placed_at DATETIME NOT NULL, total DECIMAL(12,2) NOT NULL
);
INSERT INTO order_window_demo VALUES
  (1,10,''2026-11-14 09:00:00'',25.00),
  (2,10,''2026-11-14 09:00:00'',10.00),
  (3,10,''2026-11-14 10:00:00'',5.00),
  (4,20,''2026-11-14 11:00:00'',7.50);

SELECT customer_id, order_id, placed_at, total,
       ROW_NUMBER() OVER (
         PARTITION BY customer_id
         ORDER BY placed_at DESC, order_id DESC
       ) AS newest_rank,
       SUM(total) OVER (
         PARTITION BY customer_id
         ORDER BY placed_at, order_id
         ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
       ) AS running_total
FROM order_window_demo
ORDER BY customer_id, placed_at, order_id;
```

## Follow-up questions
1. Does a window function reduce row count?
2. What is the difference between ROW_NUMBER and RANK?
3. Why is a unique tie-breaker important?
4. How does ROWS differ conceptually from RANGE?

## Evaluation rubric
A strong answer names the MySQL 8.4 dialect/version, explains the logical behavior, identifies a concrete failure/concurrency/NULL boundary, and proposes a test that distinguishes a correct design from an unsafe one.

## Dialect and safety boundary
Window ordering and output ordering are separate. A tie without a unique tie-breaker can yield nondeterministic ranking. Default frames can produce peer-aware behavior that differs from a physical row-by-row running total. Window functions are evaluated after WHERE/GROUP BY/HAVING and cannot generally be referenced in WHERE at the same query level; use a derived table or CTE to filter their result.

## Common mistakes
- Using ROW_NUMBER without a deterministic tie-breaker when stable ranking is required.
- Confusing PARTITION BY with GROUP BY; a window preserves row count.
- Omitting an explicit frame when row-by-row cumulative behavior is required.
- Expecting window results to be available in WHERE at the same query level.

## Verification gates
Status: DRAFT
- Publication: NOT_PUBLISHED
- Independent editorial review: PENDING_INDEPENDENT_REVIEW
- MySQL trusted-runner execution: PENDING_TRUSTED_RUNNER
- Live MySQL 8.4/Flyway migration rehearsal: PENDING_MYSQL_FLYWAY

## Source sections checked
- [MySQL 8.4 Reference Manual — Window Function Descriptions](https://dev.mysql.com/doc/refman/8.4/en/window-function-descriptions.html) — 14.20.1 Window Function Descriptions; ranking, navigation and value functions.
- [MySQL 8.4 Reference Manual — Window Function Concepts and Syntax](https://dev.mysql.com/doc/refman/8.4/en/window-functions-usage.html) — 14.20.2 Window Function Concepts and Syntax; OVER, PARTITION BY, ORDER BY and evaluation order.
- [MySQL 8.4 Reference Manual — Window Function Frame Specification](https://dev.mysql.com/doc/refman/8.4/en/window-functions-frames.html) — 14.20.3 Window Function Frame Specification; ROWS and RANGE frame boundaries.
- [MySQL 8.4 Reference Manual — Named Windows](https://dev.mysql.com/doc/refman/8.4/en/window-functions-named-windows.html) — 14.20.4 Named Windows; WINDOW clause and reuse.

Source edition: MySQL 8.4 Reference Manual; MySQL 8.4.13 documentation snapshot; SQL behavior labelled as MySQL-specific where required. Sources opened and mapped: 2026-11-15. Source mapping is not independent editorial approval. SQL examples have not been executed in this environment.',
    x.code_example='```sql
DROP TEMPORARY TABLE IF EXISTS order_window_demo;
CREATE TEMPORARY TABLE order_window_demo (
  order_id BIGINT PRIMARY KEY, customer_id BIGINT NOT NULL,
  placed_at DATETIME NOT NULL, total DECIMAL(12,2) NOT NULL
);
INSERT INTO order_window_demo VALUES
  (1,10,''2026-11-14 09:00:00'',25.00),
  (2,10,''2026-11-14 09:00:00'',10.00),
  (3,10,''2026-11-14 10:00:00'',5.00),
  (4,20,''2026-11-14 11:00:00'',7.50);

SELECT customer_id, order_id, placed_at, total,
       ROW_NUMBER() OVER (
         PARTITION BY customer_id
         ORDER BY placed_at DESC, order_id DESC
       ) AS newest_rank,
       SUM(total) OVER (
         PARTITION BY customer_id
         ORDER BY placed_at, order_id
         ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
       ) AS running_total
FROM order_window_demo
ORDER BY customer_id, placed_at, order_id;
```',
    x.follow_up_questions='1. Does a window function reduce row count?
2. What is the difference between ROW_NUMBER and RANK?
3. Why is a unique tie-breaker important?
4. How does ROWS differ conceptually from RANGE?',
    x.status='DRAFT', x.review_status='DRAFT'
WHERE l.slug='sql' AND t.slug='window-functions-and-analytical-queries' AND x.slug='window-functions-and-analytical-queries-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='MySQL 8.4 Reference Manual — Window Function Descriptions', s.source_url='https://dev.mysql.com/doc/refman/8.4/en/window-function-descriptions.html', s.source_section_hint='14.20.1 Window Function Descriptions; ranking, navigation and value functions',
    s.source_version='MySQL 8.4', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='INTERVIEW' AND s.content_id=(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug='sql') AND slug='window-functions-and-analytical-queries-interview')
  AND s.source_url='https://dev.mysql.com/doc/refman/8.4/en/';


-- Harmonize two earlier substantive SQL topics with the same explicit release gates and verified source-row metadata.
UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.content_markdown='# SELECT, projection, filtering and ordering in MySQL 8.4

## Purpose

A `SELECT` statement describes a result relation derived from one or more table expressions. Its select list determines the expressions returned; `FROM` supplies row sources; `WHERE` filters input rows; and `ORDER BY` requests a presentation order. `LIMIT` restricts how many rows are returned. These clauses have distinct jobs and should not be treated as interchangeable stages.

This article uses **MySQL 8.4** syntax. The broad relational ideas are shared by SQL systems, but details such as `LIMIT`, identifier rules, expression behavior, SQL modes and optimizer choices are dialect-specific.

## Logical model

For reasoning about a query, use this simplified logical model:

1. `FROM` and joins establish the row source.
2. `WHERE` removes rows whose predicate is not true. A predicate evaluating to `UNKNOWN` (for example, a comparison involving `NULL`) is not retained.
3. The select list computes the output expressions for the surviving rows.
4. `ORDER BY` requests a sort of the resulting rows.
5. `LIMIT` and `OFFSET` restrict the returned slice.

This is a reasoning model, not a promise about the physical execution order. MySQL''s optimizer may transform the plan while preserving the query''s required semantics.

## Projection and aliases

Projection is the selection of output columns or expressions. Prefer an explicit select list over `SELECT *` in application-facing queries: it makes the output contract visible, avoids accidental exposure of newly added columns, and reduces unnecessary data transfer.

```sql
SELECT order_id,
       customer_id,
       total_amount * 0.10 AS estimated_tax
FROM orders;
```

The alias `estimated_tax` names the output expression. Do not assume aliases are available in every clause: MySQL has clause-specific name-resolution rules. Keep expressions explicit when alias resolution could be ambiguous.

## Filtering

`WHERE` accepts predicates over input rows. Combine predicates deliberately with parentheses when mixing `AND` and `OR`:

```sql
SELECT order_id, total_amount
FROM orders
WHERE status = ''PAID''
  AND (total_amount >= 100.00 OR priority = ''EXPRESS'');
```

Use a parameterized statement in application code rather than concatenating untrusted values into SQL text. The SQL text above is a teaching query; the application must bind the status and threshold as parameters using its database driver.

`WHERE` is not the place for aggregate filtering. Conditions on grouped aggregate results belong in `HAVING` after grouping.

## Ordering and deterministic pagination

A result without `ORDER BY` has no guaranteed presentation order. If an application paginates, the ordering should be deterministic. Include a unique tie-breaker after the business sort key:

```sql
SELECT order_id, created_at, total_amount
FROM orders
WHERE customer_id = 42
ORDER BY created_at DESC, order_id DESC
LIMIT 20 OFFSET 0;
```

Ordering only by `created_at` is insufficient when multiple rows share the same timestamp. A unique final key makes ties deterministic for a fixed database state. Offset pagination can still shift when concurrent inserts or deletes occur; keyset pagination is often preferable for deep or frequently changing result sets.

MySQL''s `LIMIT` accepts nonnegative integer arguments. An offset is zero-based. Bind values through supported prepared-statement parameters rather than string concatenation.

## Worked fixture

The following disposable fixture demonstrates projection, filtering, a nullable field, a tie in the sort key and deterministic ordering. It uses a temporary table so the table is scoped to the connection.

```sql
CREATE TEMPORARY TABLE codivara_orders (
    order_id BIGINT PRIMARY KEY,
    customer_id BIGINT NOT NULL,
    status VARCHAR(16) NOT NULL,
    total_amount DECIMAL(10, 2) NOT NULL,
    shipped_at DATETIME NULL
);

INSERT INTO codivara_orders
    (order_id, customer_id, status, total_amount, shipped_at)
VALUES
    (101, 7, ''PAID'', 125.00, ''2026-01-10 09:00:00''),
    (102, 7, ''PAID'', 125.00, ''2026-01-10 09:00:00''),
    (103, 7, ''PENDING'', 80.00, NULL),
    (104, 8, ''PAID'', 210.00, ''2026-01-11 12:30:00'');

SELECT order_id,
       total_amount,
       total_amount * 0.10 AS estimated_tax
FROM codivara_orders
WHERE customer_id = 7
  AND status = ''PAID''
ORDER BY shipped_at DESC, order_id DESC
LIMIT 10;
```

Do not attach observed output until this exact script has been run against the pinned MySQL 8.4 server and the result bytes have been captured.

## Boundary conditions and common defects

- **No `ORDER BY`:** the server is free to return rows in any order. An index scan that appears stable in development is not an ordering contract.
- **Tied sort keys:** add a unique tie-breaker for stable pagination.
- **`NULL`:** `column = NULL` does not test for missing values. Use `IS NULL` or `IS NOT NULL`; comparisons involving `NULL` can evaluate to `UNKNOWN`.
- **Predicate precedence:** `AND` binds more tightly than `OR`; use parentheses to express the intended grouping.
- **Aggregate filtering:** use `HAVING` for predicates on aggregate results, not `WHERE`.
- **Large offsets:** high `OFFSET` values can require the server to find and discard many preceding rows. Measure the actual plan and consider keyset pagination.
- **Application security:** parameter binding protects values; identifiers and sort directions generally require an allow-list because they cannot be treated as ordinary value parameters.
- **Projection drift:** `SELECT *` can silently change an API''s returned shape when the table evolves.

## Design checklist

1. Name every returned column or expression explicitly.
2. Bind data values through the driver; never interpolate untrusted input.
3. Make `AND`/`OR` grouping explicit.
4. Distinguish `WHERE` from `HAVING`.
5. Add `ORDER BY` whenever row order matters.
6. Add a unique tie-breaker when paginating.
7. Test empty results, `NULL`, tied sort keys, minimum/maximum thresholds and invalid parameter values.
8. Inspect `EXPLAIN` on representative data before making performance claims.

Primary source: https://dev.mysql.com/doc/refman/8.4/en/

## Official MySQL 8.4 source locations

- [15.2.13 SELECT Statement](https://dev.mysql.com/doc/refman/8.4/en/select.html): select list, `FROM`, `WHERE`, `GROUP BY`, `HAVING`, `ORDER BY` and `LIMIT`.
- [14.4.2 Comparison Functions and Operators](https://dev.mysql.com/doc/refman/8.4/en/comparison-operators.html): comparison and NULL-safe operators.
- [5.3.4.6 Working with NULL Values](https://dev.mysql.com/doc/refman/8.4/en/working-with-null.html): NULL comparisons and `IS NULL` predicates.
- [10.8.1 Optimizing Queries with EXPLAIN](https://dev.mysql.com/doc/refman/8.4/en/using-explain.html): inspect optimizer plans rather than inferring execution from SQL text.

These official pages were opened during Session 1 source research. This is not independent editorial approval.

---

Status: DRAFT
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
', x.status='DRAFT', x.review_status='DRAFT'
WHERE l.slug='sql' AND t.slug='select-projection-filtering-and-ordering' AND x.slug='select-projection-filtering-and-ordering-reference' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='MySQL 8.4 Reference Manual — SELECT Statement', s.source_url='https://dev.mysql.com/doc/refman/8.4/en/select.html', s.source_section_hint='15.2.13 SELECT Statement; select list, FROM, WHERE, GROUP BY, HAVING, ORDER BY, LIMIT',
    s.source_version='MySQL 8.4', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='REFERENCE' AND s.content_id=(SELECT id FROM language_reference_articles WHERE language_id=(SELECT id FROM languages WHERE slug='sql') AND slug='select-projection-filtering-and-ordering-reference')
  AND s.source_url='https://dev.mysql.com/doc/refman/8.4/en/';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.content_markdown='# Practical lab: build a deterministic order-search query in MySQL 8.4

## Outcome

Build a parameter-ready query that returns only paid orders for one customer, calculates a derived value, handles tied timestamps deterministically and limits the result set. You will also identify why a query without a complete `ORDER BY` is not safe for pagination.

## Prerequisites and safety

- MySQL Server 8.4 and a MySQL client or an approved SQL IDE.
- A disposable local schema/session. The lab creates only a `TEMPORARY` table; do not adapt it directly against production data.
- Use a fresh connection for a clean run. Temporary tables are connection-scoped.
- The statements below are candidate teaching SQL. Their output has not been runtime-verified in this checkpoint.

## Step 1 — Create a minimal fixture

```sql
CREATE TEMPORARY TABLE codivara_orders (
    order_id BIGINT PRIMARY KEY,
    customer_id BIGINT NOT NULL,
    status VARCHAR(16) NOT NULL,
    total_amount DECIMAL(10, 2) NOT NULL,
    shipped_at DATETIME NULL
);

INSERT INTO codivara_orders
    (order_id, customer_id, status, total_amount, shipped_at)
VALUES
    (101, 7, ''PAID'', 125.00, ''2026-01-10 09:00:00''),
    (102, 7, ''PAID'', 125.00, ''2026-01-10 09:00:00''),
    (103, 7, ''PENDING'', 80.00, NULL),
    (104, 8, ''PAID'', 210.00, ''2026-01-11 12:30:00'');
```

The primary key makes `order_id` unique. `shipped_at` is nullable so the fixture includes a missing timestamp. Two paid orders share the same timestamp so the lab can test tie-breaking.

## Step 2 — Project only the required values

```sql
SELECT order_id,
       total_amount,
       total_amount * 0.10 AS estimated_tax
FROM codivara_orders;
```

Inspect the output columns. `estimated_tax` is an expression, not a stored column. The query deliberately avoids `SELECT *`, so adding a fixture column will not silently expand the result shape.

## Step 3 — Filter input rows

```sql
SELECT order_id, total_amount
FROM codivara_orders
WHERE customer_id = 7
  AND status = ''PAID'';
```

The pending order and the other customer''s order should not satisfy both predicates. In application code, replace literal values with bound parameters supplied by the database driver. Do not build the SQL by concatenating a customer-supplied value.

## Step 4 — Make ordering deterministic

```sql
SELECT order_id, total_amount, shipped_at
FROM codivara_orders
WHERE customer_id = 7
  AND status = ''PAID''
ORDER BY shipped_at DESC, order_id DESC
LIMIT 10 OFFSET 0;
```

The timestamp alone is not unique in this fixture. `order_id` is a unique tie-breaker. Remove `order_id` from `ORDER BY` and repeat the query: the database is not required to preserve a stable order among equal timestamps. Do not treat one observed order as a guarantee.

## Step 5 — Investigate boundaries

Run each query independently and record the actual result or diagnostic from the pinned MySQL server:

```sql
-- Empty-result boundary
SELECT order_id
FROM codivara_orders
WHERE customer_id = -1
ORDER BY order_id;

-- NULL boundary: IS NULL is the intended predicate
SELECT order_id
FROM codivara_orders
WHERE shipped_at IS NULL
ORDER BY order_id;

-- Deliberately incorrect NULL comparison: inspect why this does not match NULL rows
SELECT order_id
FROM codivara_orders
WHERE shipped_at = NULL;

-- OR/AND precedence: compare with and without explicit parentheses
SELECT order_id
FROM codivara_orders
WHERE customer_id = 7 AND status = ''PAID'' OR total_amount >= 200;

SELECT order_id
FROM codivara_orders
WHERE customer_id = 7 AND (status = ''PAID'' OR total_amount >= 200);
```

Do not infer the exact output from this text. Capture the actual rows and diagnostics after executing on the pinned MySQL 8.4 build.

## Step 6 — Add a plan investigation

```sql
EXPLAIN
SELECT order_id, total_amount, shipped_at
FROM codivara_orders
WHERE customer_id = 7
  AND status = ''PAID''
ORDER BY shipped_at DESC, order_id DESC
LIMIT 10;
```

Explain what the plan reports for the temporary fixture, but do not claim that a plan on four rows predicts production performance. A meaningful performance investigation requires representative cardinality, distribution, indexes, server configuration and repeated measurements.

## Exercises

1. Add an `order_id` above the current range with the same `shipped_at` timestamp. Explain why the tie-breaker determines the relative order.
2. Add a paid order with `shipped_at = NULL`. Check MySQL''s NULL ordering behavior and decide whether the product requirement needs an explicit NULL-ordering expression.
3. Replace offset pagination with keyset pagination using the last `(shipped_at, order_id)` pair from the previous page. Define how the query should behave when the cursor timestamp is NULL before writing the predicate.
4. In a driver-based application, parameterize `customer_id`, status and the amount threshold. Explain why an `ORDER BY` column name selected by a user must be mapped through an allow-list rather than inserted as an ordinary parameter.

## Verification record required before publication

- Run the exact SQL bytes against a clean MySQL 8.4 instance.
- Record server version, SQL mode, storage engine, command/client, stdout, stderr, diagnostics and exit status.
- Capture and hash the exact source and output bytes.
- Include normal, empty, NULL, tied-sort-key and deliberate-error cases.
- Attach trusted-runner identity and a passing result for the exact code hash.
- Obtain independent editorial review of the tutorial''s correctness and pedagogical clarity.

## Sources

- [15.2.13 SELECT Statement](https://dev.mysql.com/doc/refman/8.4/en/select.html)
- [5.3.4.6 Working with NULL Values](https://dev.mysql.com/doc/refman/8.4/en/working-with-null.html)
- [14.4.2 Comparison Functions and Operators](https://dev.mysql.com/doc/refman/8.4/en/comparison-operators.html)
- [10.8.1 Optimizing Queries with EXPLAIN](https://dev.mysql.com/doc/refman/8.4/en/using-explain.html)

---

Status: DRAFT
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
', x.status='DRAFT', x.review_status='DRAFT'
WHERE l.slug='sql' AND t.slug='select-projection-filtering-and-ordering' AND x.slug='select-projection-filtering-and-ordering-practical-lab' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='MySQL 8.4 Reference Manual — SELECT Statement', s.source_url='https://dev.mysql.com/doc/refman/8.4/en/select.html', s.source_section_hint='15.2.13 SELECT Statement; select list, FROM, WHERE, GROUP BY, HAVING, ORDER BY, LIMIT',
    s.source_version='MySQL 8.4', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='TUTORIAL' AND s.content_id=(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug='sql') AND slug='select-projection-filtering-and-ordering-practical-lab')
  AND s.source_url='https://dev.mysql.com/doc/refman/8.4/en/';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.question_text='An API returns a customer''s paid orders, sorted by shipment time, and exposes page-based pagination. The implementation currently uses `SELECT *`, filters with a mixture of `AND` and `OR`, and orders only by `shipped_at`. Explain the correctness and maintainability risks, then propose a safer MySQL 8.4 query and a test strategy.

## Interview-ready answer

Use an explicit select list, parameterized predicates with deliberate parentheses, and a deterministic `ORDER BY` that ends with a unique key. Add `LIMIT` only after defining the sort order. Handle `NULL` with `IS NULL`/`IS NOT NULL`, not `= NULL`. For frequently changing datasets or deep pages, evaluate keyset pagination rather than relying on large offsets. Validate the plan with `EXPLAIN` on representative data; do not infer performance from query syntax alone.',
    x.short_answer='### 1. Define the output contract',
    x.detailed_answer='### 1. Define the output contract

`SELECT *` couples the API response to the table''s current physical columns. A schema change can expose an unintended field, increase payload size or alter the response shape. Explicit projection makes the returned fields and calculated expressions reviewable.

### 2. Make filtering logic unambiguous

SQL evaluates `AND` more tightly than `OR`. A predicate such as `customer_id = ? AND status = ''PAID'' OR total_amount >= ?` is grouped as `(customer_id = ? AND status = ''PAID'') OR total_amount >= ?`. That can include expensive orders belonging to other customers. If the requirement is “this customer and (paid or above threshold),” write the parentheses explicitly. Bind values through the database driver; do not interpolate them into SQL text.

### 3. Require a total order for pagination

Ordering only by `shipped_at` leaves rows with equal timestamps tied. The server can return tied rows in either relative order, and offset pages can then duplicate or omit rows between requests. Add a unique tie-breaker such as `order_id`:

```sql
SELECT order_id, shipped_at, total_amount
FROM orders
WHERE customer_id = ?
  AND status = ?
ORDER BY shipped_at DESC, order_id DESC
LIMIT ? OFFSET ?;
```

This gives a deterministic order for a fixed database state. It does not make offset pagination immune to concurrent inserts/deletes. For deep pages or rapidly changing data, define a keyset cursor containing the complete ordering key. NULL ordering must be part of that cursor design; do not assume a nullable timestamp behaves like a non-null value.

### 4. Distinguish SQL semantics from optimizer behavior

`WHERE` filters rows; `ORDER BY` requests presentation order; `LIMIT` restricts the returned slice. The optimizer can choose a different physical plan while preserving semantics. Use `EXPLAIN` to inspect the chosen plan. Index design must account for predicate columns, ordering, selectivity, write overhead and actual workload; adding every conceivable index is not a sound optimization strategy.

### 5. Handle NULL explicitly

`NULL` represents an unknown/missing value. Ordinary comparisons with it do not produce true/false in the same way as ordinary values. Use `IS NULL` or `IS NOT NULL` for null tests. If the API must place undated orders last, encode and test that rule explicitly rather than relying on an accidental default ordering assumption.

## Example review checklist

- Is every returned field intentional?
- Are values bound as parameters?
- Are mixed `AND`/`OR` conditions parenthesized to match the business rule?
- Is the sort order complete and deterministic?
- Is there a defined NULL policy?
- Is pagination correct under concurrent writes?
- Does the index strategy have evidence from representative plans and measurements?

## Follow-up questions

1. Why does `ORDER BY created_at` alone fail to define a total order when timestamps can collide?
2. What is the difference between a deterministic sort for one database snapshot and stable pagination across concurrent writes?
3. Why can a placeholder bind a value but generally cannot stand in for a column identifier or `ASC`/`DESC` keyword?
4. What happens when `shipped_at = NULL` is used in a `WHERE` predicate, and what predicate should replace it?
5. How would you design a keyset cursor when the first ordering column is nullable?
6. What evidence would you collect before adding a composite index?

## Interviewer intent

The question tests whether the candidate can reason about result shape, predicate precedence, NULL semantics, ordering guarantees, pagination consistency and evidence-based optimization. It is a scenario-based assessment, not a claim that a particular employer asks this exact question.

## Source references

- [15.2.13 SELECT Statement](https://dev.mysql.com/doc/refman/8.4/en/select.html)
- [5.3.4.6 Working with NULL Values](https://dev.mysql.com/doc/refman/8.4/en/working-with-null.html)
- [14.4.2 Comparison Functions and Operators](https://dev.mysql.com/doc/refman/8.4/en/comparison-operators.html)
- [10.8.1 Optimizing Queries with EXPLAIN](https://dev.mysql.com/doc/refman/8.4/en/using-explain.html)

---

Status: DRAFT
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
- Source-section approval: PENDING independent review.',
    x.code_example='```sql
SELECT order_id, shipped_at, total_amount
FROM orders
WHERE customer_id = ?
  AND status = ?
ORDER BY shipped_at DESC, order_id DESC
LIMIT ? OFFSET ?;
```',
    x.follow_up_questions='1. Why does `ORDER BY created_at` alone fail to define a total order when timestamps can collide?
2. What is the difference between a deterministic sort for one database snapshot and stable pagination across concurrent writes?
3. Why can a placeholder bind a value but generally cannot stand in for a column identifier or `ASC`/`DESC` keyword?
4. What happens when `shipped_at = NULL` is used in a `WHERE` predicate, and what predicate should replace it?
5. How would you design a keyset cursor when the first ordering column is nullable?
6. What evidence would you collect before adding a composite index?

## Interviewer intent

The question tests whether the candidate can reason about result shape, predicate precedence, NULL semantics, ordering guarantees, pagination consistency and evidence-based optimization. It is a scenario-based assessment, not a claim that a particular employer asks this exact question.

## Source references

- [15.2.13 SELECT Statement](https://dev.mysql.com/doc/refman/8.4/en/select.html)
- [5.3.4.6 Working with NULL Values](https://dev.mysql.com/doc/refman/8.4/en/working-with-null.html)
- [14.4.2 Comparison Functions and Operators](https://dev.mysql.com/doc/refman/8.4/en/comparison-operators.html)
- [10.8.1 Optimizing Queries with EXPLAIN](https://dev.mysql.com/doc/refman/8.4/en/using-explain.html)

---

Status: DRAFT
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
- Source-section approval: PENDING independent review.', x.status='DRAFT', x.review_status='DRAFT'
WHERE l.slug='sql' AND t.slug='select-projection-filtering-and-ordering' AND x.slug='select-projection-filtering-and-ordering-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='MySQL 8.4 Reference Manual — SELECT Statement', s.source_url='https://dev.mysql.com/doc/refman/8.4/en/select.html', s.source_section_hint='15.2.13 SELECT Statement; select list, FROM, WHERE, GROUP BY, HAVING, ORDER BY, LIMIT',
    s.source_version='MySQL 8.4', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='INTERVIEW' AND s.content_id=(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug='sql') AND slug='select-projection-filtering-and-ordering-interview')
  AND s.source_url='https://dev.mysql.com/doc/refman/8.4/en/';

UPDATE language_reference_articles x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.content_markdown='# NULL semantics and three-valued logic in MySQL 8.4

## Meaning of NULL

`NULL` represents a missing or unknown value; it is not the same as numeric zero, an empty string or a false Boolean value. In SQL predicate evaluation, a comparison involving `NULL` commonly yields `UNKNOWN` rather than `TRUE` or `FALSE`. A `WHERE` clause retains only rows for which its predicate is true, so both false and unknown rows are filtered out.

This article describes MySQL 8.4 behavior. The SQL three-valued-logic model is broadly shared, but operators such as MySQL''s NULL-safe equality operator `<=>`, coercion rules and type-specific details must be treated as dialect-specific.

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
VALUES (1, ''a@example.test'', TRUE),
       (2, NULL, TRUE),
       (3, '''', FALSE),
       (4, ''d@example.test'', FALSE);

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

- Treating `NULL`, `0`, `FALSE` and `''''` as interchangeable.
- Using `= NULL` or `<> NULL` instead of `IS NULL`/`IS NOT NULL`.
- Assuming `NOT IN` is safe when the subquery can return NULL.
- Using `COUNT(column)` when the intended metric is row count.
- Replacing missing values with a sentinel that is also a valid domain value.
- Assuming MySQL''s `<=>` operator is portable SQL.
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
', x.status='DRAFT', x.review_status='DRAFT'
WHERE l.slug='sql' AND t.slug='null-semantics-and-three-valued-logic' AND x.slug='null-semantics-and-three-valued-logic-reference' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='MySQL 8.4 Reference Manual — Working with NULL Values', s.source_url='https://dev.mysql.com/doc/refman/8.4/en/working-with-null.html', s.source_section_hint='5.3.4.6 Working with NULL Values; IS NULL, IS NOT NULL, comparisons and GROUP BY behavior',
    s.source_version='MySQL 8.4', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='REFERENCE' AND s.content_id=(SELECT id FROM language_reference_articles WHERE language_id=(SELECT id FROM languages WHERE slug='sql') AND slug='null-semantics-and-three-valued-logic-reference')
  AND s.source_url='https://dev.mysql.com/doc/refman/8.4/en/';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.content_markdown='# Practical lab: diagnose NULL behavior in MySQL 8.4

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
VALUES (1, ''a@example.test'', TRUE),
       (2, NULL, TRUE),
       (3, '''', FALSE),
       (4, ''d@example.test'', FALSE);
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

## Step 6 — Test MySQL''s NULL-safe equality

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
4. Decide whether `COALESCE(email, ''unknown'')` is safe for a reporting export if `''unknown''` is also a possible real email value. Propose a representation that preserves the distinction.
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
', x.status='DRAFT', x.review_status='DRAFT'
WHERE l.slug='sql' AND t.slug='null-semantics-and-three-valued-logic' AND x.slug='null-semantics-and-three-valued-logic-practical-lab' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='MySQL 8.4 Reference Manual — Working with NULL Values', s.source_url='https://dev.mysql.com/doc/refman/8.4/en/working-with-null.html', s.source_section_hint='5.3.4.6 Working with NULL Values; IS NULL, IS NOT NULL, comparisons and GROUP BY behavior',
    s.source_version='MySQL 8.4', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='TUTORIAL' AND s.content_id=(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug='sql') AND slug='null-semantics-and-three-valued-logic-practical-lab')
  AND s.source_url='https://dev.mysql.com/doc/refman/8.4/en/';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.question_text='A customer table contains nullable email addresses. A developer uses `email = NULL` to find missing addresses and uses `customer_id NOT IN (SELECT customer_id FROM blocked_customers)` to exclude blocked customers. The subquery can contain NULL. Explain both defects and propose safer queries and tests.

## Interview-ready answer

Use `IS NULL` to test for missing values; ordinary equality with NULL evaluates to UNKNOWN, not TRUE. SQL predicates use TRUE, FALSE and UNKNOWN, and WHERE retains only TRUE rows. A NULL in a `NOT IN` result can make nonmatching comparisons UNKNOWN, unexpectedly filtering rows. Use `NOT EXISTS` with a carefully defined correlation and explicit business rules for nullable keys. Distinguish `COUNT(*)` from `COUNT(nullable_column)`, and label MySQL''s `<=>` as a dialect-specific NULL-safe equality operator.',
    x.short_answer='### 1. NULL is not an ordinary value',
    x.detailed_answer='### 1. NULL is not an ordinary value

NULL represents a missing or unknown value. It is not interchangeable with zero, false or an empty string. A comparison such as `email = NULL` does not evaluate to TRUE for a NULL email; it evaluates to UNKNOWN. Therefore the correct predicate for missing emails is `email IS NULL`.

### 2. SQL predicates use three truth values

For ordinary comparisons, the result can be TRUE, FALSE or UNKNOWN. Negating UNKNOWN leaves UNKNOWN. WHERE keeps rows only when the predicate is TRUE, so UNKNOWN rows are not selected. This affects compound predicates, negation and anti-join patterns.

### 3. Why NOT IN can surprise

`NOT IN` is conceptually a conjunction of inequality comparisons. If the list/subquery contains NULL, a candidate value that does not match any non-NULL value still has an UNKNOWN comparison with NULL. The overall predicate can therefore be UNKNOWN instead of TRUE. This is a common reason an apparently valid anti-join returns no rows or fewer rows than expected.

A correlated `NOT EXISTS` expresses the absence of a matching row without using the nullable subquery result as a list of values:

```sql
SELECT c.customer_id
FROM customers AS c
WHERE NOT EXISTS (
    SELECT 1
    FROM blocked_customers AS b
    WHERE b.customer_id = c.customer_id
);
```

The author still must define what a NULL key means. If both sides can contain NULL and NULL should count as a match, ordinary equality in the correlation is not sufficient; the intended null-matching rule must be explicit. Do not silently change semantics by swapping operators.

### 4. Aggregates have different counting rules

`COUNT(*)` counts rows. `COUNT(email)` counts non-NULL email values. `COUNT(DISTINCT email)` counts distinct non-NULL email values. MySQL documents that aggregate functions generally ignore NULL arguments. The selected aggregate must match the metric being reported.

### 5. MySQL-specific operator

MySQL''s `<=>` is NULL-safe equality: it treats two NULL operands as equal and a NULL/non-NULL pair as unequal. It is useful in MySQL-specific code, but `IS NULL` is clearer for a simple null test and more portable across SQL implementations.

## Follow-up questions

1. Why does `NULL = NULL` not evaluate to TRUE under ordinary SQL equality?
2. Why does `NOT UNKNOWN` remain UNKNOWN?
3. When can `NOT IN` and `NOT EXISTS` produce different results?
4. If both join keys are nullable, what exact business rule determines whether NULL should match NULL?
5. Why can `COUNT(*)` and `COUNT(column)` return different values?
6. What portability issue arises if an application uses MySQL''s `<=>` operator?

## Interviewer intent

Tests precise reasoning about NULL semantics, three-valued logic, anti-join correctness, aggregate counting and dialect portability. It is a scenario-based question and is not attributed to a named employer.

## Sources

- [5.3.4.6 Working with NULL Values](https://dev.mysql.com/doc/refman/8.4/en/working-with-null.html)
- [14.4.2 Comparison Functions and Operators](https://dev.mysql.com/doc/refman/8.4/en/comparison-operators.html)
- [14.19.1 Aggregate Function Descriptions](https://dev.mysql.com/doc/refman/8.4/en/aggregate-functions.html)

---

Status: DRAFT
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
- Source-section approval: PENDING independent review.',
    x.code_example='```sql
SELECT c.customer_id
FROM customers AS c
WHERE NOT EXISTS (
    SELECT 1
    FROM blocked_customers AS b
    WHERE b.customer_id = c.customer_id
);
```',
    x.follow_up_questions='1. Why does `NULL = NULL` not evaluate to TRUE under ordinary SQL equality?
2. Why does `NOT UNKNOWN` remain UNKNOWN?
3. When can `NOT IN` and `NOT EXISTS` produce different results?
4. If both join keys are nullable, what exact business rule determines whether NULL should match NULL?
5. Why can `COUNT(*)` and `COUNT(column)` return different values?
6. What portability issue arises if an application uses MySQL''s `<=>` operator?

## Interviewer intent

Tests precise reasoning about NULL semantics, three-valued logic, anti-join correctness, aggregate counting and dialect portability. It is a scenario-based question and is not attributed to a named employer.

## Sources

- [5.3.4.6 Working with NULL Values](https://dev.mysql.com/doc/refman/8.4/en/working-with-null.html)
- [14.4.2 Comparison Functions and Operators](https://dev.mysql.com/doc/refman/8.4/en/comparison-operators.html)
- [14.19.1 Aggregate Function Descriptions](https://dev.mysql.com/doc/refman/8.4/en/aggregate-functions.html)

---

Status: DRAFT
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
- Source-section approval: PENDING independent review.', x.status='DRAFT', x.review_status='DRAFT'
WHERE l.slug='sql' AND t.slug='null-semantics-and-three-valued-logic' AND x.slug='null-semantics-and-three-valued-logic-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='MySQL 8.4 Reference Manual — Working with NULL Values', s.source_url='https://dev.mysql.com/doc/refman/8.4/en/working-with-null.html', s.source_section_hint='5.3.4.6 Working with NULL Values; IS NULL, IS NOT NULL, comparisons and GROUP BY behavior',
    s.source_version='MySQL 8.4', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='INTERVIEW' AND s.content_id=(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug='sql') AND slug='null-semantics-and-three-valued-logic-interview')
  AND s.source_url='https://dev.mysql.com/doc/refman/8.4/en/';
