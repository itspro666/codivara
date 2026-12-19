#!/usr/bin/env python3
"""Dependency-free structural regression checks for Codivara backend security contracts.

These checks complement (but do not replace) Maven/JUnit, database, API, and deployment tests.
Only the explicitly named Java source files are read. Environment files are never opened.
"""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
FILES = {
    "security": ROOT / "backend/src/main/java/com/backendatlas/config/SecurityConfig.java",
    "jwt": ROOT / "backend/src/main/java/com/backendatlas/security/JwtAuthenticationFilter.java",
    "judge": ROOT / "backend/src/main/java/com/backendatlas/dsa/DsaJudgeService.java",
    "reservation": ROOT / "backend/src/main/java/com/backendatlas/dsa/DsaSubmissionReservationService.java",
    "playground": ROOT / "backend/src/main/java/com/backendatlas/playground/CodePlaygroundService.java",
    "quota": ROOT / "backend/src/main/java/com/backendatlas/playground/CodePlaygroundQuotaService.java",
    "runner": ROOT / "backend/src/main/java/com/backendatlas/dsa/DsaRunnerClient.java",
}
SOURCE = {key: path.read_text(encoding="utf-8") for key, path in FILES.items()}

CHECKS = [
    ("admin API requires ADMIN role", lambda: '.requestMatchers("/api/admin/**").hasRole("ADMIN")' in SOURCE["security"]),
    ("JWT identity is loaded from the current database record", lambda: "users.findById(accountId)" in SOURCE["jwt"] and ".filter(AppUser::isEnabled)" in SOURCE["jwt"]),
    ("JWT authorization role comes from the database", lambda: ".ifPresent(this::grantDatabaseRole)" in SOURCE["jwt"] and 'List.of("USER", "ADMIN")' in SOURCE["jwt"]),
    ("submission details are scoped by public id and owner id", lambda: "WHERE s.public_id=? AND s.user_id=?" in SOURCE["judge"]),
    ("learner submission results exclude hidden rows", lambda: "r.is_hidden=FALSE" in SOURCE["judge"]),
    ("hidden testcase output and diagnostics are discarded before persistence", lambda: "hidden ? null : actualOutput, hidden ? null : failure, hidden" in SOURCE["judge"]),
    ("learner config only returns approved visible sample cases", lambda: "status='APPROVED' AND is_hidden=FALSE" in SOURCE["judge"]),
    ("reservation only snapshots approved cases with a hard cap", lambda: "status='APPROVED'" in SOURCE["reservation"] and "LIMIT 50" in SOURCE["reservation"]),
    ("reservation locks the account row before checking quotas", lambda: "FROM app_users WHERE id=? FOR UPDATE" in SOURCE["reservation"]),
    ("submission quotas are account-scoped", lambda: "WHERE user_id=? AND submitted_at" in SOURCE["reservation"]),
    ("playground quota row is locked for concurrent reservations", lambda: "FROM code_playground_usage WHERE user_id=? FOR UPDATE" in SOURCE["quota"]),
    ("playground source and input are bounded in UTF-8 bytes", lambda: "sourceBytes.length > 32_768" in SOURCE["playground"] and "stdinBytes.length > 16_384" in SOURCE["playground"]),
    ("playground requires a successful zero exit code", lambda: "if (result.exitCode() != 0) yield \"RUNTIME_ERROR\"" in SOURCE["playground"]),
    ("playground fails closed on null or out-of-range metrics", lambda: "result.executionTimeMs() < 0" in SOURCE["playground"] and "result.memoryMb() > 4096" in SOURCE["playground"]),
    ("playground independently enforces server time, memory and output limits", lambda: "result.executionTimeMs() > timeLimit" in SOURCE["playground"] and "result.memoryMb() > memoryLimit" in SOURCE["playground"] and "result.stdout().getBytes(StandardCharsets.UTF_8).length > outputLimit" in SOURCE["playground"]),
    ("playground response truncation uses the configured output byte budget", lambda: "safeOutput(result.stdout(), outputLimit)" in SOURCE["playground"] and "safeOutput(result.stderr(), outputLimit)" in SOURCE["playground"]),
    ("playground UTF-8 truncation preserves complete code points", lambda: "(bytes[safeLength] & 0xC0) == 0x80" in SOURCE["playground"]),
    ("runner redirects are disabled", lambda: "followRedirects(HttpClient.Redirect.NEVER)" in SOURCE["runner"]),
    ("runner endpoint requires HTTPS", lambda: '"https".equalsIgnoreCase(scheme)' in SOURCE["runner"]),
    ("runner HTTP response is bounded before parsing", lambda: "new BoundedBodySubscriber(MAX_RESPONSE_BYTES)" in SOURCE["runner"]),
]

failed = []
for label, check in CHECKS:
    passed = bool(check())
    print(("PASS" if passed else "FAIL") + " — " + label)
    if not passed:
        failed.append(label)

print(f"\nBackend security structural checks: {len(CHECKS) - len(failed)}/{len(CHECKS)} passed; {len(failed)} failed.")
if failed:
    sys.exit(1)
