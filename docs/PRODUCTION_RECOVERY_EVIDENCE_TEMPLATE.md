# Codivara production backup and restore evidence record

**Purpose:** Capture evidence from an authorized backup verification or isolated restore exercise. This template is not proof that a backup exists or that recovery has been tested.

> Never record passwords, access tokens, database connection strings, private keys, encryption key material, real learner data, or raw SQL dumps in this document. Use opaque secret-manager and storage reference IDs only.

## Exercise authorization

| Field | Record |
|---|---|
| Environment | |
| Exercise type | Backup verification / isolated restore / recovery rehearsal |
| Change or incident reference | |
| Exercise date (UTC) | |
| Authorized by | |
| Operator | |
| Independent reviewer | |
| Recovery environment isolation verified by | |

## Approved recovery objectives

| Objective | Approved value | Measured result |
|---|---|---|
| Database RPO | | |
| Service RTO | | |
| Backup frequency | | |
| Retention policy | | |
| Backup region / failure domain | | |

## Backup identity and integrity

| Field | Record |
|---|---|
| Backup identifier | |
| Source environment identifier | |
| MySQL server/client versions | |
| Flyway schema version | |
| Backup start/end (UTC) | |
| Backup size | |
| SHA-256 checksum | |
| Checksum verification result | |
| Encryption method / key reference ID (no key material) | |
| Remote storage reference ID | |
| Immutability / retention expiry | |
| Backup freshness result | |

## Isolated restore results

| Check | Result / evidence reference |
|---|---|
| Restore destination is isolated and not production | |
| Production credentials unavailable to restore environment | |
| Checksum verified before restore | |
| Decryption verified without exposing key material | |
| Restore completed | |
| Schema and Flyway history verified | |
| Database integrity checks completed | |
| Account / role invariants checked with approved test data | |
| Learning progress invariants checked | |
| Draft / unpublished content state preserved | |
| Judge and runner remained disabled | |
| Public endpoints were not exposed | |
| Temporary recovery data securely destroyed | |

## Outcome and approvals

| Field | Record |
|---|---|
| RPO achieved | |
| RTO achieved | |
| Overall result | Pass / Fail / Partial |
| Exceptions and risks | |
| Corrective action owner and due date | |
| Restore approver | |
| Approval timestamp (UTC) | |

## Evidence references

List only access-controlled evidence IDs, monitoring incident IDs, change IDs, and sanitized logs. Do not embed backups, private user records, secrets, keys, or raw production dumps.
