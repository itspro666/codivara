#!/usr/bin/env python3
"""Record exact MySQL 8.4 official documentation sections for the SQL track.

This is a source-location audit only. It does not grant editorial approval,
verify SQL examples by execution, or change publication status.
"""
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOGUE = ROOT / "content/source-catalogue.json"
OUT = ROOT / "content/sql-track-source-mapping-v1.json"
TODAY = "2026-11-15"
EDITION = "MySQL 8.4 Reference Manual; official manual page identifies coverage through MySQL 8.4.13 and was generated 2026-11-11"

M = {
"relational-model-tables-and-sql-dialects": [
 {"title":"MySQL 8.4 Reference Manual — Overview of the MySQL Database Management System","url":"https://dev.mysql.com/doc/refman/8.4/en/what-is-mysql.html","section":"1.2.1 What Is MySQL?; relational database management system overview","role":"conceptual context"},
 {"title":"MySQL 8.4 Reference Manual — MySQL Standards Compliance","url":"https://dev.mysql.com/doc/refman/8.4/en/compatibility.html","section":"1.7.1 MySQL Extensions to Standard SQL; 1.7.2 MySQL Differences from Standard SQL; 1.7.3 How MySQL Deals with Constraints","role":"dialect boundary"},
 {"title":"MySQL 8.4 Reference Manual — Data Types","url":"https://dev.mysql.com/doc/refman/8.4/en/data-types.html","section":"Chapter 13 Data Types: numeric, date/time, string, spatial and JSON categories","role":"type system"},
 {"title":"MySQL 8.4 Reference Manual — CREATE TABLE Statement","url":"https://dev.mysql.com/doc/refman/8.4/en/create-table.html","section":"15.1.20 CREATE TABLE Statement; column definitions, indexes, foreign keys and CHECK constraints","role":"relational schema"}],
"select-projection-filtering-and-ordering": [
 {"title":"MySQL 8.4 Reference Manual — SELECT Statement","url":"https://dev.mysql.com/doc/refman/8.4/en/select.html","section":"15.2.13 SELECT Statement; select list, FROM, WHERE, GROUP BY, HAVING, ORDER BY, LIMIT","role":"primary syntax and semantics"}],
"null-semantics-and-three-valued-logic": [
 {"title":"MySQL 8.4 Reference Manual — Working with NULL Values","url":"https://dev.mysql.com/doc/refman/8.4/en/working-with-null.html","section":"5.3.4.6 Working with NULL Values; IS NULL, IS NOT NULL, comparisons and GROUP BY behavior","role":"primary NULL behavior"},
 {"title":"MySQL 8.4 Reference Manual — Comparison Functions and Operators","url":"https://dev.mysql.com/doc/refman/8.4/en/comparison-operators.html","section":"14. comparison functions and operators; NULL-safe equality operator <=>","role":"operator behavior"}],
"joins-set-operations-and-relationships": [
 {"title":"MySQL 8.4 Reference Manual — JOIN Clause","url":"https://dev.mysql.com/doc/refman/8.4/en/join.html","section":"15.2.13.2 JOIN Clause; INNER/CROSS/LEFT/RIGHT/NATURAL joins, ON and USING","role":"join semantics"},
 {"title":"MySQL 8.4 Reference Manual — Set Operations with UNION, INTERSECT, and EXCEPT","url":"https://dev.mysql.com/doc/refman/8.4/en/set-operations.html","section":"15.2.14 Set Operations with UNION, INTERSECT, and EXCEPT; result ordering and parentheses","role":"set operations"},
 {"title":"MySQL 8.4 Reference Manual — FOREIGN KEY Constraints","url":"https://dev.mysql.com/doc/refman/8.4/en/create-table-foreign-keys.html","section":"15.1.20.5 FOREIGN KEY Constraints; referential actions and enforcement","role":"relationship integrity"}],
"aggregate-functions-group-by-and-having": [
 {"title":"MySQL 8.4 Reference Manual — Aggregate Function Descriptions","url":"https://dev.mysql.com/doc/refman/8.4/en/aggregate-functions.html","section":"14.19.1 Aggregate Function Descriptions; NULL handling and aggregate/window usage","role":"aggregate functions"},
 {"title":"MySQL 8.4 Reference Manual — MySQL Handling of GROUP BY","url":"https://dev.mysql.com/doc/refman/8.4/en/group-by-handling.html","section":"14.19.3 MySQL Handling of GROUP BY; ONLY_FULL_GROUP_BY and functional dependence","role":"grouping rules"},
 {"title":"MySQL 8.4 Reference Manual — GROUP BY Modifiers","url":"https://dev.mysql.com/doc/refman/8.4/en/group-by-modifiers.html","section":"14.19.2 GROUP BY Modifiers; WITH ROLLUP and GROUPING()","role":"advanced grouping"}],
"subqueries-ctes-and-recursive-queries": [
 {"title":"MySQL 8.4 Reference Manual — Subqueries","url":"https://dev.mysql.com/doc/refman/8.4/en/subqueries.html","section":"15.2.15 Subqueries; scalar, row, table and correlated subqueries","role":"subquery semantics"},
 {"title":"MySQL 8.4 Reference Manual — WITH (Common Table Expressions)","url":"https://dev.mysql.com/doc/refman/8.4/en/with.html","section":"15.2.20 WITH; Common Table Expressions; Recursive Common Table Expressions; recursion limits","role":"CTE semantics"}],
"insert-update-delete-and-merge": [
 {"title":"MySQL 8.4 Reference Manual — INSERT Statement","url":"https://dev.mysql.com/doc/refman/8.4/en/insert.html","section":"15.2.7 INSERT Statement; 15.2.7.2 INSERT ... ON DUPLICATE KEY UPDATE Statement","role":"insert and MySQL upsert extension"},
 {"title":"MySQL 8.4 Reference Manual — UPDATE Statement","url":"https://dev.mysql.com/doc/refman/8.4/en/update.html","section":"15.2.17 UPDATE Statement; single-table and multiple-table syntax","role":"update semantics"},
 {"title":"MySQL 8.4 Reference Manual — DELETE Statement","url":"https://dev.mysql.com/doc/refman/8.4/en/delete.html","section":"15.2.2 DELETE Statement; single-table and multiple-table syntax","role":"delete semantics"},
 {"title":"MySQL 8.4 Reference Manual — REPLACE Statement","url":"https://dev.mysql.com/doc/refman/8.4/en/replace.html","section":"15.2.12 REPLACE Statement; MySQL extension with delete-then-insert behavior","role":"dialect distinction"}],
"constraints-keys-and-data-integrity": [
 {"title":"MySQL 8.4 Reference Manual — CREATE TABLE Statement","url":"https://dev.mysql.com/doc/refman/8.4/en/create-table.html","section":"15.1.20 CREATE TABLE Statement; indexes, foreign keys and CHECK constraints","role":"constraint declaration"},
 {"title":"MySQL 8.4 Reference Manual — FOREIGN KEY Constraints","url":"https://dev.mysql.com/doc/refman/8.4/en/create-table-foreign-keys.html","section":"15.1.20.5 FOREIGN KEY Constraints; foreign_key_checks and referential actions","role":"referential integrity"},
 {"title":"MySQL 8.4 Reference Manual — CHECK Constraints","url":"https://dev.mysql.com/doc/refman/8.4/en/create-table-check-constraints.html","section":"15.1.20.6 CHECK Constraints; permitted expressions and enforcement","role":"row-level integrity"}],
"transactions-isolation-and-locking": [
 {"title":"MySQL 8.4 Reference Manual — START TRANSACTION, COMMIT, and ROLLBACK Statements","url":"https://dev.mysql.com/doc/refman/8.4/en/commit.html","section":"15.3.1 START TRANSACTION, COMMIT, and ROLLBACK Statements; autocommit and implicit commits","role":"transaction control"},
 {"title":"MySQL 8.4 Reference Manual — Transaction Isolation Levels","url":"https://dev.mysql.com/doc/refman/8.4/en/innodb-transaction-isolation-levels.html","section":"17.7.2.1 Transaction Isolation Levels; InnoDB isolation behavior and locking differences","role":"isolation semantics"},
 {"title":"MySQL 8.4 Reference Manual — Consistent Nonlocking Reads","url":"https://dev.mysql.com/doc/refman/8.4/en/innodb-consistent-read.html","section":"17.7.2.3 Consistent Nonlocking Reads; MVCC snapshots and REPEATABLE READ","role":"snapshot semantics"}],
"indexes-query-plans-and-optimization": [
 {"title":"MySQL 8.4 Reference Manual — Optimization and Indexes","url":"https://dev.mysql.com/doc/refman/8.4/en/optimization-indexes.html","section":"10.3.1 How MySQL Uses Indexes; 10.3.6 Multiple-Column Indexes; 10.3.7 Verifying Index Usage","role":"index design"},
 {"title":"MySQL 8.4 Reference Manual — Optimizing Queries with EXPLAIN","url":"https://dev.mysql.com/doc/refman/8.4/en/using-explain.html","section":"10.8.1 Optimizing Queries with EXPLAIN; 10.8.2 EXPLAIN Output Format","role":"plan inspection"}],
"views-procedures-triggers-and-functions": [
 {"title":"MySQL 8.4 Reference Manual — CREATE VIEW Statement","url":"https://dev.mysql.com/doc/refman/8.4/en/create-view.html","section":"15.1.23 CREATE VIEW Statement; ALGORITHM, DEFINER, SQL SECURITY and CHECK OPTION","role":"view definition and security"},
 {"title":"MySQL 8.4 Reference Manual — CREATE PROCEDURE and CREATE FUNCTION Statements","url":"https://dev.mysql.com/doc/refman/8.4/en/create-procedure.html","section":"15.1.17 CREATE PROCEDURE and CREATE FUNCTION Statements; parameters and characteristics","role":"stored routines"},
 {"title":"MySQL 8.4 Reference Manual — CREATE TRIGGER Statement","url":"https://dev.mysql.com/doc/refman/8.4/en/create-trigger.html","section":"15.1.22 CREATE TRIGGER Statement; timing, events and OLD/NEW row references","role":"trigger behavior"},
 {"title":"MySQL 8.4 Reference Manual — Stored Program Restrictions","url":"https://dev.mysql.com/doc/refman/8.4/en/stored-program-restrictions.html","section":"27.8 Restrictions on Stored Programs; transaction, dynamic SQL and trigger restrictions","role":"operational boundaries"}],
"window-functions-and-analytical-queries": [
 {"title":"MySQL 8.4 Reference Manual — Window Function Descriptions","url":"https://dev.mysql.com/doc/refman/8.4/en/window-function-descriptions.html","section":"14.20.1 Window Function Descriptions; ranking, navigation and value functions","role":"window function catalog"},
 {"title":"MySQL 8.4 Reference Manual — Window Function Concepts and Syntax","url":"https://dev.mysql.com/doc/refman/8.4/en/window-functions-usage.html","section":"14.20.2 Window Function Concepts and Syntax; OVER, PARTITION BY, ORDER BY and evaluation order","role":"window semantics"},
 {"title":"MySQL 8.4 Reference Manual — Window Function Frame Specification","url":"https://dev.mysql.com/doc/refman/8.4/en/window-functions-frames.html","section":"14.20.3 Window Function Frame Specification; ROWS and RANGE frame boundaries","role":"frame semantics"},
 {"title":"MySQL 8.4 Reference Manual — Named Windows","url":"https://dev.mysql.com/doc/refman/8.4/en/window-functions-named-windows.html","section":"14.20.4 Named Windows; WINDOW clause and reuse","role":"named windows"}]
}

