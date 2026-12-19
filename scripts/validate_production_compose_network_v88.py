#!/usr/bin/env python3
"""Validate production Compose source policy and, in CI, rendered network/port mappings."""
from pathlib import Path
import argparse
import json
import sys

ROOT = Path(__file__).resolve().parents[1]
BASE = (ROOT / "docker-compose.yml").read_text(encoding="utf-8")
OVERLAY = (ROOT / "docker-compose.production.yml").read_text(encoding="utf-8")
WORKFLOW = (ROOT / ".github/workflows/ci.yml").read_text(encoding="utf-8")

CHECKS = [
    ("Redis host-published development port is reset", "redis:\n    ports: !reset []" in OVERLAY),
    ("Kafka host-published development port is reset", "kafka:\n    ports: !reset []" in OVERLAY),
    ("MySQL host-published development port is reset", "mysql:\n    ports: !reset []" in OVERLAY),
    ("Backend API host-published development port is reset", "backend:\n    ports: !reset []" in OVERLAY),
    ("Frontend loopback port replaces the development binding for a host TLS reverse proxy", 'ports: !override ["127.0.0.1:3000:8080"]' in OVERLAY),
    ("Production overlay documents TLS reverse-proxy responsibility", "Terminate TLS in a host reverse proxy" in OVERLAY),
    ("Production overlay documents minimum Compose merge-tag version", "Docker Compose v2.24.4+" in OVERLAY),
    ("Backend production container blocks privilege escalation and drops Linux capabilities", "backend:\n    ports: !reset []" in OVERLAY and "no-new-privileges:true" in OVERLAY.split("  backend:\n", 1)[1].split("  frontend:\n", 1)[0] and "      - ALL" in OVERLAY.split("  backend:\n", 1)[1].split("  frontend:\n", 1)[0]),
    ("Frontend production container blocks privilege escalation and drops Linux capabilities", "no-new-privileges:true" in OVERLAY.split("  frontend:\n", 1)[1] and "      - ALL" in OVERLAY.split("  frontend:\n", 1)[1]),
    ("Backend and frontend images declare non-root runtime users", "USER backendatlas" in (ROOT / "backend/Dockerfile").read_text(encoding="utf-8") and "USER 101:101" in (ROOT / "frontend/Dockerfile").read_text(encoding="utf-8")),
    ("Backend container replaces its shell with the JVM so SIGTERM reaches Spring Boot", 'ENTRYPOINT ["sh", "-c", "exec java $JAVA_OPTS -jar /app/app.jar"]' in (ROOT / "backend/Dockerfile").read_text(encoding="utf-8")),
    ("Backend Compose stop grace period exceeds Spring Boot's default graceful-shutdown phase", "  backend:\n    # Spring Boot graceful shutdown allows up to 30s per lifecycle phase.\n    stop_grace_period: 40s" in BASE),
    ("CI renders the real two-file production Compose merge", "docker compose -f docker-compose.yml -f docker-compose.production.yml config --format json" in WORKFLOW),
    ("CI provides explicit non-production test values for required production interpolation", all(f"{key}:" in WORKFLOW for key in ("DB_PASSWORD", "MYSQL_ROOT_PASSWORD", "CORS_ALLOWED_ORIGINS"))),
    ("Base development Compose config validation remains in CI", "docker compose config --quiet" in WORKFLOW),
    ("Frontend and backend share a dedicated application network", "frontend-backend:" in BASE and BASE.count("      - frontend-backend") == 2),
    ("MySQL, Redis, Kafka and backend share the isolated data network", "backend-data:" in BASE and BASE.count("      - backend-data") == 4),
    ("Data network is marked internal to prevent direct external routing", "backend-data:\n    driver: bridge\n    internal: true" in BASE),
    ("MySQL readiness verifies application credentials and database access rather than process liveness alone", "SELECT 1" in BASE and "MYSQL_USER" in BASE and "MYSQL_DATABASE" in BASE and "MYSQL_PWD=" in BASE),
    ("Frontend is not attached to the backend data network", "      - backend-data" not in BASE.split("  frontend:\n", 1)[1].split("\nnetworks:", 1)[0]),
    ("production environment preflight validates the MySQL root secret as well as application secrets", (ROOT / "scripts/validate_production_environment.py").is_file() and "MYSQL_ROOT_PASSWORD" in (ROOT / "scripts/validate_production_environment.py").read_text(encoding="utf-8")),
    ("production environment preflight and its tests are wired into CI", "python scripts/validate_production_environment.py" in WORKFLOW and "python scripts/test_production_environment.py" in WORKFLOW),

]


