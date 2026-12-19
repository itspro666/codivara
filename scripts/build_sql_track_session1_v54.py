#!/usr/bin/env python3
"""Author remaining MySQL 8.4 SQL DRAFT topics and UPDATE-only V42 migration."""
from __future__ import annotations
import hashlib,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
LIB=ROOT/'content/library/sql'
MAP=ROOT/'content/sql-track-source-mapping-v1.json'
CAT=ROOT/'content/source-catalogue.json'
ACCESS='2026-11-15'
EDITION='MySQL 8.4 Reference Manual; MySQL 8.4.13 documentation snapshot; SQL behavior labelled as MySQL-specific where required'

T={
'relational-model-tables-and-sql-dialects':{
'concept':'Relational schemas describe relations as tables with rows and columns, but practical SQL engines also expose constraints, types, indexes, collations and vendor-specific behavior. SQL result sets commonly use bag semantics: duplicate rows can remain unless a distinct operation is requested. Portability requires identifying the dialect and testing semantics, not merely avoiding unfamiliar keywords.',
'example':"CREATE TEMPORARY TABLE product_demo (\n  product_id BIGINT PRIMARY KEY,\n  sku VARCHAR(32) NOT NULL UNIQUE,\n  active BOOLEAN NOT NULL DEFAULT TRUE,\n  price DECIMAL(10,2) NOT NULL CHECK (price >= 0)\n) ENGINE=InnoDB;\n\nINSERT INTO product_demo (product_id, sku, active, price) VALUES\n  (1, 'SKU-001', TRUE, 19.90),\n  (2, 'SKU-002', TRUE, 25.00);\n\nSELECT sku, price FROM product_demo WHERE active = TRUE ORDER BY sku;",
'why':'The primary key provides row identity, the unique key protects SKU uniqueness, NOT NULL and CHECK constrain values, and the query declares a deterministic order. The table is temporary to keep the lab isolated from permanent schemas.',
'boundary':'SQL tables have no intrinsic presentation order. A SELECT without ORDER BY may return rows in any order. Numeric precision, collation, JSON behavior, CHECK enforcement, identity generation and transaction semantics can differ across database products and versions. This example is MySQL 8.4, not universal SQL.',
'mistakes':['Assuming rows are returned in insertion or primary-key order without ORDER BY.','Treating SQL dialects as interchangeable when types, upserts, JSON and locking behavior differ.','Using floating-point columns for exact financial amounts.'],
'goal':'Model a small relation with database-enforced constraints and explain which semantics belong to MySQL 8.4.',
'prereq':'Tables, primary keys, data types and basic SELECT syntax.',
'steps':['Run the temporary-table example in a MySQL 8.4 session.','Attempt to insert a duplicate SKU and a negative price; inspect the constraint errors.','Run the SELECT without ORDER BY and explain why its observed order is not guaranteed.','Compare BOOLEAN, DECIMAL and VARCHAR choices with the application domain.','Identify one MySQL extension in the schema/query and state how another SQL engine would differ.'],
'exercise':'Design a tenant-scoped product table with stable identity, unique tenant/SKU pair, nonnegative price and explicit character set/collation. Document the exact MySQL 8.4 contract and a portability note for another engine.',
'question':'What is the difference between relational concepts and SQL dialect behavior, and why is an ORDER BY clause required for deterministic result ordering?',
'short':'Relational theory supplies logical concepts such as relations, attributes and keys; SQL engines implement additional typing, constraint, collation, transaction and query features. Without ORDER BY, row order is not guaranteed. Dialect and version are part of a reproducible query contract.',
'detailed':'A schema must encode identity and invariants rather than rely only on application checks. SQL commonly preserves duplicate result rows unless DISTINCT is requested. Physical storage order is not a presentation guarantee. MySQL syntax and behavior—such as data types, upsert forms, collations and InnoDB locking—must be labelled and tested against the declared server version.',
'follow':['What does bag semantics mean in SQL?','Does a primary key guarantee display order?','Why use DECIMAL rather than FLOAT for money?','Which features in this example are engine-specific?']},
'joins-set-operations-and-relationships':{
'concept':'A join combines row sources using a predicate or common column names. An INNER JOIN retains matched pairs; an outer join additionally preserves unmatched rows from one side. Predicate placement matters: a right-table condition in WHERE can eliminate NULL-extended rows and turn a LEFT JOIN into an effective inner filter. UNION combines result sets; UNION ALL preserves duplicates.',
'example':"CREATE TEMPORARY TABLE customer_demo (id INT PRIMARY KEY, name VARCHAR(40));\nCREATE TEMPORARY TABLE order_demo (id INT PRIMARY KEY, customer_id INT, status VARCHAR(12));\nINSERT INTO customer_demo VALUES (1,'Ari'),(2,'Mina'),(3,'Noor');\nINSERT INTO order_demo VALUES (10,1,'PAID'),(11,1,'VOID'),(12,2,'VOID');\n\nSELECT c.id, c.name, o.id AS paid_order_id\nFROM customer_demo AS c\nLEFT JOIN order_demo AS o\n  ON o.customer_id = c.id AND o.status = 'PAID'\nORDER BY c.id, o.id;",
"why":"The filter for paid orders belongs in ON when all customers must remain in the result. Customers with no paid order receive NULL in the order columns. Moving `o.status='PAID'` to WHERE rejects those rows because the predicate becomes UNKNOWN for the NULL-extended row.",
'boundary':'A join can multiply rows when the join key is not unique. Aggregating after an accidental many-to-many join can inflate totals. Verify cardinality, use constraints to express intended uniqueness, and pre-aggregate where necessary. UNION requires compatible column counts/types; UNION removes duplicates while UNION ALL does not.',
'mistakes':['Moving an optional-side predicate from ON to WHERE without considering outer-join preservation.','Assuming a foreign key guarantees one-to-one cardinality.','Using UNION when duplicate preservation is required or UNION ALL when deduplication is required.'],
'goal':'Predict join cardinality, preserve unmatched records correctly and select the intended set operator.',
'prereq':'Primary/foreign keys, NULL semantics and SELECT filtering.',
'steps':['Run the setup and LEFT JOIN query.','Move `o.status = \'PAID\'` into WHERE and compare the customer rows returned.','Add a second PAID order for one customer and observe one-to-many row multiplication.','Create a UNION and UNION ALL example with an overlapping row.','Inspect the foreign-key relationship and separately identify any uniqueness constraint needed for one-to-one cardinality.'],
'exercise':'Write a customer report that includes customers with no successful payments, counts successful payments without double-counting invoices, and returns a stable order. Include tests for zero, one and multiple matching rows.',
'question':'Why can moving a filter from the ON clause to WHERE change a LEFT JOIN result?',
'short':'A LEFT JOIN preserves unmatched left rows by adding NULLs for right-side columns. A right-side filter in WHERE runs after that NULL extension and may reject the unmatched rows. Keeping an optional-side matching condition in ON preserves those rows.',
'detailed':'The ON predicate defines which right-side rows match a left row. For a left row with no match, the database emits one row with NULL right-side columns. A WHERE predicate that requires a right-side value to be true removes that row. Cardinality must also be understood: joining to multiple matches yields multiple output rows, which can inflate aggregates unless the query groups or pre-aggregates at the correct grain.',
'follow':['When should UNION ALL be preferred?','What is a many-to-many join?','How can joins inflate aggregate totals?','Does a foreign key imply uniqueness on the referencing column?']},
'aggregate-functions-group-by-and-having':{
'concept':'Aggregate functions reduce sets of rows to summary values. GROUP BY partitions input rows into groups; HAVING filters groups after aggregation, while WHERE filters source rows before grouping. COUNT(*) counts rows; COUNT(expression) excludes rows where the expression is NULL. Under MySQL ONLY_FULL_GROUP_BY, nonaggregated selected expressions must be grouped or functionally dependent on grouped columns.',
'example':"CREATE TEMPORARY TABLE sales_demo (id INT PRIMARY KEY, region VARCHAR(16), amount DECIMAL(10,2), refunded_at DATETIME NULL);\nINSERT INTO sales_demo VALUES\n  (1,'NORTH',100.00,NULL),(2,'NORTH',50.00,NULL),\n  (3,'SOUTH',75.00,NULL),(4,'SOUTH',20.00,'2026-01-01 00:00:00');\n\nSELECT region, COUNT(*) AS row_count, COUNT(refunded_at) AS refunded_count,\n       SUM(amount) AS gross_amount\nFROM sales_demo\nWHERE amount > 0\nGROUP BY region\nHAVING SUM(amount) >= 100\nORDER BY region;",
'why':'WHERE reduces the input rows before grouping; COUNT(refunded_at) counts only non-NULL refund timestamps; HAVING evaluates the aggregate per region. The ORDER BY makes the presentation stable.',
'boundary':'An aggregate query must declare its grouping grain. Joining facts to a one-to-many dimension can duplicate facts before aggregation. NULL handling differs by aggregate; SUM over no non-NULL values can return NULL. Financial totals require appropriate DECIMAL scale and rounding policy.',
'mistakes':['Using HAVING as a substitute for row-level WHERE filters when no aggregate condition exists.','Selecting arbitrary nonaggregated columns while relying on permissive SQL modes.','Assuming COUNT(column) counts NULL values.'],
'goal':'Build aggregate queries with a clear grouping grain and correct NULL/filter semantics.',
'prereq':'SELECT, WHERE, joins, NULL and numeric types.',
'steps':['Run the sales example with ONLY_FULL_GROUP_BY enabled.','Compare COUNT(*) with COUNT(refunded_at).','Move the amount predicate to HAVING and explain the changed stage.','Join the sales rows to a multi-match table and detect duplicated fact amounts.','Test the empty-input case for COUNT and SUM.'],
'exercise':'Create a monthly revenue summary by tenant and currency. Exclude cancelled orders before grouping, compute paid and refunded counts, apply a revenue threshold with HAVING, and define how NULL amounts and currency rounding are handled.',
'question':'What is the difference between WHERE and HAVING, and how do COUNT(*) and COUNT(column) differ?',
'short':'WHERE filters rows before grouping; HAVING filters groups after aggregate calculations. COUNT(*) counts input rows, while COUNT(expression) counts rows where that expression is not NULL.',
'detailed':'Aggregation is correct only when the input rows have the intended grain. A join can duplicate facts and inflate SUM/COUNT. WHERE belongs to row-level filtering; HAVING belongs to aggregate conditions. MySQL SQL mode ONLY_FULL_GROUP_BY rejects ambiguous nonaggregated selected values unless grouping or functional dependency makes them deterministic.',
'follow':['What does ONLY_FULL_GROUP_BY protect against?','How does COUNT(DISTINCT value) behave?','Why can a many-to-many join inflate sums?','What does SUM return when no non-NULL values exist?']},
'subqueries-ctes-and-recursive-queries':{
'concept':'A subquery is a query nested in another SQL expression or table expression. Scalar subqueries return one column and at most one row; EXISTS tests whether a qualifying row exists; correlated subqueries refer to an outer query row. A common table expression (CTE) names a query expression for one statement. A recursive CTE uses an anchor member and recursive member and must have a termination condition.',
'example':"CREATE TEMPORARY TABLE employee_demo (id INT PRIMARY KEY, manager_id INT NULL, name VARCHAR(30));\nINSERT INTO employee_demo VALUES (1,NULL,'Ari'),(2,1,'Mina'),(3,1,'Noor'),(4,2,'Zed');\n\nWITH RECURSIVE org AS (\n  SELECT id, manager_id, name, 0 AS depth FROM employee_demo WHERE id = 1\n  UNION ALL\n  SELECT e.id, e.manager_id, e.name, o.depth + 1\n  FROM employee_demo AS e JOIN org AS o ON e.manager_id = o.id\n  WHERE o.depth < 20\n)\nSELECT id, manager_id, name, depth FROM org ORDER BY depth, id;",
'why':'The anchor selects the root employee. Each recursive step finds direct reports of rows already in the CTE and increases depth. The depth predicate is a safety bound; it is not a substitute for validating cycles or choosing a correct graph model.',
'boundary':'Recursive queries need termination and resource bounds. Cycles can cause repeated traversal until a configured recursion limit or an explicit cycle-prevention rule stops them. CTE materialization/merging and subquery optimization are optimizer decisions; do not infer execution cost solely from SQL shape.',
'mistakes':['Assuming every scalar subquery will return one row without enforcing uniqueness.', 'Writing recursion without a termination condition or cycle strategy.', 'Assuming a CTE is always materialized as a temporary table.'],
'goal':'Choose between scalar, EXISTS, correlated and CTE forms and write bounded recursive traversal.',
'prereq':'Joins, set operations, primary keys and hierarchical data.',
'steps':['Run the recursive CTE with the supplied sample hierarchy.','Add a second root and change the anchor selection.','Insert a cycle in a disposable test table and explain the recursion bound and duplicate risk.','Compare EXISTS with an equivalent join for existence-only filtering.','Use EXPLAIN to inspect the chosen plan rather than assuming CTE materialization.'],
'exercise':'Represent a category tree and return all descendants of one category with a depth column and explicit recursion bound. Define how the application prevents cycles and how it handles a category deleted during traversal.',
'question':'What are the anchor and recursive members of a recursive CTE, and why is termination essential?',
'short':'The anchor member seeds the initial rows. The recursive member derives the next rows from the current CTE result. A stopping predicate or engine recursion limit is essential to prevent unbounded expansion, especially when graph data can contain cycles.',
'detailed':'CTEs name query expressions and can improve readability. Recursive CTE evaluation repeatedly combines an anchor result with rows produced from the previous iteration according to the engine’s recursion rules. A correct hierarchy query needs stable keys, a deliberate traversal direction, termination bounds and a cycle policy. The optimizer may merge or materialize CTEs depending on the query and server version.',
'follow':['When is EXISTS clearer than a JOIN?','What happens when a scalar subquery returns multiple rows?','How do cycles affect recursive traversal?','Does WITH guarantee materialization?']},
'insert-update-delete-and-merge':{
'concept':'INSERT creates rows, UPDATE changes existing rows and DELETE removes rows. MySQL 8.4 does not provide a general MERGE statement. `INSERT ... ON DUPLICATE KEY UPDATE` is a MySQL upsert extension; `REPLACE` has delete-then-insert semantics and is not a portable synonym for MERGE. Use transactions and explicit predicates for multi-step changes.',
'example':"CREATE TEMPORARY TABLE daily_total_demo (day_key DATE PRIMARY KEY, amount DECIMAL(12,2) NOT NULL);\n\nINSERT INTO daily_total_demo (day_key, amount)\nVALUES ('2026-11-15', 12.50) AS incoming\nON DUPLICATE KEY UPDATE amount = daily_total_demo.amount + incoming.amount;\n\nUPDATE daily_total_demo SET amount = amount + 1.00 WHERE day_key = '2026-11-15';\nDELETE FROM daily_total_demo WHERE day_key < '2026-01-01';\nSELECT day_key, amount FROM daily_total_demo ORDER BY day_key;",
'why':'The primary key determines the duplicate-key conflict. The incoming row alias is used by MySQL’s upsert syntax, then a bounded UPDATE and DELETE demonstrate separate row-changing operations.',
'boundary':'Upsert behavior depends on the unique keys that conflict and can activate update triggers. REPLACE deletes conflicting rows before inserting a replacement, which can affect foreign keys, triggers and auto-increment values. Never issue an UPDATE or DELETE without a tested WHERE clause when a full-table change is not intended.',
'mistakes':['Claiming MySQL supports a general MERGE statement.','Treating REPLACE as a harmless update.','Using deprecated `VALUES(column)` references in newer MySQL examples instead of a row alias where appropriate.','Executing multi-step writes without a transaction or idempotency design.'],
'goal':'Select a safe MySQL 8.4 DML strategy and explain why its semantics are not generic MERGE semantics.',
'prereq':'Keys, constraints, transactions and basic INSERT/UPDATE/DELETE syntax.',
'steps':['Run the temporary-table example twice and observe the duplicate-key update.', 'Change the primary key and add a second unique key; inspect which conflict triggers the upsert.', 'Compare the documented REPLACE behavior with an UPDATE statement.', 'Run the DELETE in a transaction and verify rollback before committing.', 'Add a test for duplicate request delivery and define application idempotency.'],
'exercise':'Implement an idempotent daily usage upsert keyed by account and date. Define how concurrent requests, multiple unique constraints, audit triggers and transaction rollback affect the outcome.',
'question':'Does MySQL 8.4 support MERGE, and how is INSERT ... ON DUPLICATE KEY UPDATE different from REPLACE?',
'short':'MySQL 8.4 does not have a general MERGE statement. `INSERT ... ON DUPLICATE KEY UPDATE` inserts a row or updates the conflicting row; `REPLACE` deletes conflicting rows then inserts a new row, which can trigger different referential and trigger effects.',
'detailed':'The upsert path is driven by a primary or unique-key conflict. The update branch changes the existing row; its effect on columns and triggers must be designed deliberately. REPLACE is not an update alias: its delete-then-insert behavior can invoke delete/insert effects and interact with foreign keys. For safe service writes, use explicit transaction boundaries, bounded predicates, concurrency tests and idempotency keys.',
'follow':['What unique key controls an upsert conflict?','Why can REPLACE break foreign-key expectations?','How do you make a write endpoint idempotent?','Why should destructive DML be tested with rollback first?']},
'constraints-keys-and-data-integrity':{
'concept':'A primary key identifies each row; a unique constraint prevents duplicate candidate values; a foreign key enforces a referential relationship; NOT NULL rejects missing values; and CHECK constrains row values. Constraints are the final integrity boundary even when the application performs earlier validation. In MySQL, use an engine that supports the required constraint behavior and verify enforcement on the declared version.',
'example':"-- Run only in a disposable schema; these are persistent InnoDB tables because MySQL does not allow foreign keys on TEMPORARY tables.\nDROP TABLE IF EXISTS invoice_integrity_demo;\nDROP TABLE IF EXISTS customer_integrity_demo;\nCREATE TABLE customer_integrity_demo (\n  customer_id BIGINT PRIMARY KEY,\n  email VARCHAR(254) NOT NULL UNIQUE,\n  credit_limit DECIMAL(12,2) NOT NULL CHECK (credit_limit >= 0)\n) ENGINE=InnoDB;\n\nCREATE TABLE invoice_integrity_demo (\n  invoice_id BIGINT PRIMARY KEY,\n  customer_id BIGINT NOT NULL,\n  total DECIMAL(12,2) NOT NULL CHECK (total >= 0),\n  CONSTRAINT fk_invoice_customer FOREIGN KEY (customer_id)\n    REFERENCES customer_integrity_demo(customer_id) ON DELETE RESTRICT\n) ENGINE=InnoDB;\n\nINSERT INTO customer_integrity_demo VALUES (1, 'ari@example.test', 500.00);\nINSERT INTO invoice_integrity_demo VALUES (100, 1, 49.95);\nSELECT c.email, i.invoice_id, i.total FROM customer_integrity_demo c\nJOIN invoice_integrity_demo i ON i.customer_id = c.customer_id;",
'why':'The schema enforces unique customer email, nonnegative money-like values and an existing parent customer for each invoice. `ON DELETE RESTRICT` prevents removing a customer that still has referencing invoices.',
'boundary':'A CHECK condition that evaluates UNKNOWN due to NULL does not replace NOT NULL. MySQL 8.4 does not permit foreign-key constraints on TEMPORARY parent or child tables, so the lab uses ordinary InnoDB tables inside a disposable schema. Foreign-key actions and indexing requirements depend on engine and schema details. Disabling foreign_key_checks is not a normal data-fix mechanism; it can permit inconsistent data that must be separately validated.',
'mistakes':['Relying only on front-end validation instead of a database constraint.','Defining a foreign key on a MySQL TEMPORARY table; MySQL does not permit this.','Assuming CHECK implies NOT NULL.','Choosing ON DELETE CASCADE without considering historical/audit retention.','Assuming a foreign key automatically makes its child column unique.'],
'goal':'Place core data invariants in MySQL schema constraints and select referential actions deliberately.',
'prereq':'Relational keys, CREATE TABLE and transaction basics.',
'steps':['Select a disposable MySQL schema; the parent and child tables are regular InnoDB tables because MySQL TEMPORARY tables cannot define foreign keys.', 'Create both demo tables and insert valid customer and invoice rows.', 'Attempt a duplicate email, a negative total and an invoice for a missing customer.', 'Attempt to delete a customer with an invoice and inspect RESTRICT behavior.', 'Document the business policy behind each constraint and referential action.'],
'exercise':'Design order and order-item tables with tenant ownership, unique order numbers per tenant, nonnegative quantities/prices, required parent references and a deliberate deletion policy that preserves financial history.',
'question':'Why are database constraints required even when an application validates the same inputs?',
'short':'Application checks improve user feedback but can race or be bypassed by other writers. Constraints enforce invariants atomically at the database boundary. Primary/unique keys, foreign keys, NOT NULL and CHECK each protect different properties.',
'detailed':'A service can validate an email before insert, but concurrent requests can both pass the check; the unique constraint resolves the race. A foreign key prevents dangling child references, while CHECK protects row-local conditions and NOT NULL rejects missing values. Deletion actions must reflect retention and ownership rules, not convenience alone.',
'follow':['Can a CHECK constraint replace NOT NULL?','What happens on a foreign-key violation?','When is ON DELETE CASCADE appropriate?','Why does a uniqueness check in application code have a race?']},
'transactions-isolation-and-locking':{
'concept':'A transaction groups changes so they commit or roll back together. InnoDB provides transactional behavior and isolation levels with MVCC and locking. REPEATABLE READ is the default InnoDB isolation level in typical MySQL 8.4 configurations; exact reads and locks depend on statement type, index access and isolation. `SELECT ... FOR UPDATE` is a locking read used inside a transaction for rows to be updated.',
'example':"-- Run in a disposable schema so two sessions can test the same InnoDB row.\nDROP TABLE IF EXISTS inventory_lock_demo;\nCREATE TABLE inventory_lock_demo (\n  sku VARCHAR(32) PRIMARY KEY,\n  available INT NOT NULL CHECK (available >= 0)\n) ENGINE=InnoDB;\nINSERT INTO inventory_lock_demo VALUES ('SKU-001', 1);\n\nSTART TRANSACTION;\nSELECT available FROM inventory_lock_demo WHERE sku = 'SKU-001' FOR UPDATE;\nUPDATE inventory_lock_demo\nSET available = available - 1\nWHERE sku = 'SKU-001' AND available > 0;\n-- Read ROW_COUNT() immediately; ROLLBACK if it is not exactly 1.\nSELECT ROW_COUNT() AS rows_changed;\nCOMMIT;",
'why':'The locking read serializes competing writers for the selected inventory row under the transaction. The conditional UPDATE is an additional invariant check. The application should commit only when exactly one unit was reserved and roll back otherwise.',
'boundary':'Lock scope and contention depend on indexes, isolation level, predicates and access path. The lab uses a regular InnoDB table in a disposable schema so separate sessions contend on the same row; a TEMPORARY table is session-local and cannot demonstrate cross-session locking. Missing an appropriate index can broaden locking. Deadlocks are expected possibilities in concurrent systems and must be retried only with a bounded, idempotent transaction policy. DDL may cause implicit commits.',
'mistakes':['Assuming every SELECT sees the latest committed value regardless of isolation.','Running SELECT FOR UPDATE outside a transaction and assuming the lock remains.','Retrying deadlocks without limiting retries or ensuring idempotency.','Performing network calls while holding a database transaction open.'],
'goal':'Design a short transaction with a clear lock target, invariant check, rollback branch and retry policy.',
'prereq':'InnoDB, primary/secondary indexes, DML and concurrent requests.',
'steps':['Run the setup once in a disposable schema; keep the shared inventory_lock_demo table between sessions.','Start two sessions and attempt to reserve the final unit concurrently.','Inspect behavior with and without an index on the locking predicate.','Force a rollback and confirm the stock count is restored.','Capture a deadlock in a test environment and design a bounded retry with idempotency.'],
'exercise':'Implement an order reservation transaction that locks inventory in a consistent SKU order, decrements stock only when sufficient, persists the reservation and commits atomically. Define the error path and a safe deadlock retry strategy.',
'question':'What does SELECT ... FOR UPDATE do in an InnoDB transaction, and why do deadlocks still occur?',
'short':'It performs a locking read for rows selected by the query so competing transactions cannot modify them in conflicting ways until the transaction ends. Deadlocks can still occur when transactions acquire overlapping locks in different orders; applications need short transactions and bounded safe retries.',
'detailed':'Isolation governs visibility and locking governs conflicting operations. InnoDB uses MVCC for consistent reads and locks for writes/locking reads. The selected index and predicate influence the locked records/ranges. Keep transactions short, access shared resources in a consistent order, inspect deadlock reports and retry only transactions that can be safely replayed without duplicate external side effects.',
'follow':['What is the difference between a consistent read and a locking read?','How can an index change lock footprint?','What is a deadlock and how should applications react?','Why should external HTTP requests not occur inside a long transaction?']},
'indexes-query-plans-and-optimization':{
'concept':'An index is an access structure that can reduce rows examined or provide ordering, but it adds storage and write-maintenance cost. InnoDB secondary-index entries include the primary-key value. Composite indexes are generally most useful from their leftmost prefix; column order must align with selective predicates and required ordering. EXPLAIN shows the optimizer’s chosen plan, not a permanent promise.',
'example':"DROP TEMPORARY TABLE IF EXISTS order_plan_demo;\nCREATE TEMPORARY TABLE order_plan_demo (\n  id BIGINT PRIMARY KEY, tenant_id BIGINT NOT NULL,\n  status VARCHAR(16) NOT NULL, created_at DATETIME NOT NULL, total DECIMAL(12,2) NOT NULL,\n  KEY ix_tenant_status_created (tenant_id, status, created_at)\n) ENGINE=InnoDB;\nINSERT INTO order_plan_demo VALUES\n  (1,42,'PAID','2026-11-14 09:00:00',18.50),\n  (2,42,'PAID','2026-11-14 10:00:00',27.25),\n  (3,42,'VOID','2026-11-14 11:00:00',12.00),\n  (4,99,'PAID','2026-11-14 12:00:00',44.00);\n\nEXPLAIN\nSELECT id, total, created_at\nFROM order_plan_demo\nWHERE tenant_id = 42 AND status = 'PAID'\nORDER BY created_at DESC\nLIMIT 20;",
'why':'The composite index starts with the two equality predicates and includes the ordering column, giving the optimizer an access path that may reduce filtering and sorting work. The actual plan depends on data distribution, statistics, selectivity and chosen access direction.',
'boundary':'A plausible index can still be ignored when it is not selective or statistics are stale. Functions/casts on indexed columns can prevent straightforward range access. Leading wildcard LIKE patterns often cannot use a conventional B-tree prefix range. EXPLAIN ANALYZE executes the statement and should be used carefully on production workloads.',
'mistakes':['Adding indexes without measuring read/write workload and storage cost.','Ignoring column order in a composite index.','Treating EXPLAIN estimates as actual runtime measurements.','Using EXPLAIN ANALYZE on a query with side effects or expensive production impact without safeguards.'],
'goal':'Propose an index from a real query shape and validate it with optimizer evidence and workload metrics.',
'prereq':'B-tree indexes, WHERE, ORDER BY, cardinality and table statistics.',
'steps':['Create the example table and inspect EXPLAIN output.', 'Compare the plan before and after the composite index.', 'Test predicates that omit the leftmost tenant_id column.', 'Add realistic data volume and skew before drawing conclusions.', 'Record write overhead, storage cost and read latency in addition to estimated rows.'],
'exercise':'Tune a tenant-scoped order-history query. Compare candidate index orders, capture EXPLAIN and EXPLAIN ANALYZE in a disposable dataset, and document the trade-off between read latency and insert/update cost.',
'question':'How should a composite index be designed and verified in MySQL 8.4?',
'short':'Start from the query predicates and ordering, select a composite column order that supports the most useful leftmost prefix, then confirm with EXPLAIN and measured workloads. Indexes improve some reads but add space and write costs.',
'detailed':'A query plan depends on data distribution, statistics, selectivity and available access paths. Put equality columns and range/order columns in an order that matches actual query patterns, but verify rather than following simplistic recipes. Compare estimated and actual row counts, examine filesort/temporary-table use, and measure p95 latency, write amplification and index size on representative data.',
'follow':['What is the leftmost-prefix principle?','Why might the optimizer ignore an index?','What is the difference between EXPLAIN and EXPLAIN ANALYZE?','Why can too many indexes hurt writes?']},
'views-procedures-triggers-and-functions':{
'concept':'A view stores a query definition over base tables and can expose a stable projection; it does not automatically provide row-level authorization. MySQL views cannot use session TEMPORARY tables as their base objects, so the lab uses a regular table in a disposable schema. Stored procedures/functions encapsulate database logic with parameter, characteristic and privilege behavior. Triggers run in response to table events and can introduce hidden write effects. DEFINER and INVOKER security modes affect privilege context and must be reviewed explicitly.',
'example':"-- Run only in a disposable schema. Views use regular base tables, not TEMPORARY tables.\nDROP VIEW IF EXISTS paid_order_summary_demo;\nDROP TABLE IF EXISTS view_order_demo;\nCREATE TABLE view_order_demo (\n  order_id BIGINT PRIMARY KEY, customer_id BIGINT NOT NULL,\n  status VARCHAR(16) NOT NULL, total DECIMAL(12,2) NOT NULL\n) ENGINE=InnoDB;\nINSERT INTO view_order_demo VALUES (1,10,'PAID',25.00),(2,10,'VOID',5.00),(3,20,'PAID',40.00);\n\nCREATE OR REPLACE\nSQL SECURITY INVOKER\nVIEW paid_order_summary_demo AS\nSELECT customer_id, COUNT(*) AS paid_orders, SUM(total) AS paid_total\nFROM view_order_demo\nWHERE status = 'PAID'\nGROUP BY customer_id;\n\n-- Inspect the view definition and its security mode before granting access.\nSHOW CREATE VIEW paid_order_summary_demo;\nSELECT * FROM paid_order_summary_demo ORDER BY customer_id;",
'why':'The view packages a reusable projection and grouping query. SQL SECURITY INVOKER makes privilege checks use the invoking account rather than implicitly relying on the creator’s privileges. The view’s filtering is not a substitute for tenant-scoped authorization in every calling query.',
'boundary':'Views are definitions over regular base tables and have restrictions on allowed statements and referenced objects. Views can be mergeable or materialized internally depending on definition and optimizer behavior. Stored programs have restrictions on transaction control and dynamic SQL depending on object type. Triggers execute as part of the modifying statement and can change row/locking behavior; hidden side effects complicate auditing and retries.',
'mistakes':['Assuming a view automatically enforces tenant authorization.','Creating DEFINER objects without an ownership and privilege lifecycle plan.','Using triggers for complex application workflows that require external side effects.','Forgetting that trigger side effects occur in the same statement/transaction context.'],
'goal':'Choose the right database abstraction and explain its security context, execution lifecycle and hidden effects.',
'prereq':'SELECT, grouping, accounts/privileges, transactions and basic DDL.',
'steps':['Choose a disposable schema and run the setup against the dedicated regular base table; do not use production object names.', 'Create a view with SQL SECURITY INVOKER in the test schema.', 'Inspect SHOW CREATE VIEW and verify the effective account privileges.', 'Compare view and base-table access from a restricted user.', 'Add a simple audit trigger in a disposable schema and observe its transactional behavior.', 'List the restrictions and deployment concerns before creating stored procedures/functions.'],
'exercise':'Expose an order reporting view to a read-only role. Review DEFINER/INVOKER, grants, tenant boundaries and column exposure. Add a trigger only if its side effects are fully specified and testable.',
'question':'Why is SQL SECURITY INVOKER important, and what risks do triggers introduce?',
'short':'INVOKER evaluates object access using the caller’s privileges, while DEFINER uses the definer security context. Triggers add implicit effects to DML, which can complicate ordering, locking, auditability and retries. Neither views nor triggers alone implement complete application authorization.',
'detailed':'Views encapsulate a query contract. Their security mode and grants determine who can use them and under what privilege context. Stored programs have explicit parameter and characteristic rules, and triggers execute as part of row changes. Security and operations reviews should include definer account lifecycle, privilege minimization, trigger side effects, transaction coupling, migration ordering and recovery behavior.',
'follow':['What is the difference between SQL SECURITY DEFINER and INVOKER?','Can a view replace tenant authorization?','Why can triggers complicate a retryable API write?','What should be reviewed before deploying stored routines?']},
'window-functions-and-analytical-queries':{
'concept':'A window function computes a value over rows related to the current row without collapsing the result to one row per group. PARTITION BY defines groups; ORDER BY defines sequence within each partition; the frame determines which rows contribute for frame-sensitive functions. Ranking functions, navigation functions and aggregate windows solve different analytical tasks.',
'example':"DROP TEMPORARY TABLE IF EXISTS order_window_demo;\nCREATE TEMPORARY TABLE order_window_demo (\n  order_id BIGINT PRIMARY KEY, customer_id BIGINT NOT NULL,\n  placed_at DATETIME NOT NULL, total DECIMAL(12,2) NOT NULL\n);\nINSERT INTO order_window_demo VALUES\n  (1,10,'2026-11-14 09:00:00',25.00),\n  (2,10,'2026-11-14 09:00:00',10.00),\n  (3,10,'2026-11-14 10:00:00',5.00),\n  (4,20,'2026-11-14 11:00:00',7.50);\n\nSELECT customer_id, order_id, placed_at, total,\n       ROW_NUMBER() OVER (\n         PARTITION BY customer_id\n         ORDER BY placed_at DESC, order_id DESC\n       ) AS newest_rank,\n       SUM(total) OVER (\n         PARTITION BY customer_id\n         ORDER BY placed_at, order_id\n         ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW\n       ) AS running_total\nFROM order_window_demo\nORDER BY customer_id, placed_at, order_id;",
'why':'ROW_NUMBER ranks each customer’s orders with a deterministic tie-breaker. The explicit ROWS frame calculates a running total in chronological order; the outer ORDER BY independently defines final display order.',
'boundary':'Window ordering and output ordering are separate. A tie without a unique tie-breaker can yield nondeterministic ranking. Default frames can produce peer-aware behavior that differs from a physical row-by-row running total. Window functions are evaluated after WHERE/GROUP BY/HAVING and cannot generally be referenced in WHERE at the same query level; use a derived table or CTE to filter their result.',
'mistakes':['Using ROW_NUMBER without a deterministic tie-breaker when stable ranking is required.','Confusing PARTITION BY with GROUP BY; a window preserves row count.','Omitting an explicit frame when row-by-row cumulative behavior is required.','Expecting window results to be available in WHERE at the same query level.'],
'goal':'Write analytical queries with explicit partitions, order and frames, and preserve the intended row grain.',
'prereq':'Aggregates, joins, ordering, CTEs and MySQL 8.4 window functions.',
'steps':['Run the query on a dataset with multiple orders per customer.', 'Add two rows with identical timestamps and verify the order_id tie-breaker.', 'Remove the explicit ROWS frame and compare peer behavior.', 'Wrap the query in a CTE and filter `newest_rank = 1`.', 'Compare the row count with a GROUP BY version and explain why a window keeps detail rows.'],
'exercise':'Create a leaderboard showing each user’s latest completed attempt, best score, rank within a topic and running completion count. Define ties, NULL scores and frame boundaries explicitly.',
'question':'How do window functions differ from GROUP BY, and why should frame and ordering rules be explicit?',
'short':'GROUP BY collapses rows into one result per group; window functions calculate across a partition while preserving detail rows. PARTITION BY groups rows, ORDER BY defines window sequence and the frame specifies which rows contribute to frame-sensitive calculations.',
'detailed':'A ranking function can number detail rows within a partition, while aggregate windows can calculate running or rolling measures. The window order does not guarantee final output order, so the outer query still needs ORDER BY. For deterministic ranking, add a unique tie-breaker. Explicit ROWS frames prevent ambiguity when a row-by-row running total is intended. Filter window output in an outer query or CTE.',
'follow':['Does a window function reduce row count?','What is the difference between ROW_NUMBER and RANK?','Why is a unique tie-breaker important?', 'How does ROWS differ conceptually from RANGE?']}
}

