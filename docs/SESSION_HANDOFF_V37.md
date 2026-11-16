# Codivara next-chat handoff — V37

Use `Codivara-Session-Checkpoint-2026-11-15-V37.zip` as the cumulative starting project. It contains all V36 work plus V37 Code Playground compile/runtime verdict improvements.

V37 syntax-checks Python with built-in `compile()` (without evaluating the source) and executes it with `python3 -I -S`. Node.js uses `node --check` before execution. Java/C++ keep their existing compile-first paths. Syntax failures are distinguished from runtime exceptions; compiler diagnostics stay generic and are not forwarded to learners.

Latest local checks: runner tests 55/55; runner infrastructure static validation 108; Code Playground static validation 23; frontend dependency-free tests 11/11; all four local language smoke tests passed; runner Python modules/tests/scripts passed compileall.

Still outstanding: Maven/JUnit and dependency-aware Spring compilation, full semantic TypeScript/Vite production build, MySQL/Flyway, Docker/Compose integration, browser E2E/accessibility, live Kubernetes API/RBAC/admission checks, gVisor enforcement, CNI NetworkPolicy behavior, multi-tenant isolation, resource-exhaustion and hostile-workload/escape testing, and trusted image provenance. Keep the public runner disabled until live release gates pass.

Continue all six workstreams cumulatively. Do not ask the user to test features one by one. Deliver one complete cumulative ZIP at the end of the chat session.

Never open, read, print, inspect, modify or package `.env` or `.env.*` files. Exclude by path/name without reading contents. Do not run `docker compose down -v`.
