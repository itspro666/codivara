#!/usr/bin/env python3
"""Static contract checks for the Codivara platform-stabilization baseline.

These checks inspect project source and workflow definitions only. The separate
Docker integration workflow exercises runtime behavior against MySQL and Compose.
"""
from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
checks = 0


def require(path: str, fragment: str, explanation: str) -> None:
    global checks
    content = (ROOT / path).read_text(encoding="utf-8")
    if fragment not in content:
        raise SystemExit(f"FAIL: {explanation} ({path}: missing {fragment!r})")
    checks += 1


def forbid(path: str, fragment: str, explanation: str) -> None:
    global checks
    content = (ROOT / path).read_text(encoding="utf-8")
    if fragment in content:
        raise SystemExit(f"FAIL: {explanation} ({path}: found {fragment!r})")
    checks += 1


# JWT signature, claim shape, issue/expiry time and hard lifetime cap.
for fragment, label in [
    ("HmacSHA256", "JWT signature uses HMAC-SHA256"),
    ("MessageDigest.isEqual", "JWT signature comparison is constant-time"),
    ("MAX_ACCESS_TOKEN_SECONDS = 24 * 60 * 60", "24-hour maximum token age is defined"),
    ("Math.min(expirationMinutes, MAX_ACCESS_TOKEN_SECONDS / 60)", "configured token lifetime is capped"),
    ("issuedAt > now", "future-issued tokens are rejected"),
    ("expiresAt <= now", "expired tokens are rejected"),
    ("lifetime > MAX_ACCESS_TOKEN_SECONDS", "overlong token lifetimes are rejected"),
    ("claims.containsKey(\"nbf\")", "not-before is validated when present"),
    ("claims.get(\"uid\")", "account ID claim is required"),
    ("claims.get(\"sub\")", "subject claim is required"),
]:
    require("backend/src/main/java/com/backendatlas/security/JwtService.java", fragment, label)

# Stateless API authentication and authorization status semantics.
for fragment, label in [
    (".authenticationEntryPoint(new HttpStatusEntryPoint(HttpStatus.UNAUTHORIZED))", "unauthenticated requests return 401"),
    (".accessDeniedHandler((request, response, accessDeniedException)", "authenticated authorization failures use a dedicated 403 handler"),
    ("response.setStatus(HttpStatus.FORBIDDEN.value())", "authenticated authorization failures return 403"),
]:
    require("backend/src/main/java/com/backendatlas/config/SecurityConfig.java", fragment, label)

# Per-request database account state and authority resolution.
for fragment, label in [
    ("private final AppUserRepository users", "JWT filter depends on account repository"),
    ("users.findById(accountId)", "account is looked up by token account ID"),
    ("AppUser::isEnabled", "disabled accounts are rejected"),
    ("account.getId().equals(accountId)", "database account ID must match token ID"),
    ("account.getEmail().equalsIgnoreCase(tokenEmail)", "token subject must match database email"),
    ("account.getRole()", "authority is derived from database role"),
    ("ROLE_\" + role", "Spring authority uses database role"),
]:
    require("backend/src/main/java/com/backendatlas/security/JwtAuthenticationFilter.java", fragment, label)
for fragment, label in [
    ("roleDowngradeTakesEffectOnTheVeryNextRequest", "role downgrade regression test exists"),
    ("disabledAccountCannotUseAnAlreadyIssuedToken", "disabled-account regression test exists"),
    ("mismatchedTokenEmailCannotAuthenticateAnotherAccountId", "subject mismatch regression test exists"),
    ("accountIdReturnedByRepositoryMustMatchTokenIdentity", "account-ID mismatch regression test exists"),
]:
    require("backend/src/test/java/com/backendatlas/security/JwtAuthenticationFilterTest.java", fragment, label)

# Manual attestation provenance and publication enforcement.
for fragment, label in [
    ("ADD COLUMN evidence_origin VARCHAR(24) NOT NULL DEFAULT 'MANUAL_ATTESTED'", "evidence origin is persisted"),
    ("ADD COLUMN runner_id VARCHAR(120) NULL", "trusted runner identity has a schema field"),
    ("ADD COLUMN observed_result VARCHAR(20) NULL", "human-observed outcome is preserved separately from attestation type"),
    ("SET observed_result = CASE", "pre-existing reported execution outcomes are preserved during migration"),
    ("'MANUAL_ATTESTED', 'TRUSTED_RUNNER'", "evidence origins are constrained"),
    ("execution_status = 'MANUAL_ATTESTED'", "legacy evidence is conservatively downgraded to manual"),
    ("code_verification_status = 'PENDING'", "orphaned legacy VERIFIED flags are reset to pending"),
    ("NOT EXISTS (", "only evidence-free legacy flags are reset to pending"),
]:
    require("backend/src/main/resources/db/migration/V10__classify_manual_code_attestations.sql", fragment, label)
