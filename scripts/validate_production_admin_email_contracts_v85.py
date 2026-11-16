#!/usr/bin/env python3
"""Static contracts for non-local production bootstrap administrator email."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
GUARD = (ROOT / "backend/src/main/java/com/backendatlas/config/ProductionSecurityGuard.java").read_text(encoding="utf-8")
TEST = (ROOT / "backend/src/test/java/com/backendatlas/config/ProductionSecurityGuardTest.java").read_text(encoding="utf-8")
CHECKS = [
    ("production guard validates administrator email through a dedicated helper", "isSafeProductionAdminEmail(adminEmail)" in GUARD),
    ("administrator email requires exactly one non-edge at-sign", "email.indexOf('@')" in GUARD and "email.lastIndexOf('@')" in GUARD),
    ("administrator email requires a dotted non-trailing-dot domain", 'domain.contains(".")' in GUARD and '!domain.endsWith(".")' in GUARD),
    ("localhost and local suffixes are rejected", 'domain.equals("localhost")' in GUARD and 'domain.endsWith(".localhost")' in GUARD and 'domain.endsWith(".local")' in GUARD),
    ("IP-literal administrator domains are rejected", 'domain.matches(' in GUARD and 'domain.contains(":")' in GUARD),
    ("JUnit source covers localhost, internal, local suffix and IP domains", all(value in TEST for value in ("admin@localhost", "admin@internal", "admin@service.localhost", "admin@company.local", "admin@127.0.0.1", "admin@192.168.1.5"))),
]
failed = []
for label, passed in CHECKS:
    print(("PASS" if passed else "FAIL") + " — " + label)
    if not passed:
        failed.append(label)
print(f"\nProduction admin-email contracts: {len(CHECKS)-len(failed)}/{len(CHECKS)} passed; {len(failed)} failed.")
if failed:
    sys.exit(1)
print("Static source inspection only; Spring/JUnit runtime validation remains separate.")
