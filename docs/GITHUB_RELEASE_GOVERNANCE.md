# GitHub release governance and repository settings

**Repository:** `itspro666/codivara`  
**Status:** Source-side safeguards are committed to the release PR branch. Repository-administration settings below still require an account owner with repository administration access.  
**Release posture:** No production deployment, educational-content publication, judge activation or merge to `main` is authorized by this document.

## 1. Protect the default branch

Create an active repository ruleset under **Settings → Rules → Rulesets → New branch ruleset**.

Target branch: `main`.

Configure:

- Require a pull request before merging.
- Require at least one approval from someone other than the PR author.
- Dismiss stale approvals when new commits are pushed.
- Require approval of the most recent reviewable push where available.
- Require all conversations to be resolved.
- Require the branch to be up to date before merging.
- Require the status checks listed below.
- Block force pushes and branch deletion.
- Do not allow administrators or repository roles to bypass the ruleset. Keep bypass list empty unless an explicitly approved emergency process is documented.
- Require code-owner review only after a maintained `CODEOWNERS` file identifies real, accountable reviewers. Do not invent owners.
- Keep direct pushes to `main` disabled.

### Required pull-request checks

Use the exact displayed check names:

| Workflow | Required check |
|---|---|
| Codivara CI | Content structure and publication policy |
| Codivara CI | Isolated runner protocol, toolchain and infrastructure validation |
| Codivara CI | Backend Java 21 Maven verification |
| Codivara CI | Frontend TypeScript and production build |
| Codivara CI | Docker integration and security smoke tests |
| Supply chain security | Dependency review |
| Supply chain security | Dependency and container security |

The release-image workflow is intentionally not a PR check: it only runs for an explicitly published GitHub Release, after the signed-tag and protected-environment gates.

## 2. Protect release tags

Create a second active ruleset under **Settings → Rules → Rulesets** targeting tags matching:

`v*`

Configure tag creation/update/deletion restrictions for the designated release manager(s), and prevent tag deletion or force replacement. The release workflow independently requires an annotated GPG-signed `vMAJOR.MINOR.PATCH` tag, verifies its signature against an explicitly configured signer fingerprint, and requires its target commit to be reachable from `main`.

Do not create release tags for this PR branch. PR #1 must complete its independent review and release gates first.

## 3. Configure the protected publishing environment

Create **Settings → Environments → New environment** with the exact name:

`codivara-release`

Set:

- Required reviewers: at least one independent release approver.
- Prevent self-review.
- Restrict deployment branches/tags to the approved release-tag pattern (for example, `v*`).
- Do not configure production deployment credentials.
- Add the following environment variables after the release signing key has been created and verified offline:
  - `RELEASE_SIGNING_PUBLIC_KEY`: ASCII-armored public key only.
  - `RELEASE_SIGNER_FINGERPRINT`: full expected signing-key fingerprint.

These are public verification materials, not private signing keys. Keep the private GPG signing key offline or in an approved signing system; never add it to GitHub repository files, workflows, container images or CI logs.

The release workflow uses GitHub OIDC/keyless Cosign signing and GitHub build-provenance attestations for backend and frontend image digests. It publishes images only to GHCR. It does not deploy them. Runner control/agent images are deliberately excluded from publishing until live sandbox certification passes.

## 4. Enable repository security features

Under **Settings → Code security and analysis**, enable where available for this repository and plan:

- Dependency graph.
- Dependabot alerts.
- Dependabot security updates.
- Secret scanning.
- Push protection for detected secrets.
- Code scanning / security overview where supported.

The committed `.github/dependabot.yml` schedules updates for GitHub Actions, Maven, npm, pip and container base images. The supply-chain workflow performs dependency review and Trivy vulnerability/misconfiguration scans on pull requests and pushes.

If dependency-review cannot run because the dependency graph or required private-repository entitlement is unavailable, treat it as an unresolved governance blocker. Do not silently make the job non-blocking.

## 5. Restrict GitHub Actions permissions and third-party actions

Under **Settings → Actions → General**:

- Set the default `GITHUB_TOKEN` permission to read repository contents and packages.
- Keep workflow permissions read-only by default.
- Allow only trusted actions as required by repository policy.
- Enable the repository/organization policy requiring actions to be pinned to full-length commit SHAs, if available.
- Keep workflow approval requirements for first-time or external contributors enabled.

The committed Codivara CI, supply-chain and release-integrity workflows use full 40-character action commit references. The release job elevates permissions only for the protected publishing job.

## 6. Release artifact verification policy

A published release produces only two GHCR images:

- `ghcr.io/itspro666/codivara-api`
- `ghcr.io/itspro666/codivara-web`

Images are tagged with the source commit identifier. BuildKit emits SBOM and provenance metadata, GitHub attaches build-provenance attestations, and Cosign signs each immutable registry digest. The workflow verifies the signature certificate identity and verifies the GitHub attestation before reporting the digest.

**Deploy by digest only**, for example:

`ghcr.io/itspro666/codivara-api@sha256:<verified-digest>`

Do not deploy by mutable tags such as `latest`, and do not infer provenance from a tag name. Preserve the release workflow run, SBOM, provenance, signature-verification result and exact digest in the release evidence record.

Runner images are not published by this release workflow. Their build/scan status is not live runtime certification.

## 7. No accidental deployment or educational publication

- Do not add automatic production deployment to pull-request, push or release workflows.
- Do not add a workflow that changes learning-record publication state.
- Do not add CI credentials capable of calling production deployment APIs.
- Keep all 540 learning records `DRAFT` / `NOT_PUBLISHED`.
- Keep `JUDGE_ENABLED=false`; keep public runner endpoints disabled.
- Do not merge PR #1, deploy production or activate release artifacts solely because automated checks are green.
- A production deployment requires the separate TLS/network, restore, monitoring, operator and live security acceptance records in the release gate matrix.

## 8. Acceptance evidence and current limitation

The source branch contains:

- SHA-pinned GitHub Actions in Codivara CI.
- A blocking dependency-review check for HIGH/CRITICAL dependency changes.
- Trivy filesystem/configuration and four local container-image scans.
- Weekly Dependabot update configuration.
- A release-only image workflow requiring a signed annotated tag, configured signer fingerprint, a tag target already on `main`, a protected environment, SBOM/provenance, Cosign signing and verification.
- A static validator that is called by Codivara CI.
- Root Docker build-context exclusions for environment files and cryptographic material.

The connected GitHub integration does not have repository-administration permission: the branch-protection endpoint returned HTTP 403. Therefore this session cannot activate branch/tag rulesets, configure the release environment's reviewers/variables, or enable repository security features. Those settings must be applied by a repository administrator before these gates can be considered enforced.

No workflow in this change deploys production, changes educational publication state or enables the runner/judge.
