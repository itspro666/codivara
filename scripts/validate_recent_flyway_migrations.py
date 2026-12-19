#!/usr/bin/env python3
"""Static safety gate for the recent additive Flyway migration series."""
from __future__ import annotations

import hashlib
import re
from pathlib import Path

from validate_learning_library import fail, lex_mysql, split_mysql_statements

ROOT = Path(__file__).resolve().parents[1]
MIGRATIONS = ROOT / "backend/src/main/resources/db/migration"
RECENT_VERSIONS = range(48, 56)
FORBIDDEN = re.compile(r"^\s*(DROP|TRUNCATE|DELETE|REPLACE|RENAME)\b", re.IGNORECASE)
SCHEMA_SOURCES = {
    "bookmarks": "V1__create_backend_atlas_schema.sql",
    "quiz_sessions": "V4__secure_quiz_sessions.sql",
    "dsa_code_submissions": "V12__add_dsa_online_judge.sql",
}
# Git blob object IDs pin the reviewed V48-V55 source bytes.
# Any intentional edit to an applied migration must be a new migration.
PINNED_RECENT_MIGRATION_BLOBS = {
    48: "441001b31304baa7576fd9897646080512481ec1",
    49: "8a7de9f55397d16f5f0119cd62a86c633476b25f",
    50: "04456f8a6af46f32d97399cd774ca5894d379d56",
    51: "13c442b17102791d202e2b0cd29ded886113a206",
    52: "299a6874c530451051207dd92816f99bc4107650",
    53: "472db0c8ef072baf50c3e46aaffea51b575150ba",
    54: "d57aa163f2f979158f5a31e6d553bacee7c91bad",
    55: "99185f205bcf4062bdb2d04f029f319a839e8c09",
}

EXPECTED_INDEXES = {
    50: [("idx_bookmark_user_created_id", "bookmarks", "user_id, created_at, id")],
    51: [("idx_dsa_submission_user_time", "dsa_code_submissions", "user_id, submitted_at")],
    52: [("idx_dsa_submission_verdict_time", "dsa_code_submissions", "verdict, submitted_at")],
    53: [
        ("idx_quiz_session_submitted_retention", "quiz_sessions", "submitted_at, id"),
        ("idx_quiz_session_expiry_retention", "quiz_sessions", "expires_at, id"),
    ],
    54: [("idx_dsa_submission_exercise_user_time", "dsa_code_submissions", "exercise_id, user_id, submitted_at")],
}


def git_blob_id(content: bytes) -> str:
    """Return Git's content-addressed blob ID for exact migration bytes."""
    # Git's default Windows checkout can expose tracked LF blobs as CRLF in the
    # worktree. Hash the clean, repository-normalized bytes so this safety gate
    # behaves identically on Windows and Linux.
    content = content.replace(b"\r\n", b"\n")
    header = f"blob {len(content)}\0".encode("ascii")
    return hashlib.sha1(header + content).hexdigest()


def assert_recent_migration_immutability(versions: dict[int, Path]) -> None:
    for version, expected_blob in PINNED_RECENT_MIGRATION_BLOBS.items():
        path = versions.get(version)
        if path is None:
            fail(f"pinned Flyway migration V{version} is missing")
        actual_blob = git_blob_id(path.read_bytes())
        if actual_blob != expected_blob:
            fail(
                f"applied Flyway migration V{version} was modified: "
                f"expected Git blob {expected_blob}, found {actual_blob}; "
                "add a new versioned migration instead of editing history"
            )

def normalized(statement: str) -> str:
    without_comments = re.sub(r"(?m)^\s*--[^\n]*(?:\n|$)", " ", statement)
    without_comments = re.sub(r"/\*.*?\*/", " ", without_comments, flags=re.DOTALL)
    return re.sub(r"\s+", " ", without_comments.strip().rstrip(";")).lower()


