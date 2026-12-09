#!/usr/bin/env python3
"""Verify Compose waits for Spring Boot readiness, not aggregate dependency health."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
COMPOSE = (ROOT / "docker-compose.yml").read_text(encoding="utf-8")
APP = (ROOT / "backend/src/main/resources/application.yml").read_text(encoding="utf-8")
SECURITY = (ROOT / "backend/src/main/java/com/backendatlas/config/SecurityConfig.java").read_text(encoding="utf-8")

CHECKS = [
    ("Spring Boot availability probes are enabled", "probes:" in APP and "enabled: true" in APP.split("probes:", 1)[1].split("\n", 1)[0]),
    ("backend container healthcheck targets the readiness group", "http://127.0.0.1:8080/actuator/health/readiness" in COMPOSE),
    ("readiness health endpoint remains accessible to the container probe", '"/actuator/health", "/actuator/health/**").permitAll()' in SECURITY),
    ("frontend startup is gated on backend health", "condition: service_healthy" in COMPOSE.split("  frontend:\n", 1)[1]),
    ("healthcheck retains bounded interval, timeout and retry settings", "interval: 15s" in COMPOSE and "timeout: 6s" in COMPOSE and "retries: 15" in COMPOSE),
]
failed = []
for label, passed in CHECKS:
    print(("PASS" if passed else "FAIL") + " — " + label)
    if not passed:
        failed.append(label)
print(f"\nCompose readiness contracts: {len(CHECKS)-len(failed)}/{len(CHECKS)} passed; {len(failed)} failed.")
if failed:
    sys.exit(1)
print("Static source inspection only; live container readiness still requires a local Compose integration run.")
