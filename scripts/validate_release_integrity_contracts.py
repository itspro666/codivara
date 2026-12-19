#!/usr/bin/env python3
"""Validate Codivara release-integrity workflow and publication safety contracts."""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    checks = 0

    def check(condition: bool, message: str) -> None:
        nonlocal checks
        checks += 1
        if not condition:
            raise SystemExit(f"FAIL: {message}")
        print(f"PASS: {message}")

    ci = (ROOT / ".github/workflows/ci.yml").read_text(encoding="utf-8")
    supply = (ROOT / ".github/workflows/supply-chain-security.yml").read_text(encoding="utf-8")
    release = (ROOT / ".github/workflows/release-integrity.yml").read_text(encoding="utf-8")
    dependabot = (ROOT / ".github/dependabot.yml").read_text(encoding="utf-8")
    compose = (ROOT / "docker-compose.production.yml").read_text(encoding="utf-8")
    root_dockerignore = (ROOT / ".dockerignore").read_text(encoding="utf-8")

    action_refs = []
    for path in (ROOT / ".github/workflows").glob("*.yml"):
        workflow = path.read_text(encoding="utf-8")
        action_refs.extend((path.name, ref, digest) for ref, digest in re.findall(
            r"^\s*uses:\s*([^\s#]+)@([0-9a-f]{40})(?:\s+#.*)?$", workflow, re.MULTILINE
        ))
        unpinned = re.findall(
            r"^\s*uses:\s*([^\s#]+)@([^\s#]+)\s*$", workflow, re.MULTILINE
        )
        check(not unpinned, f"{path.name}: every GitHub Action uses a full 40-character commit SHA")
    check(bool(action_refs), "workflow action references were discovered")

    frontend_package = ROOT / "frontend/package.json"
    frontend_lock = ROOT / "frontend/package-lock.json"
    frontend_docker = (ROOT / "frontend/Dockerfile").read_text(encoding="utf-8")
    release_plan = (ROOT / "docs/RELEASE_ACCEPTANCE_PLAN_V93.md").read_text(encoding="utf-8")
    if frontend_lock.is_file():
        check("npm ci" in ci and "npm ci" in frontend_docker,
              "committed frontend lockfile is consumed by both CI and Docker with npm ci")
    else:
        check("Frontend dependency reproducibility — OPEN" in release_plan
              and "no committed npm lockfile" in release_plan.lower()
              and "npm install --no-audit --no-fund" in ci
              and "npm install --no-audit --no-fund" in frontend_docker,
              "missing frontend lockfile is explicitly recorded as an open release blocker; no fake lockfile is accepted")
    check("npm audit --audit-level=high" in ci,
          "resolved frontend dependency graph is audited at HIGH severity or above")
    frontend_docker = (ROOT / "frontend/Dockerfile").read_text(encoding="utf-8")
    frontend_nginx = (ROOT / "frontend/nginx.conf").read_text(encoding="utf-8")
    check("nginxinc/nginx-unprivileged:" in frontend_docker
          and "USER 101:101" in frontend_docker
          and "EXPOSE 8080" in frontend_docker
          and "listen 8080;" in frontend_nginx,
          "frontend Nginx image and listener run as non-root on port 8080")
    backend_pom = (ROOT / "backend/pom.xml").read_text(encoding="utf-8")
    check("<artifactId>lz4-java</artifactId>" in backend_pom
          and "<version>1.11.4</version>" in backend_pom
          and "<artifactId>snappy-java</artifactId>" in backend_pom
          and "<version>1.1.10.12</version>" in backend_pom,
          "transitive LZ4 and Snappy dependencies are pinned to patched releases")
    check("python scripts/validate_release_integrity_contracts.py" in ci,
          "release-integrity policy validator is part of the main CI contract job")
    check("for file in .dockerignore backend/.dockerignore frontend/.dockerignore; do" in ci,
          "CI checks secret exclusions for every Docker build context")
    for entry in (".env", ".env.*", "**/.env", "**/.env.*", "**/secrets/**",
                  "**/*.pem", "**/*.key", "**/*.p12", "**/*.pfx"):
        check(entry in root_dockerignore, f"root Docker context excludes {entry}")

    check("pull_request:" in supply and "push:" in supply,
          "supply-chain scans run for pull requests and pushed commits")
    check("name: Dependency review" in supply and "fail-on-severity: high" in supply,
          "dependency review blocks new HIGH and CRITICAL dependency advisories")
    check("name: Dependency and container security" in supply,
          "container-security workflow exposes a stable required-check name")
    check("version: v0.76.2" in supply and "severity: HIGH,CRITICAL" in supply
          and "exit-code: '1'" in supply,
          "Trivy scanner version and blocking severity policy are pinned")
    check("trivy config --severity HIGH,CRITICAL --exit-code 1" in supply
          and "scan-type: image" in supply,
          "Trivy scans deployment configuration and built container images independently")
    for image in ("backend", "frontend", "runner-control", "runner-agent"):
        check(f"codivara/{image}:security" in supply,
              f"{image} image is built and vulnerability-scanned in CI")
    check("packages: write" not in supply and "id-token: write" not in supply,
          "PR/push security scans cannot publish packages or mint release signing identity")

    check("release:" in release and "types: [published]" in release,
          "release image publishing requires an explicit published GitHub Release event")
    check("pull_request:" not in release and "workflow_dispatch:" not in release,
          "release publishing is not exposed to PR code or generic manual dispatch")
    check("environment:\n      name: codivara-release" in release,
          "container publishing is isolated behind the protected codivara-release environment")
    check("RELEASE_SIGNING_PUBLIC_KEY" in release and "RELEASE_SIGNER_FINGERPRINT" in release
          and "git verify-tag --raw" in release,
          "release tag is verified against an explicitly configured signer")
    check("git merge-base --is-ancestor" in release and "refs/remotes/origin/main" in release,
          "release tag target must already be reachable from main")
    check("provenance: mode=max" in release and "sbom: true" in release
          and "actions/attest-build-provenance@" in release,
          "release images carry BuildKit provenance, SBOM and GitHub provenance attestations")
    check("cosign sign --yes" in release and "cosign verify" in release
          and "gh attestation verify" in release,
          "release image digests are signed and both signature and provenance are verified")
    check(":sha-${{ github.sha }}" in release and ":latest" not in release,
          "release images use source-commit tags and no mutable latest tag")
    check("codivara-runner" not in release and "runner-agent" not in release
          and "runner-control" not in release,
          "runner images are not published before live sandbox certification")
    check("kubectl " not in release and "helm " not in release
          and "docker compose up" not in release,
          "release workflow builds artifacts only and contains no deployment command")

    for ecosystem in ("github-actions", "maven", "npm", "pip", "docker"):
        check(f"package-ecosystem: {ecosystem}" in dependabot,
              f"Dependabot weekly update coverage includes {ecosystem}")
    check('JUDGE_ENABLED: "false"' in compose,
          "production Compose keeps the judge explicitly disabled")

    print(f"Codivara release-integrity validation: {checks}/{checks} passed")
    print("Static policy validation only; hosted scanning, environment approvals and repository ruleset enforcement are separate gates.")


if __name__ == "__main__":
    main()
