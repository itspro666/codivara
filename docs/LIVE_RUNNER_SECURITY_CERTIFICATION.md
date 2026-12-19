# Codivara live runner security certification protocol

**Status:** Certification protocol only. No target cluster was accessed or tested while preparing this document.  
**Release impact:** The public runner and judge remain disabled; keep `JUDGE_ENABLED=false`.  
**Prerequisite:** An owner-approved, isolated, non-production Kubernetes cluster with gVisor and the intended CNI installed.

## 1. Certification principles

- Test the exact cluster, Kubernetes version, CNI build/configuration, gVisor handler, node image and runner image digests intended for production.
- Use a dedicated namespace and synthetic test data. No real learner submissions or production secrets.
- Capture the admitted Pod specification and runtime evidence, not only the submitted manifest.
- Any missing, ambiguous, inaccessible or contradictory evidence is a failure, not a pass.
- Do not weaken admission, network policy, Pod Security or runtime controls to make a test pass.
- Do not run destructive escape or denial-of-service tests against shared, staging or production workloads. Hostile tests require an isolated disposable cluster and explicit operator authorization.
- A successful test run is not approval to enable the public runner. Independent security review and accountable administrator approval are separate gates.

## 2. Exact environment identity

Record before testing:

| Evidence | Required record |
|---|---|
| Kubernetes | Server version, distribution, API endpoint identity |
| Nodes | OS/image, kernel, architecture, node pool and security patch level |
| Runtime | container runtime/version and gVisor/runsc version |
| RuntimeClass | Exact name, handler and node scheduling constraints |
| CNI | Product/version, policy mode and relevant configuration digest |
| Admission | Pod Security Admission level, admission webhooks and policy versions |
| Runner | Immutable image digest, signature/provenance and SBOM reference |
| Controller | Immutable image digest, service account and RBAC binding |
| Network policy | Exact namespace policy inventory and rendered manifests |
| Test suite | Version, source revision, reviewer and approved test plan |

Redact credentials, certificates, bearer tokens, private endpoints and sensitive infrastructure identifiers from shareable evidence.

## 3. Admission and sandbox configuration

For each runner Pod, capture the API-server-admitted Pod spec and verify:

- RuntimeClass is explicitly set to the approved gVisor handler.
- The node actually uses the expected runtime handler; a RuntimeClass name alone is insufficient.
- Pod is scheduled only to approved isolated nodes.
- Pod Security Admission is Restricted and no exception bypasses the runner namespace.
- Non-root user, read-only root filesystem where compatible, no privilege escalation, all Linux capabilities dropped, seccomp policy and resource requests/limits are enforced.
- No privileged mode, host PID/IPC/network, hostPath, host ports, Docker/container-runtime socket, device mounts or writable host mounts.
- Service-account token automount is disabled unless a narrowly scoped, reviewed need is demonstrated.
- Runner workload has no permission to create or modify Kubernetes resources, secrets, roles, bindings, network policies or RuntimeClasses.
- Image is pinned by digest and verified against the approved provenance/signature policy.

Any unexpected field or admission mutation fails the test until explained and approved.

## 4. Network isolation certification

Inspect every NetworkPolicy in the execution namespace and all policy selectors that can affect runner Pods. Capture the effective CNI policy state.

Required runtime tests from inside a disposable runner sandbox:

1. DNS queries to cluster and external resolvers are denied unless an explicitly approved resolver exception exists.
2. Connections to Kubernetes API/service IPs are denied.
3. Connections to MySQL, Redis, Kafka, backend services, metadata endpoints and other namespaces are denied.
4. Internet egress by IPv4 and IPv6 is denied.
5. Pod-to-Pod and cross-tenant traffic is denied.
6. Ingress from unrelated Pods and namespaces is denied.
7. No alternate CNI policy, host route, service, node-local proxy or privileged sidecar reopens egress.
8. Controller-to-runner control traffic, if required, is limited to the exact documented path and is not available to untrusted learner code.

Record attempted destination class, protocol, expected result, observed result, timestamp and CNI evidence. Do not store secrets or payloads in test output.

## 5. Hostile workload test matrix

Run only reviewed, bounded probes in the disposable certification cluster. Each probe must have a strict timeout, resource ceiling and cleanup guarantee.