assert len(T)==10
catalogue=json.loads(CAT.read_text(encoding='utf-8'))
sql_lang=next(x for x in catalogue['languages'] if x['slug']=='sql')
topics={t['slug']:t for t in sql_lang['topics']}
source_map=json.loads(MAP.read_text(encoding='utf-8'))
statements=['-- Codivara V42: substantive MySQL 8.4 SQL learning drafts for the 10 remaining topics.',
'-- UPDATE-only: preserves all content/source IDs and relationships.',
'-- All content and source review states remain DRAFT/PENDING. No publication promotion.',
'-- Rehearse on clean and existing MySQL 8.4 schemas after verified backup.',
'SET NAMES utf8mb4;']
def esc(s): return s.replace('\\','\\\\').replace("'","''")

def interview_fields(body):
    """Extract structured fields from the DRAFT interview guide Markdown."""
    def take(headings, stops, label):
        candidates = [(body.find(heading), heading) for heading in headings if body.find(heading) >= 0]
        if not candidates:
            raise ValueError(f'interview Markdown is missing {label}')
        position, heading = min(candidates, key=lambda item: item[0])
        start = position + len(heading)
        endings = [body.find(stop, start) for stop in stops]
        endings = [end for end in endings if end >= 0]
        end = min(endings) if endings else len(body)
        value = body[start:end].strip()
        if not value:
            raise ValueError(f'interview Markdown has an empty {label}')
        return value

    question = take(('## Interview question\n', '## Core question\n'),
                    ('## Short answer\n',), 'question')
    short = take(('## Short answer\n',), ('## Detailed answer\n',), 'short answer')
    detailed = take(('## Detailed answer\n',),
                    ('## Example to discuss\n', '## SQL to reason about\n', '## Code to reason about\n'),
                    'detailed answer')
    follow = take(('## Follow-up questions\n',),
                  ('## Evaluation rubric\n', '## Practical scenario\n'), 'follow-up questions')
    intent = take(('## Evaluation rubric\n',),
                  ('## Verification and safety gates\n', '## Dialect and safety boundary\n',
                   '## Source sections checked\n', '## Source sections pending\n',
                   '## Source research\n', '\n---\nStatus: DRAFT'),
                  'interviewer intent')
    fence = chr(96) * 3
    opening = body.find(fence)
    if opening < 0:
        raise ValueError('interview Markdown is missing its code example')
    language_end = body.find('\n', opening + len(fence))
    closing = body.find('\n' + fence, language_end + 1)
    if language_end < 0 or closing < 0:
        raise ValueError('interview Markdown contains an unterminated code example')
    code_language = body[opening + len(fence):language_end].strip()
    code_example = body[language_end + 1:closing].strip()
    if not code_language or not code_example:
        raise ValueError('interview Markdown code example is empty')
    return question, short, detailed, follow, intent, code_language, code_example
