# Practical lab: Errors, panic and recover in Go

## Measurable outcome
Return ordinary failures as errors, preserve causes while wrapping, and contain panic recovery at deliberate process boundaries.

## Prerequisites
Functions, multiple return values and deferred calls.

## Starting point
The companion example is a complete local Go package. Read the `go.mod` and source before running it; note that local execution evidence is not trusted-runner approval.

**`main.go`**

```go
package main

import (
    "errors"
    "fmt"
    "strconv"
)

var ErrInvalidQuantity = errors.New("invalid quantity")

func parseQuantity(raw string) (int, error) {
    n, err := strconv.Atoi(raw)
    if err != nil {
        return 0, fmt.Errorf("parse quantity %q: %w", raw, err)
    }
    if n < 0 {
        return 0, fmt.Errorf("%w: %d", ErrInvalidQuantity, n)
    }
    return n, nil
}

func recoverBoundary(fn func()) (err error) {
    defer func() {
        if value := recover(); value != nil {
            err = fmt.Errorf("recovered panic at process boundary: %v", value)
        }
    }()
    fn()
    return nil
}

func main() {
    quantity, err := parseQuantity("12")
    fmt.Printf("quantity=%d err=%v\n", quantity, err)
    _, err = parseQuantity("-1")
    fmt.Printf("invalid=%t\n", errors.Is(err, ErrInvalidQuantity))
    err = recoverBoundary(func() { panic("unexpected state") })
    fmt.Println("boundary:", err)
}
```


**`go.mod`**

```text
module example.com/codivara/errors

go 1.23
```

## Guided investigation
1. Run the success and invalid-input paths and inspect the returned error.
2. Wrap an underlying error with `%w` and test it using `errors.Is` or `errors.As`.
3. Use `defer` to release a resource even when a function returns early.
4. Trigger a panic only in the isolated demonstration and recover in a deferred boundary function in the same goroutine.
5. Explain why recovering a panic in a different goroutine does not work and why normal validation should not use panic.

## Observed local result
```text
quantity=12 err=<nil>
invalid=true
boundary: recovered panic at process boundary: unexpected state
```

This is the recorded local Go 1.23.2 result where shown. It is not trusted-runner evidence and does not establish behavior on the curriculum's Go 1.27 target.

## Extension exercise
Implement a parser that wraps `strconv.ErrSyntax` with field context. Add a top-level worker boundary that logs and converts an unexpected panic into a failed job result, while ordinary validation errors remain returned values.

## Verification record required before publication
- Exact source files and SHA-256 (`cbd14eedf755d1f7ed014c6e93d0f40df20617f99d23f027d360f79aaaf0c8de` for the primary source shown above).
- Pinned Go toolchain, `go` directive, GOOS/GOARCH and build flags.
- Exact command, clean environment, stdout, stderr and exit status.
- Normal, boundary, invalid-input and cancellation tests appropriate to this topic.
- Trusted-runner identity and passing result; local execution alone is insufficient.
- Independent reviewer confirmation that the example teaches the stated topic.

## Source sections checked
- [The Go Programming Language Specification](https://go.dev/ref/spec) — Errors; Run-time panics.
- [Defer, Panic, and Recover — The Go Blog](https://go.dev/blog/defer-panic-and-recover) — Defer statement execution; panic propagation; recover in deferred functions; public APIs conventionally return errors.

Source-location research checked on 2026-11-15. Independent technical/editorial approval remains pending.

---
Status: DRAFT
Publication: NOT_PUBLISHED
Language: Go
Version baseline: Go 1.27 curriculum target; local example evidence is Go 1.23.2 only
Source review: exact source sections identified/opened; independent review pending
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
