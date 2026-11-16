#!/usr/bin/env python3
"""Static contracts for a fail-closed production Compose overlay."""
from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[1]
BASE = (ROOT / "docker-compose.yml").read_text(encoding="utf-8")
OVERLAY = (ROOT / "docker-compose.production.yml").read_text(encoding="utf-8")
CHECKS = [
    ("production overlay exists and documents explicit two-file invocation", "docker compose -f docker-compose.yml -f docker-compose.production.yml up --build" in OVERLAY),
    ("production Spring profile is forced", "SPRING_PROFILES_ACTIVE: production" in OVERLAY),
    ("production database and root passwords are mandatory", "DB_PASSWORD: ${DB_PASSWORD:?" in OVERLAY and "MYSQL_ROOT_PASSWORD: ${MYSQL_ROOT_PASSWORD:?" in OVERLAY),
    ("production JWT and administrator credentials are mandatory", all(f"{key}: ${{{key}:?" in OVERLAY for key in ("JWT_SECRET", "ADMIN_EMAIL", "ADMIN_PASSWORD"))),
    ("production CORS allowlist is mandatory", "CORS_ALLOWED_ORIGINS: ${CORS_ALLOWED_ORIGINS:?" in OVERLAY),
    ("production code judge remains disabled", 'JUDGE_ENABLED: "false"' in OVERLAY),
    ("base development defaults remain available", "SPRING_PROFILES_ACTIVE: ${SPRING_PROFILES_ACTIVE:-development}" in BASE and "MYSQL_ROOT_PASSWORD: ${MYSQL_ROOT_PASSWORD:-ChangeRootMe#2026}" in BASE),
    ("overlay preserves project/service/volume identities while allowing explicit V88 port hardening", "name:" not in OVERLAY and "volumes:" not in OVERLAY and "services:" in OVERLAY),
    ("production database password is shared by MySQL and backend", "MYSQL_PASSWORD: ${DB_PASSWORD:?" in OVERLAY and "DB_PASSWORD: ${DB_PASSWORD:?" in OVERLAY),
]
failed=[]
for label, passed in CHECKS:
    print(("PASS" if passed else "FAIL") + " — " + label)
    if not passed: failed.append(label)
print(f"\nProduction Compose overlay contracts: {len(CHECKS)-len(failed)}/{len(CHECKS)} passed; {len(failed)} failed.")
if failed: sys.exit(1)
print("Static configuration inspection only; Docker Compose merge/config and live startup remain external checks.")