def refs_text(slug): return '\n'.join(f"- [{r['title']}]({r['url']}) — {r['section']}." for r in source_map['topics'][slug])
def slugid(kind,slug): return {'reference':slug+'-reference','tutorial':slug+'-practical-lab','interview':slug+'-interview'}[kind]
for slug,item in T.items():
    topic=topics[slug]; title=topic['title']; refs=source_map['topics'][slug]
    if not refs: raise SystemExit('missing source mapping for '+slug)
    example=item['example']
    common=(f"\n\n## Dialect and safety boundary\n{item['boundary']}\n\n## Common mistakes\n"+''.join('- '+m+'\n' for m in item['mistakes'])+
            "\n## Verification gates\nStatus: DRAFT\n- Publication: NOT_PUBLISHED\n- Independent editorial review: PENDING_INDEPENDENT_REVIEW\n- MySQL trusted-runner execution: PENDING_TRUSTED_RUNNER\n- Live MySQL 8.4/Flyway migration rehearsal: PENDING_MYSQL_FLYWAY\n\n## Source sections checked\n"+refs_text(slug)+f"\n\nSource edition: {EDITION}. Sources opened and mapped: {ACCESS}. Source mapping is not independent editorial approval. SQL examples have not been executed in this environment.\n")
    docs={
      'reference':f"# {title} — MySQL 8.4 reference\n\n## Core contract\n{item['concept']}\n\n## Worked MySQL 8.4 example\n```sql\n{example}\n```\n\n## Why the example works\n{item['why']}\n\n## Engineering implications\n{item['boundary']}\n\n## Verification questions\n- Which schema/query invariant is being enforced?\n- Which behavior is MySQL-specific?\n- What concurrency or NULL case could invalidate a naive interpretation?"+common,
      'tutorial':f"# Practical lab: {title} in MySQL 8.4\n\n## Measurable outcome\n{item['goal']}\n\n## Prerequisites\n{item['prereq']}\n\n## Lab SQL\n```sql\n{example}\n```\n\n## Guided procedure\n"+'\n'.join(f'{i}. {step}' for i,step in enumerate(item['steps'],1))+f"\n\n## Challenge\n{item['exercise']}\n\n## Evidence to capture\nRecord server version, SQL mode, storage engine, schema setup, exact statements, rows affected, result sets, warnings, errors and transaction cleanup. Use a disposable MySQL 8.4 schema; do not experiment with destructive statements on production data."+common,
      'interview':f"# {title} — MySQL 8.4 interview guide\n\n## Interview question\n{item['question']}\n\n## Short answer\n{item['short']}\n\n## Detailed answer\n{item['detailed']}\n\n## SQL to reason about\n```sql\n{example}\n```\n\n## Follow-up questions\n"+'\n'.join(f'{i}. {q}' for i,q in enumerate(item['follow'],1))+"\n\n## Evaluation rubric\nA strong answer names the MySQL 8.4 dialect/version, explains the logical behavior, identifies a concrete failure/concurrency/NULL boundary, and proposes a test that distinguishes a correct design from an unsafe one."+common
    }
    for kind,text in docs.items():
        path=LIB/slug/(kind+'.md'); path.write_text(text,encoding='utf-8')
        table={'reference':'language_reference_articles','tutorial':'tutorials','interview':'interview_questions'}[kind]
        primary=refs[0]
        if kind == 'interview':
            question, short, detailed, follow, intent, code_language, code_example = interview_fields(text)
            statements.append(f"""UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='{esc(title)} — MySQL 8.4 interview',
    x.question_text='{esc(question)}',
    x.short_answer='{esc(short)}',
    x.detailed_answer='{esc(detailed)}',
    x.follow_up_questions='{esc(follow)}',
    x.interviewer_intent='{esc(intent)}',
    x.code_language='{esc(code_language)}',
    x.code_example='{esc(code_example)}',
    x.status='DRAFT', x.review_status='DRAFT', x.code_verification_status='PENDING'
WHERE l.slug='sql' AND t.slug='{slug}' AND x.slug='{slugid(kind,slug)}' AND x.status='DRAFT' AND x.review_status='DRAFT';""")
        else:
            statements.append(f"""UPDATE {table} x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='{esc(title)} — MySQL 8.4 {kind}',
    x.content_markdown='{esc(text)}',
    x.status='DRAFT', x.review_status='DRAFT'
WHERE l.slug='sql' AND t.slug='{slug}' AND x.slug='{slugid(kind,slug)}' AND x.status='DRAFT' AND x.review_status='DRAFT';""")
        statements.append(f"""UPDATE learning_content_sources s
SET s.source_title='{esc(primary['title'])}', s.source_url='{esc(primary['url'])}', s.source_section_hint='{esc(primary['section'])}',
    s.source_version='MySQL 8.4', s.source_review_status='PENDING', s.source_reviewed_by=NULL,
    s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='{kind.upper()}' AND s.content_id=(SELECT id FROM {table} WHERE language_id=(SELECT id FROM languages WHERE slug='sql') AND slug='{slugid(kind,slug)}')
  AND s.source_url='https://dev.mysql.com/doc/refman/8.4/en/';""")

