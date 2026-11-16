# Packages, modules and dependency management — Go interview

## Interview question
What is the relationship between Go packages, modules, go.mod and go.sum?

## Short answer
A package is a set of source files in one directory compiled together. A module is a versioned collection of packages with a module path and go.mod requirements. go.sum records checksums used to verify downloaded module content.

## Detailed answer
Package boundaries are directory-based and define importable units; exported names begin with an uppercase letter. A module can contain many packages and is identified by the module path in go.mod. The module graph resolves required versions and transitive dependencies. go.sum records cryptographic checksums for module content and go.mod files so the Go command can verify downloaded data. `go mod tidy` adds missing and removes unused requirements based on packages/tests in the module; review changes because it can alter the dependency graph. Internal packages provide an import boundary enforced by the Go toolchain, not a security sandbox.

## Practical code discussion
Use the companion lab for a concrete example. Ask the candidate to explain the state transition, name the relevant Go guarantee, identify one failure/boundary case and propose an automated test. The example is a discussion aid, not a substitute for reasoning about production constraints.

## Follow-up questions
1. Can one module contain multiple packages?
2. What integrity purpose does go.sum serve?
3. What does the internal directory rule enforce?
4. Why should go mod tidy changes be reviewed?

## Evaluation rubric
A strong answer should:
- State the language or standard-library contract accurately.
- Distinguish language guarantees from toolchain, runtime, OS or deployment behavior.
- Explain at least one realistic boundary/failure mode.
- Propose a deterministic test and the evidence needed to reproduce it.
- Avoid unsupported performance, scheduling or memory-layout claims.

## Source sections checked
- [The Go Programming Language Specification](https://go.dev/ref/spec) — Packages; source file organization; package initialization and program execution.
- [Go Modules Reference](https://go.dev/ref/mod) — go.mod files; module paths; versions; module graph and module requirements.
- [Tutorial: Create a Go module](https://go.dev/doc/tutorial/create-module) — Create a module; importing and calling code from another module.

Source-location research checked on 2026-11-15. Independent technical/editorial approval remains pending.

---
Status: DRAFT
Publication: NOT_PUBLISHED
Language: Go
Version baseline: Go 1.27 curriculum target; verify exact runner toolchain before publication
Source review: exact source sections identified/opened; independent review pending
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
