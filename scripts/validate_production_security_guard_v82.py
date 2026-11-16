#!/usr/bin/env python3
"""Static contracts for production-profile credential and CORS startup guards."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
GUARD = (ROOT / "backend/src/main/java/com/backendatlas/config/ProductionSecurityGuard.java").read_text(encoding="utf-8")
COMPOSE = (ROOT / "docker-compose.yml").read_text(encoding="utf-8")
ADMIN = (ROOT / "backend/src/main/java/com/backendatlas/auth/AdminBootstrapper.java").read_text(encoding="utf-8")
TEST = (ROOT / "backend/src/test/java/com/backendatlas/config/ProductionSecurityGuardTest.java").read_text(encoding="utf-8")
WORKFLOW = (ROOT / ".github/workflows/ci.yml").read_text(encoding="utf-8")
CHECKS = [
    ("guard executes only for prod or production profiles", 'Profiles.of("prod", "production")' in GUARD and "environment.acceptsProfiles" in GUARD),
    ("known local JWT fallback is rejected", "LOCAL_JWT_SECRET" in GUARD and "unique JWT_SECRET" in GUARD),
    ("JWT secret enforces at least 32 UTF-8 bytes", "getBytes(StandardCharsets.UTF_8).length < 32" in GUARD),
    ("known local administrator password is rejected", "LOCAL_ADMIN_PASSWORD" in GUARD),
    ("known local database password is rejected", "LOCAL_DB_PASSWORD" in GUARD),
    ("weak administrator and database passwords are rejected", "adminPassword.length() < 16" in GUARD and "databasePassword.length() < 16" in GUARD and "LOCAL_ADMIN_EMAIL" in GUARD),
    ("wildcard and local CORS origins are rejected", 'value.equals("*")' in GUARD and "isSafeProductionOrigin(origin)" in GUARD and 'normalizedHost.endsWith(".localhost")' in GUARD and "ipLiteral" in GUARD and 'normalizedHost.endsWith(".local")' in GUARD and "https" in GUARD and "URI.create(value)" in GUARD),
    ("Compose exposes an explicit active-profile selector", "SPRING_PROFILES_ACTIVE: ${SPRING_PROFILES_ACTIVE:-development}" in COMPOSE and "CORS_ALLOWED_ORIGINS: ${CORS_ALLOWED_ORIGINS:-" in COMPOSE),
    ("admin bootstrap uses locale-independent email normalization", "toLowerCase(Locale.ROOT)" in ADMIN),
    ("JUnit source covers defaults, weak credentials and unsafe origins", all(x in TEST for x in ("rejectsKnownLocalJwtSecret", "rejectsKnownLocalAdminAndDatabasePasswords", "rejectsLocalAdministratorEmail", "rejectsWeakCredentials", "rejectsWildcardLocalAndMissingCorsOrigins"))),
    ("production security validator is wired into CI", "validate_production_security_guard_v82.py" in WORKFLOW and "MYSQL_PASSWORD: ${DB_PASSWORD:-" in COMPOSE and "DB_PASSWORD: ${DB_PASSWORD:-" in COMPOSE),
]
failed = []
for label, ok in CHECKS:
    print(("PASS" if ok else "FAIL") + " — " + label)
    if not ok:
        failed.append(label)
print(f"\nProduction security guard contracts: {len(CHECKS)-len(failed)}/{len(CHECKS)} passed; {len(failed)} failed.")
if failed:
    sys.exit(1)
print("Static source inspection only; production-profile startup requires a dependency-equipped Spring runtime.")
