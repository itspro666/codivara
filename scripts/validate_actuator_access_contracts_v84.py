#!/usr/bin/env python3
"""Static checks that operational actuator details are restricted to admins."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
SECURITY = (ROOT / "backend/src/main/java/com/backendatlas/config/SecurityConfig.java").read_text(encoding="utf-8")
APP = (ROOT / "backend/src/main/resources/application.yml").read_text(encoding="utf-8")
CHECKS = [
    ("actuator info requires ADMIN", 'requestMatchers("/actuator/info", "/actuator/metrics", "/actuator/metrics/**").hasRole("ADMIN")' in SECURITY),
    ("metrics collection and child endpoints require ADMIN", '"/actuator/metrics/**"' in SECURITY and '"/actuator/metrics"' in SECURITY),
    ("actuator restrictions are evaluated before the authenticated fallback", SECURITY.index('requestMatchers("/actuator/info"') < SECURITY.index(".anyRequest().authenticated()")),
    ("health remains available for platform probes", '"/actuator/health", "/actuator/health/**").permitAll()' in SECURITY),
    ("health details are not globally exposed", "show-details: when_authorized" in APP),
    ("only health, info and metrics are web-exposed", "include: health,info,metrics" in APP),
]
failed = []
for label, passed in CHECKS:
    print(("PASS" if passed else "FAIL") + " — " + label)
    if not passed:
        failed.append(label)
print(f"\nActuator access contracts: {len(CHECKS)-len(failed)}/{len(CHECKS)} passed; {len(failed)} failed.")
if failed:
    sys.exit(1)
print("Static source inspection only; authenticated HTTP authorization tests require Spring runtime integration.")
