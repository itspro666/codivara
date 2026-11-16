# Codivara learner code judge — trusted runner integration

## Security boundary

Codivara's Spring Boot API does **not** compile or execute learner source code. It sends source code to a separately hosted trusted runner over HTTPS. The runner is disabled by default (`JUDGE_ENABLED=false`) and submissions remain unavailable until the deployment operator configures a trusted endpoint and token through the runtime environment or a secret manager. No `.env` file is required by this integration, and no credentials belong in source control.

Do not expose the host Docker socket to the Codivara API container. Do not execute learner code with `ProcessBuilder`, a shell, `Runtime.exec`, an in-process interpreter, or a shared long-lived application process. The runner must be deployed as a separate security boundary, preferably on dedicated worker nodes. A Docker-socket-based runner can grant a compromised worker control of the Docker host; the runner operator must assess that risk and isolate its execution daemon from application infrastructure.

The trusted runner must create a disposable environment per submission (or per execution batch) and apply at least the following controls:

- Non-root execution, immutable/pinned toolchain images, a read-only base filesystem and a bounded temporary workspace.
- No outbound or inbound network access from submitted programs, including DNS and metadata endpoints.
- CPU quota, memory cap, process/PID cap, wall-clock timeout, compile timeout and output byte cap.
- Restricted Linux capabilities, seccomp/AppArmor or an equivalent mandatory sandbox, no host mounts and no credentials in the sandbox.
- Kill the full process tree on timeout; destroy the workspace and container after completion.
- Do not log source code, testcase payloads, environment variables, compiler output containing secrets, or hidden testcase values. Do not retain source code after execution.
- Authenticate the Codivara service using a high-entropy bearer token (at least 32 characters) over TLS. Never accept a token from the browser. Do not follow redirects.
- Enforce independent global and per-tenant concurrency limits, queue backpressure and abuse monitoring.

Containerization alone is not a complete hostile-code sandbox. The runner implementation and host/kernel boundary must be reviewed and penetration-tested before production use. The repository now includes a separate FastAPI control plane, Kubernetes Job/Secret coordinator, one-case execution agent, digest-pinned image placeholders, gVisor Pod specification and namespace/network-policy/RBAC templates. The control ingress template requires a backend static-egress CIDR allow-list; a separate control-plane egress policy permits only CoreDNS and the Kubernetes API. A separate low-privilege janitor CronJob runs once per minute and deletes only managed execution Jobs older than 180 seconds. Its dedicated Role permits `list` and `delete` on `batch/jobs` only; it has no Secret permissions and never lists Secret resources. Per-case Secrets use owner references so Kubernetes garbage collection removes them when the owning Job is deleted. These are implementation artifacts only: no live Kubernetes/gVisor cluster, built image digest, network-policy enforcement or hostile-workload penetration test has been verified.

## Runtime configuration

The backend reads these values from its process environment:

| Variable | Default | Meaning |
|---|---|---|
| `JUDGE_ENABLED` | `false` | Explicit switch to enable runner integration. |
| `JUDGE_RUNNER_URL` | empty | HTTPS base URL of trusted runner; Codivara appends `/v1/execute`. |
| `JUDGE_RUNNER_TOKEN` | empty | High-entropy service-to-service bearer token; never sent to browsers or logged. |

The Codivara API also limits in-flight runner requests per application instance (`max-concurrent-submissions`, default 4, hard-capped at 16). The runner must still enforce a global concurrency limit across all API instances and apply queue backpressure of its own.

The runner is considered configured only when the switch is true, the URL is valid HTTPS and the token is at least 32 characters. The default Compose stack intentionally does not launch an unsafe local shell runner. The frontend shows an unavailable state until both the exercise's admin review and deployment configuration are complete.

## API protocol v1

Codivara sends `POST {runnerBaseUrl}/v1/execute` with `Authorization: Bearer <service token>`, `Content-Type: application/json`, `Accept: application/json` and `X-Codivara-Runner-Protocol: 1`.

Request body:

```json
{
  "submissionId": "server-generated UUID",
  "language": "python",
  "languageVersion": "Python 3.12",
  "sourceCode": "learner source (maximum 32 KiB)",
  "tests": [
    { "testCaseId": 123, "stdin": "input text" }
  ],
  "limits": {
    "timeLimitMs": 2000,
    "memoryLimitMb": 128,
    "outputLimitBytes": 16384,
    "compileTimeoutMs": 10000
  }
}
```

Expected output is **not** sent to the runner. The runner receives test input so it can execute the program, but it must not be allowed to return or disclose the expected result. The API compares stdout against its own database copy.

