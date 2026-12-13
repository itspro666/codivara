#!/usr/bin/env python3
"""Unit tests for the production environment secret preflight."""
from __future__ import annotations
import unittest
from validate_production_environment import validate_environment

VALID = {
    "DB_PASSWORD": "unique-database-password-2026",
    "MYSQL_ROOT_PASSWORD": "unique-root-database-password-with-32-bytes",
    "JWT_SECRET": "unique-production-jwt-secret-with-at-least-32-bytes",
    "ADMIN_PASSWORD": "unique-admin-password-2026",
    "ADMIN_EMAIL": "codivara-admin@example.com",
    "CORS_ALLOWED_ORIGINS": "https://app.example.com,https://admin.example.com",
}


class ProductionEnvironmentTests(unittest.TestCase):
    def test_accepts_unique_strong_secrets_and_https_origins(self):
        self.assertEqual(validate_environment(VALID), [])

    def test_requires_every_variable(self):
        env = dict(VALID)
        del env["MYSQL_ROOT_PASSWORD"]
        self.assertTrue(any("MYSQL_ROOT_PASSWORD is required" in e for e in validate_environment(env)))

    def test_rejects_weak_mysql_root_password(self):
        env = dict(VALID, MYSQL_ROOT_PASSWORD="too-short")
        self.assertTrue(any("at least 32" in e for e in validate_environment(env)))

    def test_rejects_local_development_defaults(self):
        env = dict(VALID, MYSQL_ROOT_PASSWORD="ChangeRootMe#2026")
        self.assertTrue(any("local development default" in e for e in validate_environment(env)))

    def test_rejects_reused_secrets(self):
        env = dict(VALID, MYSQL_ROOT_PASSWORD=VALID["DB_PASSWORD"])
        self.assertTrue(any("must all be distinct" in e for e in validate_environment(env)))

    def test_rejects_weak_application_secrets(self):
        env = dict(VALID, DB_PASSWORD="short", ADMIN_PASSWORD="short", JWT_SECRET="tiny")
        errors = validate_environment(env)
        self.assertTrue(any("DB_PASSWORD" in e for e in errors))
        self.assertTrue(any("ADMIN_PASSWORD" in e for e in errors))
        self.assertTrue(any("JWT_SECRET" in e for e in errors))

    def test_rejects_local_or_malformed_cors_origins(self):
        for origin in ("http://app.example.com", "*", "https://localhost", "https://127.0.0.1",
                       "https://app.example.com/path", "https://user@app.example.com",
                       "https://app.example.com:99999", "https://app.example.com:",
                       "https://app.example.com,"):
            with self.subTest(origin=origin):
                env = dict(VALID, CORS_ALLOWED_ORIGINS=origin)
                self.assertTrue(any("CORS_ALLOWED_ORIGINS" in e for e in validate_environment(env)))

    def test_rejects_local_or_ip_admin_domain(self):
        for email in ("admin@service.local", "admin@127.0.0.1", "admin@bad_domain.com"):
            with self.subTest(email=email):
                env = dict(VALID, ADMIN_EMAIL=email)
                self.assertTrue(any("DNS domain" in e for e in validate_environment(env)))

    def test_does_not_accept_whitespace_in_secret(self):
        env = dict(VALID, MYSQL_ROOT_PASSWORD=" " + VALID["MYSQL_ROOT_PASSWORD"])
        self.assertTrue(any("whitespace" in e for e in validate_environment(env)))


if __name__ == "__main__":
    unittest.main(verbosity=2)