for fragment, label in [
    ('"MANUAL_ATTESTED".equals(submittedStatus)', "manual endpoint only accepts manual attestations"),
    ("evidence_origin", "manual evidence provenance is stored"),
    ("code_verification_status='MANUAL_ATTESTED'", "manual observations do not mark code verified"),
    ("observed_result", "manual reported result is stored separately from evidence provenance"),
    ("evidence_origin='TRUSTED_RUNNER'", "publication requires trusted runner provenance"),
    ("runner_id IS NOT NULL", "publication requires runner identity"),
    ("execution_status='PASSED' AND exit_code=0", "publication requires a passing zero-exit execution"),
]:
    require("backend/src/main/java/com/backendatlas/content/LearningContentAdminController.java", fragment, label)

# Browser security headers.
for fragment, label in [
    ("Content-Security-Policy", "CSP header is configured"),
    ("frame-ancestors 'none'", "CSP blocks framing"),
    ("script-src 'self'", "scripts are same-origin"),
    ("X-Content-Type-Options", "MIME sniffing protection is enabled"),
    ("X-Frame-Options", "legacy clickjacking protection is enabled"),
    ("Referrer-Policy", "referrer policy is configured"),
    ("Permissions-Policy", "browser permissions are restricted"),
    ("Cross-Origin-Resource-Policy", "same-origin resource policy is configured"),
]:
    require("frontend/nginx.conf", fragment, label)

# Docker build-context exclusions in both application images.
for filename in ("backend/.dockerignore", "frontend/.dockerignore"):
    for fragment in (".env", ".env.*", "**/.env", "**/.env.*", "**/secrets", "**/*.pem", "**/*.key"):
        require(filename, fragment, f"{filename} excludes sensitive build-context pattern {fragment}")

# Runtime image refreshes patched Alpine packages before shipping the JRE.
require("backend/Dockerfile", "RUN apk upgrade --no-cache", "backend runtime image upgrades Alpine security packages")
require("runner/Dockerfile.control", "apt-get upgrade -y --no-install-recommends", "runner control image upgrades Debian security packages")
require("runner/Dockerfile.agent", "apt-get upgrade -y --no-install-recommends", "runner execution image upgrades Debian security packages")
require("runner/Dockerfile.agent", "rm -rf /usr/lib/node_modules/npm /usr/share/nodejs/npm /usr/bin/npm /usr/bin/npx", "runner execution image removes unused npm package manager and bundled dependencies")

# Quiz candidate windows are sampled proportional to the number of eligible rows.
for fragment, label in [
    ("nextLong(candidatePage.getTotalElements())", "quiz candidate page is selected from a uniform candidate position"),
    ("randomCandidate/500L", "quiz page probability is weighted by actual page population"),
]:
    require("backend/src/main/java/com/backendatlas/learning/LearningService.java", fragment, label)

# Abandoned judge reservations are finalized after a bounded recovery window.
for fragment, label in [
    ("@Scheduled(fixedDelay = 60_000L)", "stale judge submission reconciliation runs periodically"),
    ("WHERE verdict='RUNNING'", "reconciliation only targets running judge submissions"),
    ("submitted_at < CURRENT_TIMESTAMP(6) - INTERVAL 10 MINUTE", "reconciliation requires a ten-minute stale age"),
    ("finished_at=CURRENT_TIMESTAMP(6)", "reconciliation stamps a terminal completion time"),
    ("ORDER BY submitted_at, id", "stale reconciliation processes oldest reservations first"),
    ("LIMIT 500", "stale reconciliation uses bounded batches"),
]:
    require("backend/src/main/java/com/backendatlas/dsa/DsaStaleSubmissionReconciler.java", fragment, label)
for fragment, label in [
    ("CREATE INDEX idx_dsa_submission_verdict_time", "stale judge reconciliation index is created"),
    ("ON dsa_code_submissions (verdict, submitted_at)", "stale judge index matches reconciliation predicate"),
]:
    require("backend/src/main/resources/db/migration/V52__index_stale_dsa_submissions.sql", fragment, label)

# Quiz session retention is bounded, indexed and preserves attempt history.
for fragment, label in [
    ("@Scheduled(fixedDelay = 300_000L)", "quiz session retention runs periodically"),
    ("submitted_at IS NOT NULL", "submitted quiz sessions use their own retention predicate"),
    ("submitted_at IS NULL", "abandoned quiz sessions use their own retention predicate"),
    ("LIMIT 500", "quiz session cleanup is bounded per statement"),
]:
    require("backend/src/main/java/com/backendatlas/learning/ExpiredQuizSessionReconciler.java", fragment, label)
for fragment, label in [
    ("CREATE INDEX idx_quiz_session_submitted_retention", "submitted quiz retention index is created"),
    ("ON quiz_sessions (submitted_at, id)", "submitted retention index matches cleanup ordering"),
    ("CREATE INDEX idx_quiz_session_expiry_retention", "abandoned quiz retention index is created"),
    ("ON quiz_sessions (expires_at, id)", "abandoned retention index matches cleanup ordering"),
]:
    require("backend/src/main/resources/db/migration/V53__index_quiz_session_retention.sql", fragment, label)

