# Codivara session checkpoint V37 — 15 November 2026

## Starting baseline

Continues from `Codivara-Session-Checkpoint-2026-11-15-V36.zip`. Preserves the platform, 15-language learning library, DSA curriculum/judge/admin review workflow, draft-only testcase suites, isolated execution infrastructure and standalone Code Playground.

## V37 — compile/runtime result accuracy in Code Playground

The Python and Node.js execution paths now distinguish syntax failures from errors that occur after execution begins.

- Python uses the built-in `compile(source, filename, "exec")` function to create a code object without evaluating learner statements. A syntax/compile failure returns `COMPILE_ERROR` before the runtime process is started.
- Python execution now uses `python3 -I -S <source>`: isolated mode ignores Python environment/user-site configuration and `-S` skips system site initialization. The runner image is intended for standard-library-only practice; adding third-party packages requires a separately reviewed allow-list and image change.
- Node.js uses `node --check <source>` before normal execution. The syntax check uses the same CommonJS file semantics and does not execute learner code.
- Java and C++ continue to compile before execution.
- Compiler diagnostics remain generic and are not returned to the browser/API because toolchain messages can echo source excerpts and internal sandbox paths.

## Verification

- Runner unit suite: **55/55 passed**.
- Runner infrastructure validator: **108 checks passed**.
- Code Playground static validator: **23 checks passed**.
- Frontend dependency-free Node tests: **11/11 passed**.
- All four local language toolchain smoke tests passed (Python, Java, C++20 and Node.js).
- `python -m compileall -q runner/control runner/agent runner/tests scripts` passed.

These local checks do not prove deployment isolation. Maven/JUnit and dependency-aware Spring build, full TypeScript/Vite production build, MySQL/Flyway execution, Docker/Compose integration, browser E2E/accessibility and live Kubernetes/gVisor/CNI/network policy/tenant-isolation/hostile-workload tests remain release gates.

## Handoff

- Continue from this cumulative V37 ZIP; preserve all prior features and review gates.
- Continue the six agreed workstreams, plus the standalone Playground.
- Do not ask the user to test individual features. Provide one complete cumulative checkpoint ZIP at the end of the chat session.
- Keep all new judge candidates and content in DRAFT/PENDING until explicit administrator/source review.
- Never open, read, print, inspect, modify or package any `.env` or `.env.*` file. Exclude only by path/name without reading contents.
- Never run `docker compose down -v`.
