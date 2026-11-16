# Packages, modules and dependency management in Go

## Concept and motivation
Modules manage versioned dependencies; package import paths and module paths are related but not interchangeable in every context.

## Design and reasoning model
Separate source-level namespaces, compilation units, package managers and runtime loading. Explain visibility, dependency resolution, initialization side effects and reproducible version constraints.

## Complete runnable example

A module is the dependency/versioning unit declared by `go.mod`; packages are directories of Go source files with one package name. The `money` package is imported by its module-qualified path. Exported identifiers begin with an uppercase letter. The example uses a local package so the module layout is reproducible without fetching third-party dependencies.

The following is the complete source used for the recorded local run. The module file is in the companion directory `content/examples/go/packages-modules-and-dependency-management` with `go 1.23`.

**`main.go`**

```go
package main

import (
    "fmt"
    "example.com/codivara/billing/money"
)

func main() {
    amount := money.Amount{Cents: 1250}
    fmt.Println(amount.String())
}
```

**`money/money.go`**

```go
package money

import "fmt"

type Amount struct { Cents int64 }

func (a Amount) String() string {
    return fmt.Sprintf("$%d.%02d", a.Cents/100, a.Cents%100)
}
```

Run from the example directory with `go run .`.

### Observed local output (Go 1.23.2, linux/amd64)

```text
$12.50
```

This is local execution evidence only. It is not trusted-runner verification and does not prove behavior under Go 1.27. The draft remains blocked from publication.
## Boundary conditions for this topic
Pin go toolchain and the module go directive. The specification and standard-library APIs evolve separately; verify release-specific claims against the chosen version.

The runnable sample covers the central contract and selected boundary behavior. It remains a teaching draft pending independent review, exact Go 1.27 toolchain execution and trusted-runner evidence.

## Common misconceptions
- Confusing a language module/namespace with a package manager or runtime loader.
- Relying on the current working directory or undeclared global dependencies.
- Adding expensive side effects to module initialization.

## Engineering checklist
- Pin Go toolchain and record the complete version/build mode before comparing behavior.
- Add normal, boundary and invalid-input tests that isolate the rule being taught.
- Keep the example minimal; label browser, VM, runtime, standard-library and database behavior separately from language semantics.
- Preserve diagnostics and error context; do not publish observed output until the exact code hash has passing execution evidence.

## Source sections checked

- [The Go Programming Language Specification](https://go.dev/ref/spec) — Packages; source file organization; package initialization and program execution.
- [Go Modules Reference](https://go.dev/ref/mod) — go.mod files; module paths; versions; module graph and module requirements.
- [Tutorial: Create a Go module](https://go.dev/doc/tutorial/create-module) — Create a module; importing and calling code from another module.

Source-location research checked on 2026-11-15. Independent editorial approval remains pending. These references do not verify the example code or authorize publication.
---
Status: DRAFT
Publication: NOT_PUBLISHED
Language: Go
Version baseline: Go 1.27 specification snapshot; verify exact compiler/toolchain and go directive before publishing
Primary source: https://go.dev/ref/spec
Source sections: topic-specific source mappings reviewed in V75; exact page-body evidence recorded per URL; independent editorial review pending.
Code verification: PASSED_LOCAL_ONLY_GO_1_23_2; PENDING_TRUSTED_RUNNER_GO_1_27
Editorial review: PENDING_INDEPENDENT_REVIEW

Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
