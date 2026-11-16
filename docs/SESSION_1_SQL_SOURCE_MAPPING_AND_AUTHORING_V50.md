# Session 1 — SQL source mapping and authoring increment (V50)

**Baseline:** Codivara V49-PROGRESS  
**Current working increment:** V50  
**Status:** DRAFT / OPEN — no publication promotion

## Work completed

- Identified and opened exact official MySQL 8.4 Reference Manual sections for all 12 SQL curriculum topics.
- Added 35 topic-relevant official source-section references across the 12 topics.
- Updated `content/source-catalogue.json` and added `content/sql-track-source-mapping-v1.json`.
- Added exact source-section pointers to the 36 SQL Markdown records while retaining DRAFT status.
- Re-authored all three records for `select-projection-filtering-and-ordering` as a topic-specific reference, guided tutorial and scenario-based interview item.
- Added a dedicated SQL source-map validator and updated the Session 1 inventory validators to account for the additional mapped track and authoring increment.
- Updated source-review counts: 47/180 total topics have exact official source locations identified/opened (Python 12, Go 12, TypeScript 11, SQL 12); TypeScript runtime-validation remains one partial topic; 132 topics remain unmapped.

## Important dialect finding

The curriculum topic is titled “INSERT, UPDATE, DELETE and MERGE.” The MySQL 8.4 SQL statement catalogue documents `INSERT`, `UPDATE`, `DELETE`, `REPLACE` and `INSERT ... ON DUPLICATE KEY UPDATE`; it does not list a `MERGE` statement. The content must explain this portability distinction and must not describe MySQL's `REPLACE` or `INSERT ... ON DUPLICATE KEY UPDATE` as identical to standard `MERGE` semantics.

## SQL source-mapping coverage

| Topic | Official sections identified/opened |
|---|---|
| Relational model, tables and SQL dialects | MySQL overview; standards compliance; data types; CREATE TABLE |
| SELECT, projection, filtering and ordering | SELECT Statement |
| NULL semantics and three-valued logic | Working with NULL Values; comparison operators |
| Joins, set operations and relationships | JOIN Clause; UNION/INTERSECT/EXCEPT; FOREIGN KEY Constraints |
| Aggregate functions, GROUP BY and HAVING | Aggregate Function Descriptions; GROUP BY Handling; GROUP BY Modifiers |
| Subqueries, CTEs and recursive queries | Subqueries; WITH/CTEs and recursive CTEs |
| INSERT, UPDATE, DELETE and MERGE | INSERT/upsert; UPDATE; DELETE; REPLACE |
| Constraints, keys and data integrity | CREATE TABLE; FOREIGN KEY; CHECK constraints |
| Transactions, isolation and locking | START TRANSACTION/COMMIT/ROLLBACK; InnoDB isolation; consistent reads |
| Indexes, query plans and optimization | Optimization and Indexes; EXPLAIN |
| Views, procedures, triggers and functions | CREATE VIEW; CREATE PROCEDURE/FUNCTION; CREATE TRIGGER; stored-program restrictions |
| Window functions and analytical queries | Window function descriptions, concepts/syntax, frames and named windows |

The authoritative URLs and section labels are stored in the machine-readable source map and source catalogue.

## Validation results

- SQL source-map validator: 12/12 topics, 35 source references, 36/36 SQL records remain DRAFT.
- Learning-library validator: 15 languages, 180 topics, 540 records; all DRAFT.
- Non-Python revision validator: 14 tracks, 168 topics, 504 DRAFT records; V38 remains UPDATE-only with 1,009 statements.
- Source-map totals: 35 checked, 1 partial, 132 pending across the whole curriculum.
- Content authoring scaffolds remaining in the non-Python library: 154 reference, 166 tutorial and 166 interview records. This static marker count does not certify the remaining records as complete.

## Outstanding requirements

- The three authored SELECT records need independent editorial review.
- All SQL code samples require exact MySQL 8.4 execution and trusted-runner evidence; no SQL runtime execution was performed in this increment.
- All SQL topic records remain DRAFT; no source or editorial status was promoted.
- Eleven other language tracks still need exact source-section mapping (132 topics total after the existing Go/TypeScript/SQL mappings).
- Independent editorial review of all 540 records remains pending.
- Live MySQL 8.4/Flyway validation of V37 and V38 remains outstanding.
- Trusted-runner coverage and deployment/security verification remain outstanding.

## Safety and compatibility

- No `.env` file was opened, read, modified or included.
- No existing feature module was rewritten.
- No new database migration was added in this increment.
- Existing content identifiers and slugs were preserved.
- All content remains DRAFT.

## Decision

Session 1 remains OPEN. This increment improves source traceability and two SQL topics' authoring quality; it does not close editorial, trusted execution, database or release gates. Do not start Session 2.


## V54 follow-up

All ten remaining SQL topic sets have now received topic-specific MySQL 8.4 reference, practical lab and interview drafts. The two previously substantive topics were harmonized with explicit release-gate wording. All 36 SQL records remain DRAFT; V42 contains 72 guarded UPDATE statements plus SET NAMES and is only statically checked. Independent review, SQL trusted-runner execution and live MySQL 8.4/Flyway clean/upgrade rehearsals remain pending. See `SESSION_1_PROGRESS_V54.md` and `SESSION_1_RELEASE_GATE_MATRIX_V54.md`.