migration=ROOT/'backend/src/main/resources/db/migration/V42__author_remaining_mysql_sql_learning_topics.sql'
migration.write_text('\n\n'.join(statements)+'\n',encoding='utf-8')
revision={'revision':'sql-track-revision-v2','basedOn':'Codivara V50/V52 Session 1 draft baseline','migration':migration.name,
'language':'SQL','dialect':'MySQL 8.4','topicsAuthored':10,'topicCount':12,'contentRecordsAuthored':30,
'substantiveTopicDrafts':12,'sourceSectionsAlreadyMapped':12,'sourceMappingFile':'content/sql-track-source-mapping-v1.json',
'contentStatus':'DRAFT','publicationStatus':'NOT_PUBLISHED','editorialReviewStatus':'PENDING_INDEPENDENT_REVIEW',
'mysqlExecution':'NOT_RUN_NO_MYSQL_SERVER_OR_CLIENT_IN_AUTHORING_ENVIRONMENT',
'trustedRunnerExecution':'PENDING_FOR_ALL_CODE_BEARING_RECORDS',
'migrationEvidence':{'status':'STATIC_SQL_ONLY','statementCount':61,'contentUpdates':30,'sourceUpdates':30,'updateOnly':True,'mysql84FlywayExecution':'NOT_RUN','publicationEligible':False}}
(ROOT/'content/sql-track-revision-v2.json').write_text(json.dumps(revision,indent=2)+'\n',encoding='utf-8')
print(f'Authored SQL topics: {len(T)} new + 2 existing = 12/12; 30 content records; V42={len(statements)} raw entries (comments excluded; 61 executable statements)')
