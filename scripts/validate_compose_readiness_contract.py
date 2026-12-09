#!/usr/bin/env python3
"""Verify Compose waits for Spring Boot readiness, not aggregate dependency health."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
COMPOSE = (ROOT / "docker-compose.yml").read_text(encoding="utf-8")
APP = (ROOT / "backend/src/main/resources/application.yml").read_text(encoding="utf-8")
SECURITY = (ROOT / "backend/src/main/java/com/backendatlas/config/SecurityConfig.java").read_text(encoding="utf-8")
FRONTEND_DOCKERFILE = (ROOT / "frontend/Dockerfile").read_text(encoding="utf-8")
FRONTEND_NGINX = (ROOT / "frontend/nginx.conf").read_text(encoding="utf-8")

CHECKS = [
    ("Spring Boot availability probes are enabled", "probes:\n        enabled: true" in APP),
    ("backend container healthcheck targets the readiness group", "http://127.0.0.1:8080/actuator/health/readiness" in COMPOSE),
    ("backend image and Compose override retain a Docker healthcheck", "HEALTHCHECK" in (ROOT / "backend/Dockerfile").read_text(encoding="utf-8") and "healthcheck:" in COMPOSE.split("  backend:\n", 1)[1].split("  frontend:\n", 1)[0]),
    ("MySQL healthcheck authenticates as the application user and executes a query against the application database", "MYSQL_PWD=" in COMPOSE and (chr(36) * 2 + "MYSQL_PASSWORD") in COMPOSE and (chr(36) * 2 + "MYSQL_USER") in COMPOSE and (chr(36) * 2 + "MYSQL_DATABASE") in COMPOSE and "SELECT 1" in COMPOSE and "mysqladmin ping" not in COMPOSE),
    ("readiness health endpoint remains accessible to the container probe", '"/actuator/health", "/actuator/health/**").permitAll()' in SECURITY),
    ("frontend startup is gated on backend health", "condition: service_healthy" in COMPOSE.split("  frontend:\n", 1)[1]),
    ("frontend image defines a Docker healthcheck for its local HTTP endpoint", "HEALTHCHECK" in FRONTEND_DOCKERFILE and "http://127.0.0.1:8080/healthz" in FRONTEND_DOCKERFILE),
    ("frontend Nginx serves the exact health endpoint without depending on the backend", "location = /healthz" in FRONTEND_NGINX and "return 200 'ok';" in FRONTEND_NGINX),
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
