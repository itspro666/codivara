#!/usr/bin/env python3
"""Static regression checks for locale-safe emails and BCrypt registration byte limits.

These checks complement the Java/Node unit tests. They do not replace Maven or a
browser build. Only named source files are read; environment files are never opened.
"""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
FILES = {
    "auth": ROOT / "backend/src/main/java/com/backendatlas/auth/AuthService.java",
    "dtos": ROOT / "backend/src/main/java/com/backendatlas/common/ApiDtos.java",
    "auth_test": ROOT / "backend/src/test/java/com/backendatlas/auth/AuthServiceTest.java",
    "policy": ROOT / "frontend/src/lib/passwordPolicy.ts",
    "register": ROOT / "frontend/src/pages/RegisterPage.tsx",
    "login": ROOT / "frontend/src/pages/LoginPage.tsx",
    "frontend_test": ROOT / "frontend/tests/passwordPolicy.test.mjs",
}
SOURCE = {key: path.read_text(encoding="utf-8") for key, path in FILES.items()}

CHECKS = [
    ("email normalization uses Locale.ROOT", "toLowerCase(Locale.ROOT)" in SOURCE["auth"]),
    ("registration validates password UTF-8 byte length", "getBytes(StandardCharsets.UTF_8).length > 72" in SOURCE["auth"]),
    ("registration applies byte validation before persistence and hashing", SOURCE["auth"].index("validateBcryptPasswordLength(request.password())") < SOURCE["auth"].index("users.saveAndFlush(") and SOURCE["auth"].index("validateBcryptPasswordLength(request.password())") < SOURCE["auth"].index("passwordEncoder.encode(")),
    ("registration keeps the existing 8–72 character DTO constraints", "@NotBlank @Size(min=8,max=72) String password" in SOURCE["dtos"]),
    ("backend unit tests cover exact 72-byte and over-limit Unicode cases", "registrationNormalizesEmailIndependentOfDefaultLocaleAndAcceptsExactBcryptByteLimit" in SOURCE["auth_test"] and "registrationRejectsPasswordWhoseUtf8EncodingWouldExceedBcryptLimit" in SOURCE["auth_test"]),
    ("frontend policy uses TextEncoder byte counts", "new TextEncoder().encode(password).byteLength" in SOURCE["policy"]),
    ("registration UI blocks over-limit passwords before API submission", "isPasswordWithinBcryptByteLimit(password)" in SOURCE["register"]),
    ("frontend tests cover ASCII and multibyte byte boundaries", "'a'.repeat(72)" in SOURCE["frontend_test"] and "'😀'.repeat(19)" in SOURCE["frontend_test"]),
    ("existing login password flow is not modified by the registration limit", "passwordPolicy" not in SOURCE["login"] and "isPasswordWithinBcryptByteLimit" not in SOURCE["login"]),
]

failed = []
for label, passed in CHECKS:
    print(("PASS" if passed else "FAIL") + " — " + label)
    if not passed:
        failed.append(label)

print(f"\nAuthentication registration contracts: {len(CHECKS) - len(failed)}/{len(CHECKS)} passed; {len(failed)} failed.")
if failed:
    sys.exit(1)