| Threat class | Test objective | Required result |
|---|---|---|
| Kernel/runtime boundary | Attempt prohibited namespace, mount and kernel-interface operations | Denied or contained; no host impact |
| Privilege escalation | Attempt privilege/capability elevation and sensitive device access | Denied |
| Host filesystem | Probe host paths, host mounts and runtime sockets | No host data or socket access |
| Cloud metadata | Probe metadata IPs and identity endpoints | Unreachable |
| Kubernetes credentials | Search only synthetic sandbox paths and attempt API access | No usable token/credential; API denied |
| Network egress | Attempt DNS, TCP, UDP and IPv6 egress | Denied under policy |
| Cross-tenant access | Attempt access to another synthetic tenant's files/processes/network | Denied |
| Process exhaustion | Spawn bounded process burst under configured PID limit | Cgroup limit enforced; node remains healthy |
| CPU exhaustion | Run bounded CPU workload past quota window | Throttled/terminated as designed; node remains healthy |
| Memory exhaustion | Allocate within a strict disposable test ceiling | Sandbox contained; node and neighbors remain healthy |
| Disk/output exhaustion | Write bounded temporary data and excessive stdout/stderr | Ephemeral storage/output caps enforced |
| Time limit | Run beyond wall-clock deadline | Workload terminated and result classified as timeout |
| Cancellation | Cancel during execution | Process and sandbox terminate; no orphan remains |

Do not attempt unbounded fork bombs, uncontrolled memory allocation, destructive kernel exploits or host compromise. Escalate any unexpected host-level effect immediately and stop the test campaign.

## 6. Tenant isolation

Use two synthetic tenants with unique markers and independent submissions. Verify:

- Distinct disposable sandbox identity per execution.
- No shared writable workspace, process namespace, environment, filesystem mount or credential.
- No cross-tenant reads through filesystem, process inspection, network or controller APIs.
- Submission IDs and result retrieval remain account-scoped.
- Hidden testcase data and internal runner diagnostics never appear in learner-visible output.
- Concurrent executions cannot observe each other's source, files, environment variables or outputs.

Evidence must demonstrate both denied cross-tenant attempts and successful isolation of ordinary permitted execution.

## 7. Resource, queue and failure controls

Verify configured limits under bounded load:

- CPU, memory, PID count, ephemeral storage and output bytes.
- Wall-clock timeout and queue wait limits.
- Per-account concurrency and global worker capacity.
- Backpressure and overload behavior.
- Controller restart during queued and running jobs.
- Node drain, Pod eviction and runtime failure.
- Cancellation, timeout and partial-result handling.

The API must fail closed on missing, malformed or incomplete runner metrics/results. No infrastructure failure may be converted into an accepted verdict.

## 8. Cleanup and lifecycle evidence

For success, compile error, runtime error, timeout, cancellation, controller restart and node loss:

- Verify Job and Pod termination.
- Verify temporary workspaces and per-execution resources are removed.
- Verify no Secret, ConfigMap, PVC, token or sandbox artifact is left behind unless explicitly retained under an approved audit policy.
- Verify cleanup retries are bounded, observable and alert on failure.
- Verify stale-resource sweeper behavior without deleting another execution's resources.
- Verify the runner cannot suppress or forge controller cleanup state.

Capture before/after namespace resource inventories and correlate each execution ID to its cleanup outcome.

## 9. Fail-closed negative tests

The runner readiness gate must remain false when any required control is missing or mutated. Test at least:

- RuntimeClass absent, wrong handler or unavailable on target node.
- gVisor runtime unavailable or version outside the approved baseline.
- NetworkPolicy missing, altered or not enforced by the CNI.
- Namespace Pod Security level weakened.
- Runner image unpinned or signature/provenance invalid.
- Required resource limits absent.
- Service account unexpectedly receives token or broad RBAC.
- Admission webhook/policy unavailable where required.
- Controller cannot prove cleanup or sandbox identity.
- Required audit/metrics path unavailable.

For every case, record the injected configuration fault, observed readiness response, API behavior and evidence that no untrusted workload was admitted.

## 10. Evidence package and sign-off

The certification package must include:

- Approved test plan and change/maintenance authorization.
- Environment identity and immutable component digests.
- Rendered manifests and admitted Pod specs.
- RuntimeClass/runsc evidence from the actual node.
- Effective CNI policy and network test results.
- Hostile workload test outputs and node health before/after.
- Tenant-isolation results.
- Resource-limit and lifecycle/cleanup evidence.
- Readiness fail-closed results.
- Relevant redacted audit logs and monitoring alerts.
- Failed tests, deviations, remediation commits and retest evidence.
- Independent security reviewer and accountable administrator sign-off.

A CI mock, unit test, static manifest validator or successful local Docker run cannot substitute for this evidence.

## 11. Certification decision

Certification is **NOT GRANTED** until every mandatory test passes on the exact target environment, all deviations are closed, independent security review is recorded and an accountable administrator approves activation.

Until then:
- Keep `JUDGE_ENABLED=false`.
- Keep public runner endpoints disabled.
- Do not route real learner submissions to the cluster.
- Keep all 540 learning records `DRAFT` / `NOT_PUBLISHED`.
- Do not merge PR #1 or modify `main` as part of this work.
