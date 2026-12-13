#!/usr/bin/env python3
"""Fail-closed preflight for production Compose secrets; never prints secret values."""
from __future__ import annotations
import ipaddress
import os
import re
import sys
from urllib.parse import urlsplit

LOCAL_VALUES = {
    "DB_PASSWORD": "atlas_local_password",
    "MYSQL_ROOT_PASSWORD": "ChangeRootMe#2026",
    "JWT_SECRET": "BackendAtlas-Local-Development-Secret-Change-Before-Production-2026",
    "ADMIN_PASSWORD": "ChangeMe#2026",
}
SECRET_NAMES = ("DB_PASSWORD", "MYSQL_ROOT_PASSWORD", "JWT_SECRET", "ADMIN_PASSWORD")
REQUIRED_NAMES = (*SECRET_NAMES, "ADMIN_EMAIL", "CORS_ALLOWED_ORIGINS")


def _valid_https_origin(value: str) -> bool:
    if not value or value == "*" or value != value.strip():
        return False
    try:
        parsed = urlsplit(value)
        host = parsed.hostname
        if parsed.scheme.lower() != "https" or not host:
            return False
        if parsed.username is not None or parsed.password is not None:
            return False
        if parsed.query or parsed.fragment or parsed.path not in ("",):
            return False
        # Accessing .port also rejects malformed or out-of-range numeric ports.
        _ = parsed.port
        if parsed.netloc.endswith(":"):
            return False
        try:
            ipaddress.ip_address(host)
            return False
        except ValueError:
            pass
        host = host.lower()
        if host in {"localhost", "local"} or host.endswith((".localhost", ".local")):
            return False
        labels = host.split(".")
        return len(labels) >= 2 and all(
            re.fullmatch(r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?", label)
            for label in labels
        )
    except ValueError:
        return False


def validate_environment(env: dict[str, str]) -> list[str]:
    errors: list[str] = []
    for name in REQUIRED_NAMES:
        if not env.get(name, "").strip():
            errors.append(f"{name} is required and must not be blank")
    if errors:
        return errors

    for name in SECRET_NAMES:
        value = env[name]
        if value != value.strip() or any(ch.isspace() for ch in value):
            errors.append(f"{name} must not contain whitespace")
        if value == LOCAL_VALUES[name]:
            errors.append(f"{name} must not use the repository's local development default")

    if len(env["DB_PASSWORD"]) < 16:
        errors.append("DB_PASSWORD must contain at least 16 characters")
    if len(env["MYSQL_ROOT_PASSWORD"]) < 32:
        errors.append("MYSQL_ROOT_PASSWORD must contain at least 32 characters")
    if len(env["ADMIN_PASSWORD"]) < 16:
        errors.append("ADMIN_PASSWORD must contain at least 16 characters")
    if len(env["JWT_SECRET"].encode("utf-8")) < 32:
        errors.append("JWT_SECRET must contain at least 32 UTF-8 bytes")

    if len({env[name] for name in SECRET_NAMES}) != len(SECRET_NAMES):
        errors.append("DB, MySQL root, JWT and administrator secrets must all be distinct")

    email = env["ADMIN_EMAIL"].strip()
    if (email.count("@") != 1 or email.startswith("@") or email.endswith("@")
            or any(ch.isspace() for ch in email)):
        errors.append("ADMIN_EMAIL must be a valid non-local email address")
    else:
        domain = email.rsplit("@", 1)[1].lower()
        try:
            ipaddress.ip_address(domain)
            is_ip_literal = True
        except ValueError:
            is_ip_literal = False
        labels = domain.split(".")
        valid_dns = len(labels) >= 2 and all(
            re.fullmatch(r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?", label)
            for label in labels
        )
        if (not valid_dns or is_ip_literal or domain == "localhost"
                or domain.endswith((".localhost", ".local")) or domain == "local"):
            errors.append("ADMIN_EMAIL must use a valid non-local DNS domain")

    origins = [item.strip() for item in env["CORS_ALLOWED_ORIGINS"].split(",")]
    if not origins or any(not _valid_https_origin(item) for item in origins):
        errors.append("CORS_ALLOWED_ORIGINS must contain only explicit HTTPS application origins")
    return errors


def main() -> int:
    errors = validate_environment(dict(os.environ))
    if errors:
        for error in errors:
            print(f"FAIL: {error}", file=sys.stderr)
        return 1
    print("PASS: production environment variables satisfy preflight policy (secret values not displayed)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