# Review scheduling and last-reviewed metadata share one authoritative timestamp.
require("backend/src/main/java/com/backendatlas/learning/LearningService.java", "item.update(status,next,now)", "review state uses the same timestamp as next-review calculation")
for fragment, label in [
    ("this.lastReviewedAt=Objects.requireNonNull(reviewedAt, \"reviewedAt\")", "progress stores the supplied authoritative review timestamp"),
    ("this.nextReviewAt=Objects.requireNonNull(nextReviewAt, \"nextReviewAt\")", "progress requires a scheduled next-review timestamp"),
]:
    require("backend/src/main/java/com/backendatlas/learning/QuestionProgress.java", fragment, label)

# Judge testcase rows and terminal submission verdict are persisted atomically.
for fragment, label in [
    ("new TransactionTemplate(transactionManager)", "judge result persistence has an explicit transaction boundary"),
    ("resultTransaction.execute(status ->", "judge result writes execute in one transaction"),
    ("WHERE id=? AND verdict='RUNNING'", "post-rollback failure marking only changes running reservations"),
]:
    require("backend/src/main/java/com/backendatlas/dsa/DsaJudgeService.java", fragment, label)

# Stable tie-breaker keeps due-review pages deterministic when timestamps collide.
require("backend/src/main/java/com/backendatlas/learning/QuestionProgressRepository.java", "order by p.nextReviewAt asc, p.id asc", "due-review queries use a unique stable pagination order")

# Four independent CI jobs and high-value integration assertions.
workflow = ".github/workflows/ci.yml"
for fragment, label in [
    ("content-validation:", "content validation CI job exists"),
    ("backend:", "backend Maven CI job exists"),
    ("frontend:", "frontend build CI job exists"),
    ("docker-integration:", "Docker integration CI job exists"),
    ("mvn --batch-mode --no-transfer-progress verify", "CI runs Maven verification"),
    ("npm run typecheck", "CI runs frontend type-check"),
    ("npm run build", "CI builds frontend for production"),
    ("codivara-no-restart.yml", "CI starts the Compose stack with a one-shot backend failure diagnostic"),
    ("docker compose down --remove-orphans", "CI shuts down without deleting named volumes"),
]:
    require(workflow, fragment, label)

integration = "scripts/ci_docker_integration.py"
for fragment, label in [
    ("/api/auth/register", "registration integration coverage exists"),
    ("JWT with modified role claim and unchanged signature is rejected", "JWT signature-tampering integration coverage exists"),
    ("valid USER token cannot invoke administrator endpoint", "valid USER authorization integration coverage exists"),
    ("database role downgrade removes ADMIN access on next request", "role downgrade integration coverage exists"),
    ("disabled account cannot use an existing token", "disabled-token integration coverage exists"),
    ("/api/admin/learning-content/reference", "admin content creation integration coverage exists"),
    ("/api/admin/learning-content/source-review", "source-review integration coverage exists"),
    ("/api/admin/learning-content/review", "editorial review integration coverage exists"),
    ("falsely_automated", "manual API direct automated-status rejection coverage exists"),
    ("manual evidence endpoint rejects caller-asserted automated PASSED status", "manual API rejects caller-asserted automated status"),
    ("MANUAL_ATTESTED evidence cannot publish code-bearing content", "publication restriction integration coverage exists"),
    ("/api/search", "universal search integration coverage exists"),
    ("DRAFT content is excluded", "draft exclusion from search is tested"),
]:
    require(integration, fragment, label)

# Preserve the existing project and Docker data identities.
for fragment, label in [
    ("name: backend-atlas", "Compose project name is preserved"),
    ("atlas-mysql-data:", "MySQL data volume is preserved"),
    ("atlas-redis-data:", "Redis data volume is preserved"),
    ("atlas-kafka-data-v2:", "Kafka data volume is preserved"),
]:
    require("docker-compose.yml", fragment, label)

# DSA account-wide rolling submission limits use a matching composite index.
for fragment, label in [
    ("WHERE user_id=? AND submitted_at >= CURRENT_TIMESTAMP(6) - INTERVAL 1 MINUTE", "minute rate limiter scopes submissions by account and timestamp"),
    ("WHERE user_id=? AND submitted_at >= CURRENT_TIMESTAMP(6) - INTERVAL 1 DAY", "daily rate limiter scopes submissions by account and timestamp"),
]:
    require("backend/src/main/java/com/backendatlas/dsa/DsaSubmissionReservationService.java", fragment, label)
for fragment, label in [
    ("CREATE INDEX idx_dsa_submission_user_time", "DSA rate-limit index is created"),
    ("ON dsa_code_submissions (user_id, submitted_at)", "DSA rate-limit index matches account/time predicates"),
]:
    require("backend/src/main/resources/db/migration/V51__index_dsa_submission_account_rate_limits.sql", fragment, label)

print(f"Platform stabilization contracts: {checks} passed, 0 failed")
print("Static contract verification only; Docker runtime tests are a separate CI job.")
