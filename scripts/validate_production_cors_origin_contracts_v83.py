#!/usr/bin/env python3
"""Static regression contracts for strict production CORS origin parsing."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
GUARD = (ROOT / "backend/src/main/java/com/backendatlas/config/ProductionSecurityGuard.java").read_text(encoding="utf-8")
TEST = (ROOT / "backend/src/test/java/com/backendatlas/config/ProductionSecurityGuardTest.java").read_text(encoding="utf-8")
CHECKS = [
    ("origin list parsing preserves trailing empty entries", 'allowedOrigins.split(",", -1)' in GUARD),
    ("origin list parsing rejects empty entries", "map(String::trim)" in GUARD and "isSafeProductionOrigin(origin)" in GUARD),
    ("production CORS requires HTTPS", '"https".equalsIgnoreCase(uri.getScheme())' in GUARD),
    ("production CORS rejects IP literals", "boolean ipLiteral" in GUARD and 'normalizedHost.startsWith("[")' in GUARD and 'normalizedHost.matches(' in GUARD and 'normalizedHost.contains(":")' in GUARD),
    ("production CORS requires a dotted DNS hostname", 'normalizedHost.contains(".")' in GUARD and '!normalizedHost.endsWith(".")' in GUARD),
    ("local host suffixes remain rejected", 'normalizedHost.endsWith(".localhost")' in GUARD and 'normalizedHost.endsWith(".local")' in GUARD),
    ("JUnit cases cover private IPs, integer IPs, single-label hosts and empty list entries", all(value in TEST for value in ("https://10.0.0.1", "https://192.168.1.10", "https://2130706433", "https://internal-service", "https://app.example.com,", "https://app.example.com,,https://admin.example.com"))),
]
failed = []
for label, passed in CHECKS:
    print(("PASS" if passed else "FAIL") + " — " + label)
    if not passed:
        failed.append(label)
print(f"\nProduction CORS origin contracts: {len(CHECKS)-len(failed)}/{len(CHECKS)} passed; {len(failed)} failed.")
if failed:
    sys.exit(1)
print("Static source inspection only; Spring/JUnit runtime verification remains a separate gate.")