def main() -> None:
    versions: dict[int, Path] = {}
    for path in MIGRATIONS.glob("V*__*.sql"):
        match = re.fullmatch(r"V(\d+)__[A-Za-z0-9_]+\.sql", path.name)
        if not match:
            fail(f"migration filename does not follow Flyway versioned naming: {path.name}")
        version = int(match.group(1))
        if version in versions:
            fail(f"duplicate Flyway migration version V{version}: {versions[version].name}, {path.name}")
        versions[version] = path

    if not versions:
        fail("no Flyway migrations found")
    expected_versions = set(range(1, max(versions) + 1))
    if set(versions) != expected_versions:
        fail(f"Flyway version sequence has gaps: missing={sorted(expected_versions - set(versions))}")
    if max(versions) < 55:
        fail(f"expected reviewed migrations through V55, found V{max(versions)}")
    assert_recent_migration_immutability(versions)

    checks = 0
    index_names: set[str] = set()
    for version in RECENT_VERSIONS:
        path = versions.get(version)
        if path is None:
            fail(f"required migration V{version} is missing")
        sql = path.read_text(encoding="utf-8")
        lex_mysql(sql)
        statements = split_mysql_statements(sql)
        if not statements:
            fail(f"V{version} contains no SQL statements")

        for number, statement in enumerate(statements, start=1):
            value = normalized(statement)
            if FORBIDDEN.search(value):
                fail(f"V{version} statement {number} contains destructive mutation")
            checks += 1

        if version == 48:
            if len(statements) != 1 or not re.fullmatch(
                r"alter table app_users add column token_version bigint not null default 0",
                normalized(statements[0]), re.IGNORECASE
            ):
                fail("V48 must only add app_users.token_version as BIGINT NOT NULL DEFAULT 0")

        elif version == 49:
            if len(statements) != 2:
                fail("V49 must contain exactly two catalogue seed statements")
            targets = [re.match(r"insert into (\w+)", normalized(item), re.IGNORECASE) for item in statements]
            if any(match is None for match in targets) or {match.group(1).lower() for match in targets if match} != {"technologies", "topics"}:
                fail("V49 may seed only technologies and topics")
            if any(not re.search(r"\bnot exists\s*\(", item, re.IGNORECASE) for item in statements):
                fail("both V49 catalogue seeds must use insert-if-absent guards")

        elif version == 55:
            expected_outbox = (
                "create table quiz_event_outbox ( id bigint not null auto_increment, "
                "event_id char(36) not null, event_type varchar(100) not null, aggregate_id bigint not null, "
                "payload json not null, attempts int not null default 0, next_attempt_at datetime(6) not null, "
                "created_at datetime(6) not null, published_at datetime(6) null, last_error varchar(1000) null, "
                "primary key (id), unique key uk_quiz_event_outbox_event_id (event_id), "
                "key idx_quiz_event_outbox_pending (published_at, next_attempt_at, id) ) engine=innodb"
            )
            if len(statements) != 1 or normalized(statements[0]) != expected_outbox:
                fail("V55 must create only the reviewed InnoDB quiz transactional outbox table and indexes")
        else:
            expected = EXPECTED_INDEXES[version]
            if len(statements) != len(expected):
                fail(f"V{version} expected {len(expected)} index statements, found {len(statements)}")
            found_names: set[str] = set()
            for statement in statements:
                value = normalized(statement)
                match = re.fullmatch(
                    r"create index (\w+) on (\w+) \(([^)]+)\)", value, re.IGNORECASE
                )
                if not match:
                    fail(f"V{version} contains an index statement outside the exact reviewed shape")
                name, table, columns = (part.lower().strip() for part in match.groups())
                found_names.add(name)
                if name in index_names:
                    fail(f"duplicate index name in reviewed migration range: {name}")
                index_names.add(name)
                if (name, table, columns) not in {
                    (expected_name, expected_table, expected_columns)
                    for expected_name, expected_table, expected_columns in expected
                }:
                    fail(f"V{version} unexpected index definition: {name} ON {table} ({columns})")
                schema_path = MIGRATIONS / SCHEMA_SOURCES[table]
                schema_sql = schema_path.read_text(encoding="utf-8")
                table_match = re.search(
                    rf"CREATE\s+TABLE\s+`?{re.escape(table)}`?\s*\((.*?)\)\s*ENGINE",
                    schema_sql, re.IGNORECASE | re.DOTALL
                )
                if not table_match:
                    fail(f"cannot locate baseline CREATE TABLE for {table} in {schema_path.name}")
                for column in columns.split(", "):
                    if not re.search(
                        rf"(?m)^\s*`?{re.escape(column)}`?\s+",
                        table_match.group(1), re.IGNORECASE
                    ):
                        fail(f"V{version} index column {table}.{column} is absent from baseline schema")
                    checks += 1
            if found_names != {item[0] for item in expected}:
                fail(f"V{version} index names differ from the reviewed definitions")

    print(f"PASS Flyway safety: {len(versions)} contiguous versioned migrations; V48–V55 reviewed across {checks} statements.")
    print("PASS Migration immutability: exact reviewed V48-V55 Git blob IDs match the committed source bytes.")
    print("PASS Exact targets: V48 account token marker; V49 technologies/topics seeds; V50–V54 expected indexes; V55 transactional quiz outbox.")
    print("NOTE: Static policy only. CI separately exercises a disposable MySQL clean install and logical restore; prior-release upgrade, lock duration and production recovery remain unverified. The V48-V55 immutability pin does not cover older migration files.")


if __name__ == "__main__":
    main()
