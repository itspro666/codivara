#!/usr/bin/env python3
"""Static safety contract for Codivara's production backup and recovery runbook."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
RUNBOOK = (ROOT / "docs/PRODUCTION_OPERATIONS_RUNBOOK.md").read_text(encoding="utf-8")
DEPLOYMENT = (ROOT / "docs/PRODUCTION_DEPLOYMENT_NETWORK.md").read_text(encoding="utf-8")
COMPOSE = (ROOT / "docker-compose.yml").read_text(encoding="utf-8")
OVERLAY = (ROOT / "docker-compose.production.yml").read_text(encoding="utf-8")
INTEGRATION = (ROOT / "scripts/ci_docker_integration.py").read_text(encoding="utf-8")
TEMPLATE_PATH = ROOT / "docs/PRODUCTION_RECOVERY_EVIDENCE_TEMPLATE.md"
TEMPLATE = TEMPLATE_PATH.read_text(encoding="utf-8") if TEMPLATE_PATH.is_file() else ""

CHECKS = [
    ("runbook distinguishes operational design from verified live backup evidence", "not evidence of a live production backup" in RUNBOOK),
    ("runbook requires owner-approved RPO and RTO before launch", "Database RPO" in RUNBOOK and "Service RTO" in RUNBOOK),
    ("runbook requires encryption before off-host backup storage", "Encryption before data leaves the host" in RUNBOOK and "Off-host storage" in RUNBOOK),
    ("runbook requires isolated restore validation before production recovery", "segregated recovery environment" in RUNBOOK and "never the live database as the first test" in RUNBOOK),
    ("runbook prohibits deleting persistent volumes during routine operations", "Do not use `docker compose down -v`" in RUNBOOK),
    ("runbook documents MySQL first-initialization credential behavior", "Changing Compose environment values alone does not rotate credentials" in RUNBOOK),
    ("MySQL persistent volume remains declared", "atlas-mysql-data:" in COMPOSE and "atlas-mysql-data:/var/lib/mysql" in COMPOSE),
    ("production overlay does not remove or reinitialize the MySQL volume", "atlas-mysql-data" not in OVERLAY and "down -v" not in OVERLAY),
    ("CI restore drill dumps to a disposable file and a separate schema", "mktemp /tmp/codivara-restore-drill." in INTEGRATION and "codivara_restore_drill" in INTEGRATION),
    ("CI restore drill checks source and restored row counts and reviewed indexes", "SOURCE_COUNTS" in INTEGRATION and "RESTORED_COUNTS" in INTEGRATION and "RESTORED_INDEXES" in INTEGRATION),
    ("runbook explicitly limits CI restore evidence and keeps production ledger open", "CI-only logical dump/restore drill" in RUNBOOK and "evidence ledger OPEN" in RUNBOOK),
    ("recovery evidence template exists and forbids secret material", bool(TEMPLATE) and "Never record passwords" in TEMPLATE and "key material" in TEMPLATE),
    ("recovery evidence template requires backup identity, checksum and restore sign-off", all(term in TEMPLATE for term in ("Backup identifier", "SHA-256 checksum", "Restore approver", "RPO achieved", "RTO achieved"))),
    ("deployment instructions retain the explicit production-only preflight", "validate_production_environment.py" in DEPLOYMENT),
]


def main() -> int:
    failures = []
    for label, passed in CHECKS:
        print(("PASS" if passed else "FAIL") + " — " + label)
        if not passed:
            failures.append(label)
    print(f"\nProduction recovery contracts: {len(CHECKS)-len(failures)}/{len(CHECKS)} passed; {len(failures)} failed.")
    if failures:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
