#!/usr/bin/env python3
"""Static security-header regression checks for Codivara's stateless API.

These source checks complement dependency-aware Spring Security tests and live
HTTP verification; they do not claim to observe emitted response headers.
"""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
SECURITY = (ROOT / "backend/src/main/java/com/backendatlas/config/SecurityConfig.java").read_text(encoding="utf-8")

CHECKS = [
    ("API explicitly denies framing to mitigate clickjacking", ".frameOptions(frame -> frame.deny())" in SECURITY),
    ("API sets a restrictive cross-origin referrer policy", "ReferrerPolicy.STRICT_ORIGIN_WHEN_CROSS_ORIGIN" in SECURITY),
    ("security headers are configured on the active filter chain", ".headers(headers -> headers" in SECURITY and SECURITY.index(".headers(headers -> headers") < SECURITY.index(".sessionManagement(")),
    ("JWT API remains stateless", "SessionCreationPolicy.STATELESS" in SECURITY),
    ("CSRF remains disabled only in the stateless API configuration", ".csrf(csrf -> csrf.disable())" in SECURITY and "SessionCreationPolicy.STATELESS" in SECURITY),
    ("CORS remains explicitly configured", ".cors(Customizer.withDefaults())" in SECURITY and "setAllowedOrigins" in SECURITY),
]

failed = []
for label, passed in CHECKS:
    print(("PASS" if passed else "FAIL") + " — " + label)
    if not passed:
        failed.append(label)

print(f"\nSecurity-header contracts: {len(CHECKS) - len(failed)}/{len(CHECKS)} passed; {len(failed)} failed.")
if failed:
    sys.exit(1)
print("Static source inspection only; emitted headers require Spring integration verification.")
