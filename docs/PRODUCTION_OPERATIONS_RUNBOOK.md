# Codivara production operations runbook

**Status:** Operational design; not evidence of a live production backup or monitoring system.  
**Scope:** MySQL recovery, persistent-service data classification, monitoring, alerting, incident response and recovery exercises.  
**Safety boundary:** This runbook does not authorize production deployment, content publication, judge/runner activation, or changes to `main`.

## 1. Recovery objectives — operator decision required

Before production launch, the service owner must approve and record:

| Parameter | Required decision |
|---|---|
| Database RPO | Maximum acceptable committed-data loss |
| Service RTO | Maximum acceptable time to restore learner-facing service |
| Backup frequency | Schedule derived from approved RPO |
| Retention | Daily/weekly/monthly retention and legal requirements |
| Backup region | Independent failure domain from the application host |
| Restore authority | Named role permitted to request and execute a restore |
| Recovery approval | Named approver and escalation contact |

Do not treat example targets or CI success as approved operational objectives.

## 2. Data classification and backup scope

### MySQL

MySQL is the primary durable application database in the current Compose topology. The Compose volume is named `atlas-mysql-data`; preserve it during routine operations. Do not use `docker compose down -v`.

Production backup design must include:

- Consistent logical backups using a supported MySQL 8.4 client/server pairing; assess physical backup/PITR requirements against the approved RPO.
- Schema, table data, indexes, constraints, triggers, routines and migration history.
- Encryption before data leaves the host; encryption keys must be managed separately by the approved secret/KMS service.
- Off-host storage in a separate failure domain, access-controlled and immutable/WORM where supported.
- Integrity verification (for example, cryptographic checksum) and backup completion/freshness monitoring.
- A documented restore procedure tested against an isolated environment, never the live database as the first test.

A successful dump command alone is not a verified backup. Only a successful restore followed by application-level checks demonstrates recoverability.

The Docker integration suite also requires exactly 55 successful SQL migration versions (V1–V55), with no gaps or failed entries and no SQL migration-history rows missing checksums. After API smoke tests it restarts the backend, waits for readiness, and confirms the complete Flyway history snapshot (row count, successful-version count and range, failed-entry count, and checksum-gap count) is unchanged. This is a CI-only clean-install/repeat-startup validation, not a rehearsal from an older release snapshot.

The static migration validator also pins the exact Git blob IDs of reviewed migrations V48-V55. This catches accidental edits to those already-versioned SQL files before CI proceeds; future schema changes must use a new Flyway version. The pin covers V48-V55 and is not a substitute for Flyway runtime validation or a prior-release upgrade rehearsal.

Quiz completion analytics use a MySQL transactional outbox (V55). The event row is committed with the quiz attempt; a scheduled Kafka dispatcher publishes pending rows using a stable event ID as the Kafka key and retries failures with capped exponential backoff. Published rows are pruned in bounded batches after 30 days. Actuator metrics expose `codivara.quiz.outbox.pending` and `codivara.quiz.outbox.oldest.pending.seconds`; alert when the oldest unpublished event exceeds five minutes, and investigate sustained backlog growth or any non-zero backlog while Kafka is expected to be healthy. The five-minute threshold is an operational starting point and should be tuned against the deployment's Kafka recovery objectives. Delivery is at-least-once: a crash after Kafka acknowledges but before MySQL records publication can cause a duplicate, so consumers that perform side effects must deduplicate by event ID. Pending rows remain in MySQL when Kafka is unavailable. Monitor backlog age; unpublished rows are retained until successful delivery, while published rows are retained for 30 days before bounded cleanup.

The repository's Docker integration suite includes a disposable CI-only logical dump/restore drill. When that job is executed successfully, it provides evidence that the current schema and selected table contents/indexes can be restored into a second ephemeral MySQL 8.4 schema. It does **not** verify production backup encryption, off-host storage, retention, point-in-time recovery, independent credentials, or restoration from an actual production backup. Keep the production restore evidence ledger OPEN until an authorized isolated restore of the deployed backup completes.