Successful HTTP response body:

```json
{
  "compileStatus": "SUCCESS",
  "compilerMessage": "",
  "results": [
    {
      "testCaseId": 123,
      "status": "COMPLETED",
      "stdout": "42\n",
      "stderr": "",
      "exitCode": 0,
      "executionTimeMs": 18,
      "memoryMb": 12
    }
  ]
}
```

`compileStatus` is `SUCCESS` or `COMPILE_ERROR`. For `SUCCESS`, per-test `status` is one of `COMPLETED`, `TIME_LIMIT_EXCEEDED`, `MEMORY_LIMIT_EXCEEDED`, `OUTPUT_LIMIT_EXCEEDED` or `RUNTIME_ERROR`; results must contain each submitted testcase ID exactly once, with non-negative execution and memory telemetry. For `COMPILE_ERROR`, `results` may be an empty array or null. The runner protocol additionally caps the complete HTTP request body at 6 MiB, rejects missing/invalid Content-Length, and requires a bearer token of at least 32 characters. The runner's compiler message is deliberately not retained or displayed because some toolchains echo source lines in diagnostics. Codivara rejects malformed, duplicate, missing or unknown result identifiers. The API caps the runner response size and rejects redirects/non-200 responses.

The first supported language versions are Python 3.12, Java 21, C++20 and Node.js 22. This is a runtime contract, not a claim that the actual external runner images have been provisioned or verified. The runner operator must pin exact toolchain image digests and demonstrate that the version labels match.

## Admin workflow

Each exercise has an independent I/O contract and testcase inventory. Administrators:

1. Save exact input and output contracts plus allowed language set and limits. Saving resets the config to `DRAFT`.
2. Add at least three testcases, with at least one visible sample and one hidden case. Every case begins as `DRAFT`.
3. Review and approve each testcase. Editing any testcase resets its approval and pauses the judge config back to `DRAFT`.
4. Review and activate the config as `READY`. The API refuses activation unless the minimum public/hidden testcase policy is met.
5. Publish the exercise through the separate existing lesson/editorial/source publication workflow. An unpublished exercise cannot accept learner submissions.

Migrations V14, V16–V21, V26 and V32 add draft candidate contracts and six testcase candidates for each of the 70 executable exercises: the initial sample, a boundary case, a stress case, an edge case, a second visible sample and an additional hidden regression case. The four added hidden suites remain hidden DRAFT; the two sample candidates remain visible DRAFT. Two algorithm-analysis exercises are intentionally explanation-only. These generated cases and expected outputs are editorial starting points; every contract and testcase must be manually reviewed and approved by an administrator before a judge config can become READY. No migration auto-approves a case or exposes hidden testcase data to learners.

## Learner flow and data protection

- Submissions require a current authenticated account, a published exercise, an active judge config and an enabled runner.
- Per-account quotas are serialized by a database row lock: at most three submissions per minute and thirty per day by default (bounded by server-side hard caps).
- Source code is SHA-256 hashed for audit identity, transmitted only to the configured runner, and not stored in Codivara submission history.
- The submission history stores the verdict, code hash, language, aggregate resource usage and public test results, scoped to the submitting account. Public result rows snapshot the testcase title so later admin edits do not change historical presentation. A generic compile-failure message is stored instead of raw compiler diagnostics. The API does not return total or passed hidden-test counts.
- Hidden testcase titles, inputs, expected outputs, stdout, stderr and individual verdicts are not returned to learners. Hidden failures affect the aggregate verdict only.
- Public sample tests may show their input and expected output after testcase review.
- A code submission records a `CODE_SUBMITTED` practice attempt. This is distinct from a self-reported `SELF_REPORTED_ATTEMPTED` action. Both unlock the existing guided-solution gate after the learner has made an attempt.
- A failed/unavailable runner is represented distinctly; it is never reported as `WRONG_ANSWER` or `ACCEPTED`.

## Output comparison

Codivara normalizes CRLF/CR to LF and removes trailing whitespace at the end of each line and trailing newline characters. It preserves leading whitespace and internal spacing. Exact remaining text and line order must match. This policy must be displayed in the learner documentation for judge-enabled exercises.

## Production-readiness gates still required

The presence of this adapter and protocol is not a production runner. Before enabling judge traffic, verify the external runner's sandbox boundary, TLS and token rotation, toolchain pinning, time/memory/output enforcement, network isolation, concurrency controls, teardown, monitoring, abuse handling, load tests and penetration-test results. Run end-to-end tests using non-sensitive fixtures and verify that no hidden testcase data or learner source is persisted or exposed unexpectedly.