def network_names(service: dict) -> set[str]:
    networks = service.get("networks", {}) or {}
    if isinstance(networks, dict):
        return set(networks)
    return set(networks)


def rendered_checks(path: Path) -> list[tuple[str, bool]]:
    data = json.loads(path.read_text(encoding="utf-8"))
    services = data.get("services", {})
    networks = data.get("networks", {})
    checks: list[tuple[str, bool]] = []
    for name in ("mysql", "redis", "kafka", "backend"):
        ports = services.get(name, {}).get("ports", []) or []
        checks.append((f"rendered {name} service has no host-published ports", len(ports) == 0))

    for name in ("backend", "frontend"):
        service = services.get(name, {})
        checks.append((
            f"rendered {name} service blocks privilege escalation",
            "no-new-privileges:true" in (service.get("security_opt", []) or []),
        ))
        checks.append((
            f"rendered {name} service drops all Linux capabilities",
            set(service.get("cap_drop", []) or []) == {"ALL"},
        ))
    frontend_ports = services.get("frontend", {}).get("ports", []) or []
    checks.append((
        "rendered frontend has exactly one loopback-only HTTP port 3000 to container 8080",
        len(frontend_ports) == 1
        and str(frontend_ports[0].get("host_ip", "")) == "127.0.0.1"
        and str(frontend_ports[0].get("published", "")) == "3000"
        and int(frontend_ports[0].get("target", 0)) == 8080
        and frontend_ports[0].get("protocol", "tcp") == "tcp",
    ))

    frontend_net = next((key for key in networks if key.endswith("frontend-backend")), None)
    data_net = next((key for key in networks if key.endswith("backend-data")), None)
    frontend_members = network_names(services.get("frontend", {}))
    backend_members = network_names(services.get("backend", {}))
    data_members = {
        name: network_names(services.get(name, {}))
        for name in ("mysql", "redis", "kafka")
    }
    checks.append(("rendered frontend/backend share the application network", bool(frontend_net) and frontend_net in frontend_members and frontend_net in backend_members))
    checks.append(("rendered frontend is absent from the data network", bool(data_net) and data_net not in frontend_members))
    checks.append(("rendered backend and all data services share the data network", bool(data_net) and data_net in backend_members and all(data_net in members for members in data_members.values())))
    checks.append((
        "all five rendered services have enabled Docker healthchecks",
        all(
            isinstance(services.get(name, {}).get("healthcheck"), dict)
            and bool(services[name]["healthcheck"].get("test"))
            and services[name]["healthcheck"].get("disable") is not True
            for name in ("mysql", "redis", "kafka", "backend", "frontend")
        ),
    ))
    backend_dependencies = services.get("backend", {}).get("depends_on", {}) or {}
    checks.append((
        "rendered backend waits for healthy MySQL, Redis and Kafka dependencies",
        all(
            isinstance(backend_dependencies.get(name), dict)
            and backend_dependencies[name].get("condition") == "service_healthy"
            for name in ("mysql", "redis", "kafka")
        ),
    ))
    frontend_dependencies = services.get("frontend", {}).get("depends_on", {}) or {}
    checks.append((
        "rendered frontend waits for healthy backend readiness",
        isinstance(frontend_dependencies.get("backend"), dict)
        and frontend_dependencies["backend"].get("condition") == "service_healthy",
    ))
    checks.append((
        "rendered backend retains a 40-second graceful-stop window",
        services.get("backend", {}).get("stop_grace_period") == "40s",
    ))
    checks.append(("rendered data network is internal", bool(data_net) and networks.get(data_net, {}).get("internal") is True))
    return checks


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--rendered-config", type=Path)
    args = parser.parse_args()
    checks = list(CHECKS)
    if args.rendered_config:
        checks.extend(rendered_checks(args.rendered_config))
    failed = []
    for label, passed in checks:
        print(("PASS" if passed else "FAIL") + " — " + label)
        if not passed:
            failed.append(label)
    print(f"\nProduction Compose network contracts: {len(checks)-len(failed)}/{len(checks)} passed; {len(failed)} failed.")
    if failed:
        sys.exit(1)
    print("Rendered-config checks validate the merged Compose model; deployment and live TLS proxy behavior remain separate.")


if __name__ == "__main__":
    main()
