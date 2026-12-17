# Codivara Workspace and Folder Guide

This document is the source of truth for identifying Codivara's local Windows folders, their purpose, and the safe workflow. Read it before running commands, building, testing, changing branches, or using Docker.

## 1. Source of truth

- **GitHub repository:** `itspro666/codivara`
- **Main branch:** `main` is the canonical shared source of truth.
- **Local folders are working copies**, not separate authoritative repositories. A folder name does not prove that it is current; always verify its Git root, branch, commit and working-tree status.
- Do not assume that a local folder is safe to overwrite, reset, clean, switch, or delete.

## 2. Known local folders

These are the concrete Codivara paths identified during the December 2026 workspace investigation.

| Exact Windows path | Role | Safety / usage |
|---|---|---|
| `D:\\codivara-v41-main-validation` | Original validation checkout. It contains unrelated local DSA, Typing Studio, migration, frontend and other uncommitted work. | **Preserve.** Do not reset, clean, stash, switch branches, overwrite unrelated files, or use as a disposable test checkout. |
| `D:\\codivara-java-clean-build` | Clean worktree used to develop/build the Java learning-workspace feature branch. Last recorded feature commit: `70f8434be13f66bf85d0349c4f4331efcfa8efe8`. | Feature-validation workspace. Verify current branch and commit before use. Not the main branch. |
| `D:\\codivara-pr5-validation` | Existing Docker Compose project/configuration for the Codivara / Backend Atlas local stack. It has been associated with the existing persistent MySQL database and named volumes. | **Protect database and volumes.** Never run `docker compose down -v`, reset/recreate volumes, or point experimental code at this database without explicit approval and a verified backup. |

### Important distinction

The names above describe the folders' last known roles, not guaranteed live state. Re-check them before every operation. In particular, `codivara-v41-main-validation` is **not** a clean disposable main checkout simply because its name contains “main”.

The following names were discussed as a possible future naming convention only; they are **not confirmed existing folders** and must not be assumed to exist:

- `D:\\Codivara-MAIN`
- `D:\\Codivara-TEST`
- `D:\\Codivara-FEATURES`
- `D:\\Codivara-BACKUP`

Do not create, rename or move folders to match these names without first checking with the owner and confirming that no local work would be displaced.

## 3. Mandatory pre-flight checks

Before running Git, build, test, migration, or Docker commands, identify the exact folder:

```powershell
Get-Location
git rev-parse --show-toplevel
git branch --show-current
git rev-parse HEAD
git status --short
```

If the folder is not a Git checkout, stop and identify what it is before proceeding.

For Docker, identify the Compose project, config file, running containers, mounts and database target before starting, rebuilding, replacing or stopping services:

```powershell
docker compose ls
docker ps --format "table {{.Names}}\\t{{.Image}}\\t{{.Status}}\\t{{.Ports}}"
```

Never print or share full rendered Compose configuration or environment values in logs or chat; they can contain credentials and secrets.

## 4. Required workflow for future work

1. **Read this guide first.**
2. Inspect the GitHub `main` branch and the target branch/commit.
3. Inspect the selected local folder's Git root, branch, commit and `git status --short`.
4. Preserve unrelated local modifications. Do not reset, clean, stash, overwrite, or switch a dirty checkout unless the owner explicitly approves a safe plan.
5. Develop new work in a clearly identified feature worktree/branch.
6. Validate against an isolated test database and isolated Compose project. Never use the persistent personal development database for migration experiments.
7. Keep lesson/reference/tutorial/interview content in its required DRAFT / NOT_PUBLISHED state until all required review and verification gates are satisfied.
8. Report exactly which folder, branch, commit, files, database and containers were used.
9. Review the diff and test evidence before proposing a merge. Do not merge unreviewed work into `main`.
10. Do not push changes or trigger GitHub Actions unless the owner has authorized that operation. If a push is authorized, disclose that repository workflows may start.

## 5. Database and migration protection

- Never run `docker compose down -v` on the existing Codivara/Backend Atlas stack unless the owner explicitly requests deletion of persisted data.
- Never run Flyway repair, clean, baseline changes, migration deletion, checksum rewriting, or schema reset against the existing database as a quick fix.
- A migration checksum mismatch must be investigated against the exact migration files recorded by the database and the exact source revision that originally applied them.
- Validate new migrations against a separate disposable database/volume and a separate Compose project.
- Do not expose database passwords, JWT secrets, admin passwords, tokens, or rendered environment configuration.

## 6. Status accuracy

This guide records the known workspace arrangement from the December 2026 investigation. It does not claim that every folder or container is currently running, healthy, or at the recorded commit. Always verify current state before acting and update this document when folder roles or paths change.

**Owner rule:** If a folder's identity, branch, database target, or local changes are uncertain, stop and inspect; do not guess.