### Redis and Kafka

Redis and Kafka have persistent volumes in the current Compose configuration. Their role in the application's authoritative data model, retention settings, replay/rebuild behavior and recovery ordering must be documented by the service owner before deciding whether they require independent backups.

Do not assume Redis is disposable cache or Kafka is safely replayable without checking actual application usage and event retention. If durable business state exists in either service, define backup/replication and restore tests for it.

### Files and other state

Inventory any future user uploads, generated artifacts, certificates, audit records and external object storage before production. Assign an owner, retention policy, backup mechanism and restore test to each durable data class. Never put private keys or runtime secrets into source archives or database backups without an explicit, approved design.

## Production container privilege controls

The production Compose overlay applies `no-new-privileges` and `cap_drop: [ALL]` to the non-root backend and frontend containers. CI's production Compose validator checks both source policy and the rendered merged configuration. Preserve these restrictions in deployment overrides; do not add capabilities or privileged mode without a reviewed service-specific requirement. MySQL, Redis and Kafka are intentionally excluded from this blanket policy pending vendor-entrypoint and storage validation.

## 3. Backup execution controls

Use the deployment platform's approved secret manager and backup tooling. Do not place credentials in shell history, command-line arguments, CI logs, repository files or support bundles. Do not read or source local `.env` files.

Each backup execution should record only non-secret metadata:

- UTC start/end time and outcome
- Backup identifier and source environment
- Database/server version and schema/migration version
- Backup size and checksum
- Encryption/key reference identifier (never key material)
- Remote storage location identifier
- Retention/immutability expiry
- Verification result and alert correlation ID

Failure, missed schedule, stale backup, checksum mismatch, encryption failure or inaccessible storage must raise an actionable alert.

### Database credential rotation

The MySQL container image applies `MYSQL_USER`, `MYSQL_PASSWORD` and `MYSQL_ROOT_PASSWORD` initialization values when the data directory is first created. Changing Compose environment values alone does not rotate credentials inside an existing persistent MySQL volume. For an existing deployment, use an authorized, reviewed MySQL account-rotation procedure (for example, alter the application and administrative accounts through a protected administrative session), coordinate the application `DB_PASSWORD` update, verify a fresh authenticated connection and only then retire the old credential. Never delete or recreate the database volume to force initialization. Record the rotation outcome without recording secret values.

## 4. Restore and disaster-recovery exercise

Perform the first restore only in a segregated recovery environment with outbound access restricted and production credentials unavailable.

1. Obtain authorization and identify the exact backup and encryption-key reference.
2. Verify backup checksum and decryptability without exposing key material.
3. Restore into a clean, isolated MySQL 8.4 instance.
4. Confirm schema and Flyway migration history; investigate any migration mismatch before starting the application.
5. Run database integrity checks and application-level read-only smoke tests.
6. Verify representative account, role, learning progress and publication-state invariants using approved test data. Do not disclose real user data in the report.
7. Record elapsed recovery time and the latest recoverable transaction time.
8. Confirm the restored instance is isolated and securely destroy temporary recovery data under the approved retention policy.
9. Obtain operator sign-off and document corrective actions.

Do not run destructive restore tests against production. A restore exercise must never enable the judge or publish learning content.

## 5. Monitoring and alerting requirements

Implement monitoring outside the application host so a host outage does not also remove the alerting path.

