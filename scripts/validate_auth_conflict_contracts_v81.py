#!/usr/bin/env python3
"""Static checks for consistent, non-leaking registration uniqueness conflicts."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
AUTH = (ROOT / "backend/src/main/java/com/backendatlas/auth/AuthService.java").read_text(encoding="utf-8")
HANDLER = (ROOT / "backend/src/main/java/com/backendatlas/common/ApiExceptionHandler.java").read_text(encoding="utf-8")
AUTH_TEST = (ROOT / "backend/src/test/java/com/backendatlas/auth/AuthServiceTest.java").read_text(encoding="utf-8")
HANDLER_TEST = (ROOT / "backend/src/test/java/com/backendatlas/common/ApiExceptionHandlerStatusTest.java").read_text(encoding="utf-8")

CHECKS = [
    ("pre-existing duplicate registration email returns HTTP 409", "ResponseStatusException(HttpStatus.CONFLICT" in AUTH),
    ("duplicate check occurs before password hashing and persistence", AUTH.index("users.existsByEmailIgnoreCase(email)") < AUTH.index("passwordEncoder.encode(request.password())")),
    ("database integrity races are mapped to HTTP 409", "@ExceptionHandler(DataIntegrityViolationException.class)" in HANDLER and "response(HttpStatus.CONFLICT" in HANDLER),
    ("database constraint details are not returned to clients", "The request conflicts with an existing record or database constraint." in HANDLER and "ex.getMessage()" not in HANDLER.split("ResponseEntity<Map<String,Object>> conflict", 1)[1].split("@ExceptionHandler(AccessDeniedException.class)", 1)[0]),
    ("duplicate registration JUnit test asserts conflict and no persistence", "duplicateEmailReturnsConflictBeforePasswordHashingOrPersistence" in AUTH_TEST and "HttpStatus.CONFLICT" in AUTH_TEST),
    ("database conflict JUnit test checks safe generic response", "mapsDatabaseUniquenessAndIntegrityConflictsToSafeConflictResponse" in HANDLER_TEST and "private SQL" in HANDLER_TEST),
]

failed = []
for label, passed in CHECKS:
    print(("PASS" if passed else "FAIL") + " — " + label)
    if not passed:
        failed.append(label)
print(f"\nAuthentication conflict contracts: {len(CHECKS) - len(failed)}/{len(CHECKS)} passed; {len(failed)} failed.")
if failed:
    sys.exit(1)
print("Static source inspection only; JUnit and concurrent database tests require Maven/MySQL.")