cat = json.loads(CATALOGUE.read_text(encoding='utf-8'))
sql = next(x for x in cat['languages'] if x['slug']=='sql')
assert len(sql['topics']) == 12
for topic in sql['topics']:
    refs = M[topic['slug']]
    topic['sourceReview'] = {
      'status':'EXACT_OFFICIAL_SECTIONS_IDENTIFIED_AND_OPENED_EDITORIAL_REVIEW_PENDING',
      'sourceEdition':EDITION,
      'accessedOn':TODAY,
      'references':refs,
      'notes':'The exact official MySQL 8.4 page and section headings were located and opened during this research increment. This is source-location research only: the complete topic article has not been independently reviewed, examples have not been executed against MySQL, and the record remains DRAFT.'
    }
sql['contentRevisionStatus']='DRAFT_CONTENT_REVISED_EXACT_SOURCE_SECTIONS_IDENTIFIED_EDITORIAL_REVIEW_PENDING'
sql['sourceResearchStatus']='12/12 topic-level official MySQL 8.4 section maps identified and opened; editorial validation pending'
cat['generatedOn']=TODAY
CATALOGUE.write_text(json.dumps(cat,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')

mapping={
 'revision':'sql-track-source-mapping-v1',
 'language':'SQL',
 'dialect':'MySQL 8.4',
 'sourceEdition':EDITION,
 'accessedOn':TODAY,
 'topicCount':12,
 'topics':M,
 'status':'EXACT_OFFICIAL_SECTIONS_IDENTIFIED_AND_OPENED_EDITORIAL_REVIEW_PENDING',
 'limitations':[
  'This records source locations, not independent editorial approval.',
  'No SQL sample was executed in this increment; no output or database behavior is claimed as runtime-verified.',
  'The topic title includes MERGE, but MySQL 8.4 has no MERGE statement in its SQL statement catalogue. The curriculum must explain the portability distinction and separately teach INSERT ... ON DUPLICATE KEY UPDATE and REPLACE without presenting either as standard MERGE semantics.',
  'MySQL-specific syntax and behavior must be labelled; do not generalize MySQL 8.4 behavior to all SQL engines.',
  'All 36 SQL content records remain DRAFT pending complete writing, source review, independent editorial review and trusted-runner evidence where code-bearing.'
 ]
}
OUT.write_text(json.dumps(mapping,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')

# Attach exact source-section map to each SQL content record footer without changing content status.
for topic in sql['topics']:
    folder=ROOT/'content/library/sql'/topic['slug']
    compact='; '.join(f"{r['section']} ({r['url']})" for r in topic['sourceReview']['references'])
    for kind in ('reference','tutorial','interview'):
        p=folder/f'{kind}.md'
        s=p.read_text(encoding='utf-8')
        old=f"Topic section to verify: {topic['title']} — exact clause/API entry not yet verified"
        new=f"Source sections identified (MySQL 8.4; editorial review pending): {compact}"
        if old in s:
            s=s.replace(old,new)
        else:
            marker='Primary source: https://dev.mysql.com/doc/refman/8.4/en/'
            if new not in s:
                s=s.replace(marker,marker+'\n'+new)
        s=s.replace('## Source research target\nPrimary documentation: [MySQL 8.4 Reference Manual (SQL examples use MySQL dialect)](https://dev.mysql.com/doc/refman/8.4/en/). The exact normative chapter, clause or API entry for this topic has **not yet been checked**. Record the exact page/section, edition, access date and licensing/attribution review before requesting source approval. For a language standard that is not freely available, do not describe a draft mirror or secondary reference as the published normative edition.','## Source research target\nExact official MySQL 8.4 section locations are recorded below. The source page and heading were opened during the Session 1 SQL source-mapping increment. Editorial confirmation that each cited passage fully supports this specific article remains pending. MySQL-specific behavior must not be generalized to other SQL engines. Do not promote this draft based on source mapping alone.')
        p.write_text(s,encoding='utf-8')

print('SQL source mappings recorded:',sum(len(v) for v in M.values()),'references across',len(M),'topics')
