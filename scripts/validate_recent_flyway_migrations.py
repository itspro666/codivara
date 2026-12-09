#!/usr/bin/env python3
"""Static safety gate for the recent additive Flyway migration series."""
from __future__ import annotations

import re
import sys
from pathlib import Path

from validate_learning_library import fail, lex_mysql, split_mysql_statements

ROOT = Path(__file__).resolve().parents[1]
MIGRATIONS = ROOT / "backend/src/main/resources/db/migration"
RECENT_VERSIONS = range(48, 55)
EXPECTED_KINDS = {
    48: "ALTER TABLE",
    49: "INSERT INTO",
    50: "CREATE INDEX",
    51: "CREATE INDEX",
    52: "CREATE INDEX",
    53: "CREATE INDEX",
    54: "CREATE INDEX",
}
FORBIDDEN = re.compile(r"^\\s*(DROP|TRUNCATE|DELETE|REPLACE|RENAME)\\b", re.IGNORECASE)


def main() -> None:
    files = list(MIGRATIONS.glob("V*__*.sql"))
    versions: dict[int, Path] = {}
    for path in files:
        match = re.fullmatch(r"V(\\d+)__[A-Za-z0-9_]+\\.sql", path.name)
        if not match:
            fail(f"migration filename does not follow Flyway versioned naming: {path.name}")
        version = int(match.group(1))
        if version in versions:
            fail(f"duplicate Flyway migration version V{version}: {versions[version].name}, {path.name}")
        versions[version] = path

    if not versions:
        fail("no Flyway migrations found")
    expected = set(range(1, max(versions) + 1))
    if set(versions) != expected:
        fail(f"Flyway version sequence has gaps: missing={sorted(expected - set(versions))}")
    if max(versions) != 54:
        fail(f"expected latest reviewed migration V54, found V{max(versions)}")

    checks = 0
    for version in RECENT_VERSIONS:
        path = versions.get(version)
        if path is None:
            fail(f"required migration V{version} is missing")
        sql = path.read_text(encoding="utf-8")
        lex_mysql(sql)
        statements = split_mysql_statements(sql)
        if not statements:
            fail(f"V{version} contains no SQL statements")
        for index, statement in enumerate(statements, start=1):
            normalized = statement.lstrip()
            if FORBIDDEN.search(normalized):
                fail(f"V{version} statement {index} contains destructive mutation")
            if not re.match(r"^" + re.escape(EXPECTED_KINDS[version]) + r"\\b", normalized, re.IGNORECASE):
                fail(f"V{version} statement {index} is outside its reviewed additive operation class")
            checks += 1

        if version == 48 and not re.search(
            r"ALTER\\s+TABLE\\s+app_users\\s+ADD\\s+COLUMN\\s+token_version\\s+BIGINT\\s+NOT\\s+NULL\\s+DEFAULT\\s+0",
            sql, re.IGNORECASE | re.DOTALL
        ):
            fail("V48 must add the non-null token_version column with a zero default")
        if version == 49:
            if len(statements) != 2 or any(not re.search(r"NOT\\s+EXISTS", item, re.IGNORECASE) for item in statements):
                fail("V49 must contain exactly two insert-if-absent catalogue seeds")
        if version >= 50:
            for statement in statements:
                if not re.search(r"CREATE\\s+INDEX\\s+\\w+\\s+ON\\s+\\w+\\s*\\(", statement, re.IGNORECASE | re.DOTALL):
                    fail(f"V{version} contains an index statement without an explicit name/table/column list")

    print(f"PASS Flyway safety: {len(versions)} contiguous versioned migrations; V48–V54 reviewed across {checks} additive statements.")
    print("NOTE: Static policy only. MySQL parsing, clean-install/upgrade execution, lock duration and restore validation remain unverified.")


if __name__ == "__main__":
    main()
