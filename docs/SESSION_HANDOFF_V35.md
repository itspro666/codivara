# Codivara next-chat handoff — V35

Use `Codivara-Session-Checkpoint-2026-11-15-V35.zip` as the complete cumulative starting project. V35 tightened Kubernetes runner readiness to account for additive NetworkPolicy behavior: exactly one deny-all NetworkPolicy is required in the dedicated execution namespace, selectors may not use matchExpressions, and the controller can list policies only within that namespace. See `docs/SESSION_CHECKPOINT_V35.md`.

V35 verification: runner unit suite 41/41; runner infrastructure validator 95 checks. Earlier V34 and DSA/frontend validation results are preserved in the verification documents; not every earlier check was rerun for this V35 delta. Maven/JUnit, MySQL/Flyway, Docker, Vite production build, browser E2E, live Kubernetes/CNI, gVisor, tenant isolation, hostile workload and load tests remain outstanding.

Continue all six Codivara workstreams cumulatively. Do not ask the user to test individual features. Deliver one full cumulative ZIP at the end of the chat session. Never open, read, print, inspect, modify or package `.env` or `.env.*` files. Do not run `docker compose down -v`.
