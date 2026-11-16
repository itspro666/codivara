# Practical lab: Packages, modules and dependency management in Go

## Measurable outcome
Separate package boundaries from module versioning and keep dependency resolution reproducible.

## Prerequisites
Basic Go files, imports and command-line usage.

## Starting point
The companion example is a complete local Go package. Read the `go.mod` and source before running it; note that local execution evidence is not trusted-runner approval.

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


**`go.mod`**

```text
module example.com/codivara/billing

go 1.23
```

## Guided investigation
1. Inspect the module path in go.mod and identify which directory is the command package.
2. Move a domain type into a separate package and export only the identifiers needed by the caller.
3. Import the local package by its module-qualified path and run `go test ./...`.
4. Inspect go.mod and go.sum after adding a dependency; explain what each records.
5. Run `go mod tidy` and review the diff instead of treating it as a harmless formatting command.

## Observed local result
```text
$12.50
```

This is the recorded local Go 1.23.2 result where shown. It is not trusted-runner evidence and does not establish behavior on the curriculum's Go 1.27 target.

## Extension exercise
Split a small application into `cmd/app` and `internal/money`. Expose a minimal API, keep implementation details unexported, add package tests and document dependency update policy.

## Verification record required before publication
- Exact source files and SHA-256 (`66e932fa23727761127add54ae3ee8912b716431ac25ce94c610819df55e9ed8` for the primary source shown above).
- Pinned Go toolchain, `go` directive, GOOS/GOARCH and build flags.
- Exact command, clean environment, stdout, stderr and exit status.
- Normal, boundary, invalid-input and cancellation tests appropriate to this topic.
- Trusted-runner identity and passing result; local execution alone is insufficient.
- Independent reviewer confirmation that the example teaches the stated topic.

## Source sections checked
- [The Go Programming Language Specification](https://go.dev/ref/spec) — Packages; source file organization; package initialization and program execution.
- [Go Modules Reference](https://go.dev/ref/mod) — go.mod files; module paths; versions; module graph and module requirements.
- [Tutorial: Create a Go module](https://go.dev/doc/tutorial/create-module) — Create a module; importing and calling code from another module.

Source-location research checked on 2026-11-15. Independent technical/editorial approval remains pending.

---
Status: DRAFT
Publication: NOT_PUBLISHED
Language: Go
Version baseline: Go 1.27 curriculum target; local example evidence is Go 1.23.2 only
Source review: exact source sections identified/opened; independent review pending
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
