# Codivara production-readiness workspace

This folder is the working control center for taking Codivara from its current feature-rich development state to a credible, demonstrable production-grade portfolio application.

## Start here

1. Read [NEXT_AGENT_HANDOFF.md](NEXT_AGENT_HANDOFF.md) before changing code.
2. Check [IMPLEMENTATION_STATUS.md](IMPLEMENTATION_STATUS.md) for the latest verified state.
3. Follow [MASTER_PLAN.md](MASTER_PLAN.md) for the bounded work sequence.
4. Use [ACCEPTANCE_CRITERIA.md](ACCEPTANCE_CRITERIA.md) to decide whether a task is actually complete.
5. Record each meaningful change in [CHANGELOG.md](CHANGELOG.md).

## Working standard

Aim for sound production engineering, not perfection or enterprise-scale overengineering. Prefer fixing an existing integration, reliability, security or release defect over adding another feature. Work across several high-value areas in each session where practical; do not spend days polishing one isolated feature while major release blockers remain untouched.

A task is complete only when its implementation is present and the relevant verification evidence is recorded. If evidence depends on a real host, cloud account, live Kubernetes cluster, human review or administrator decision, record it as externally blocked—not completed.

## Release boundaries

- DSA question-bank authoring is paused. Do not continue question creation unless the user explicitly resumes it.
- Do not merge to `main`, deploy, publish educational content, or enable the public judge without explicit user authorization and the applicable gates.
- Keep `JUDGE_ENABLED=false` until the live isolation and security gates in the master plan pass.
- Preserve existing database volumes and user data. Never use destructive volume cleanup.
- Never inspect, print, upload, modify or disclose any `.env` file. Treat every `.env` file as strictly off-limits.
- Do not claim that CI, security, backup, restore, browser or infrastructure checks passed unless the exact evidence exists.

## Target outcome

A stable core learning platform that can be built, started, tested, demonstrated, monitored and recovered using documented steps; a secure coding-judge path whose activation is gated by real isolation evidence; and a final GitHub-derived source ZIP only after the agreed readiness gates have been met.