| Area | Signals | Alert condition |
|---|---|---|
| Public availability | HTTPS probe, redirect, certificate expiry | Probe fails or certificate renewal is at risk |
| Frontend/API | HTTP health, latency, 5xx rate | Sustained failure or agreed SLO breach |
| MySQL | Availability, connections, storage, replication/backup status where applicable | Unavailable, capacity threshold or backup stale |
| Redis | Availability, memory, evictions, persistence status | Unavailable or capacity/persistence risk |
| Kafka | Broker health, under-replicated partitions where applicable, consumer lag | Broker failure or sustained lag |
| Host | CPU, memory, disk, inode, filesystem health | Sustained saturation or low free space |
| Containers | Restart count, health state, OOM kills | Repeated restart, unhealthy or OOM |
| Security | Authentication failures, authorization denials, admin actions | Abnormal rate or suspicious privilege activity |
| DSA online judge | Count and age of `RUNNING` submissions; `RUNNER_ERROR` / `RUNNER_UNAVAILABLE` rate | Any reservation older than 10 minutes, repeated runner failures or elevated failure rate; the API reconciles at most 500 abandoned `RUNNING` rows per 60-second cycle until the backlog clears |
| DSA result persistence | Submission rows with terminal verdict but missing/partial testcase result rows; database write failures during result persistence | Any partial result set; testcase result rows and terminal submission state are committed in one transaction, while failed persistence is marked `RUNNER_ERROR` when the database remains available |\n| Quiz session retention | Count of quiz sessions older than the seven-day recovery window; cleanup batch rows affected and job failures | Sustained backlog growth, cleanup errors or sessions retained beyond the expected cleanup lag; cleanup runs every five minutes in two indexed batches of at most 500 rows each |
| Recovery | Backup age, checksum, restore exercise age | Backup missing/invalid or restore test overdue |

Set numeric thresholds only after baseline measurements and service-owner approval. Avoid alerting on a single transient sample where a sustained window is more meaningful.

### Alert routing

- Define primary and secondary on-call owners and escalation windows.
- Route critical availability, data-loss and security alerts through an out-of-host notification channel.
- Test alert delivery and acknowledgement, including after-hours escalation.
- Keep alert messages free of passwords, tokens, OTPs, private user data and SQL payloads.

## 6. Logs, audit and access

- Centralize operational logs outside the application host with access controls and a documented retention schedule.
- Redact authorization headers, cookies, passwords, OTPs, secrets, database connection strings and sensitive request bodies.
- Record security-relevant administrator actions with actor, action, target, timestamp and outcome, avoiding unnecessary personal data.
- Restrict production access by named identity, least privilege and MFA; review access periodically.
- Preserve relevant audit and operational evidence during incidents according to the approved retention/legal policy.

## 7. Incident response

For a suspected outage, data corruption, credential compromise or unauthorized access:

1. Declare incident severity and assign an incident commander.
2. Preserve logs, audit events and relevant timestamps; do not overwrite evidence.
3. Contain the affected component using the approved change/incident process.
4. Keep judge/runner disabled and learning records unpublished.
5. Assess data integrity, scope, exposure and the last known good backup.
6. Restore only after an authorized recovery decision and verified backup selection.
7. Validate service health, authentication, authorization and data consistency.
8. Rotate affected credentials through the secret manager if compromise is suspected.
9. Record timeline, impact, recovery point/time, communications and corrective actions.
10. Close only after owner approval and a tracked post-incident review.

## 8. Production readiness evidence ledger

| Evidence | Status |
|---|---|
| Approved RPO/RTO and retention | OPEN — owner decision |
| MySQL backup job and encrypted off-host storage | OPEN — deployment required |
| Backup freshness/checksum alert | OPEN — deployment required |
| Successful isolated MySQL restore | OPEN — restore exercise required |
| Redis/Kafka durability classification | OPEN — owner review |
| External monitoring and alert delivery | OPEN — deployment required |
| Log redaction, access and retention | OPEN — operational verification |
| Incident contacts and recovery authority | OPEN — owner decision |
| Periodic disaster-recovery exercise | OPEN — schedule and evidence required |

## 9. Release decision

**NOT CERTIFIED FOR PRODUCTION.** This document is a runbook and acceptance checklist, not proof that backup, restore, monitoring, alerting or incident response is deployed or operational.

Production deployment, merge to `main`, content publication and judge/runner activation remain separately gated. No local environment-secret files are to be opened, read, copied or modified.
