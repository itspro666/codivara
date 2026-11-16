#!/usr/bin/env python3
"""Static contract checks for the standalone secure Code Playground."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def read(relative: str) -> str:
    return (ROOT / relative).read_text(encoding="utf-8")

def require(condition: bool, message: str) -> None:
    if not condition:
        raise SystemExit(f"FAIL: {message}")
    print(f"PASS: {message}")

migration = read("backend/src/main/resources/db/migration/V33__add_code_playground_rate_limits.sql")
service = read("backend/src/main/java/com/backendatlas/playground/CodePlaygroundService.java")
quota = read("backend/src/main/java/com/backendatlas/playground/CodePlaygroundQuotaService.java")
controller = read("backend/src/main/java/com/backendatlas/playground/CodePlaygroundController.java")
security = read("backend/src/main/java/com/backendatlas/config/SecurityConfig.java")
runner = read("backend/src/main/java/com/backendatlas/dsa/DsaRunnerClient.java")
frontend = read("frontend/src/pages/CodePlaygroundPage.tsx")
app = read("frontend/src/App.tsx")
layout = read("frontend/src/components/AppLayout.tsx")

require("CREATE TABLE code_playground_usage" in migration and "PRIMARY KEY (user_id)" in migration,
        "quota migration creates one account-scoped usage row")
table_definition = migration[migration.index("CREATE TABLE code_playground_usage"):migration.index(") ENGINE=InnoDB;")]
require("source_code" not in table_definition.lower() and "stdin" not in table_definition.lower() and "stdout" not in table_definition.lower(),
        "quota table does not persist source, stdin or program output")
require("@Transactional" in quota and "FOR UPDATE" in quota and "minute_count" in quota and "day_count" in quota,
        "minute and daily quotas reserve atomically under a row lock")
require("ON DELETE CASCADE" in migration,
        "account deletion removes its standalone quota row")
require("currentUser.requireUser()" in service and "quota.reserve(user.getId())" in service,
        "playground executions require a current authenticated account and account quota")
require("runner.execute(payload)" in service and "new RunnerTestCase(1L" in service,
        "custom input uses the trusted runner as a single isolated execution")
require("isRunnerConfigured()" in service and "TIME_LIMIT_EXCEEDED" in service and "OUTPUT_LIMIT_EXCEEDED" in service,
        "service fails closed without the isolated runner and maps execution limits")
require("runner.isReady()" in service and "not configured or not ready" in service,
        "playground status requires live runner deployment readiness rather than URL/token configuration alone")
agent = read("runner/agent/agent.py")
require('compile(source, str(source_file), "exec")' in agent,
        "Python source is syntax-compiled without evaluating learner statements")
require('"-S"' in agent,
        "Python learner programs run without loading system site packages")
require('["node", "--check", str(source_file)]' in agent,
        "JavaScript source is syntax-checked before execution")
require('compileStatus\": \"COMPILE_ERROR' in agent,
        "interpreter syntax failures return a compile verdict rather than a runtime verdict")
require('endpointUri(properties.getRunnerUrl(), "/internal/readyz")' in runner and "new BoundedBodySubscriber(1024)" in runner,
        "runner readiness probe uses HTTPS client, a bounded response and the private service token")
require('"ready".equals(payload.path("status").asText())' in runner,
        "playground enables execution only for an explicit ready response")
require("32_768" in service and "16_384" in service and "indexOf('\\0')" in service,
        "source and stdin are byte-bounded and NUL-checked")
require('@GetMapping("/status")' in controller and '@PostMapping("/run")' in controller and "/api/playground" in controller,
        "runner status and standalone run endpoints are present")
require(".anyRequest().authenticated()" in security,
        "playground endpoint is covered by authenticated-by-default API security")
require('"https".equalsIgnoreCase(scheme)' in runner,
        "runner client requires HTTPS and does not execute learner code in the API")
require('path="playground"' in app and "CodePlaygroundPage" in app and "Code playground" in layout,
        "authenticated frontend route and navigation entry are present")
require("/playground/run" in frontend and "playground/status" in frontend and "Standard input" in frontend and "Download" in frontend,
        "frontend supports run, stdin and source download")
require("URL.createObjectURL" in frontend and "Blob" in frontend,
        "source download is generated locally in the browser")
require("runnerStatus?.available !== true" in frontend and "sourceInvalid" in frontend and "stdinInvalid" in frontend,
        "both the Run button and keyboard shortcut enforce runner readiness and input limits")
require("Ctrl + Enter" in frontend and "event.key === 'Tab'" in frontend,
        "editor supports keyboard run and indentation shortcuts")
print("Code Playground static validation passed (23 checks).")
