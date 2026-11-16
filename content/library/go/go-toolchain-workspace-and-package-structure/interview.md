# Go toolchain, workspace and package structure — Go interview

## Interview question
How do the Go toolchain, package, module and workspace differ, and what must be pinned for a reproducible build?

## Short answer
The toolchain supplies Go commands and compiler/runtime; a package is a directory-level compilation unit; a module is a versioned collection of packages identified by a module path and go.mod; a workspace (go.work) coordinates multiple local modules. Record the exact toolchain, go directive, module graph and build flags.

## Detailed answer
A package groups source files compiled together under one package name. A module is the dependency/versioning unit declared by go.mod and can contain multiple packages. A workspace file lets the Go command work with multiple local modules together; it does not replace their module declarations. The `go` directive declares the minimum Go language/module semantics required by the module and may affect toolchain selection, but it is not itself an installer. Reproducibility requires a pinned compiler distribution/version, target GOOS/GOARCH, dependency graph (including go.sum), workspace policy and command/flags. A clean CI build should not depend on an untracked parent go.work file or a developer-specific module cache.

## Practical code discussion
Use the companion lab for a concrete example. Ask the candidate to explain the state transition, name the relevant Go guarantee, identify one failure/boundary case and propose an automated test. The example is a discussion aid, not a substitute for reasoning about production constraints.

## Follow-up questions
1. What changes when a `go.work` file is discovered in a parent directory?
2. Does the `go` directive install the compiler?
3. Why can `go run .` work locally but fail in a clean CI checkout?
4. How would you pin the toolchain and dependency graph?

## Evaluation rubric
A strong answer should:
- State the language or standard-library contract accurately.
- Distinguish language guarantees from toolchain, runtime, OS or deployment behavior.
- Explain at least one realistic boundary/failure mode.
- Propose a deterministic test and the evidence needed to reproduce it.
- Avoid unsupported performance, scheduling or memory-layout claims.

## Source sections checked
- [Download and install Go](https://go.dev/doc/install) — Go installation; verify the selected toolchain with go version.
- [Tutorial: Create a Go module](https://go.dev/doc/tutorial/create-module) — Create a module; module path; go.mod and dependency version tracking.
- [Tutorial: Getting started with multi-module workspaces](https://go.dev/doc/tutorial/workspaces) — Create a module for your code; multi-module workspace and go.work.

Source-location research checked on 2026-11-15. Independent technical/editorial approval remains pending.

---
Status: DRAFT
Publication: NOT_PUBLISHED
Language: Go
Version baseline: Go 1.27 curriculum target; verify exact runner toolchain before publication
Source review: exact source sections identified/opened; independent review pending
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW


## V75 Go 1.27 source additions (traceability only)

These version-aware Go project sources supplement the package links. Go 1.27.4 is current stable at the review date; some default pkg.go.dev pages resolved to go1.26.5 and warned they were not latest. These links are mirrored for traceability; tutorial/interview claim prose was not claim-reviewed in V75.

- [Go 1.27 release notes](https://go.dev/blog/go1.27) — Version-specific language, toolchain and standard-library changes for Go 1.27.

- [Go release history](https://go.dev/doc/devel/release) — Official stable-release and patch history; the V75 reader cache returned older Go 1.26.5 content, so verify the live page before publication.
