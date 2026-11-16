# Errors, panic and recover in Go

## Concept and motivation
Errors are ordinary values; panic and recover are intended for exceptional control flow rather than routine error handling.

## Design and reasoning model
Map the failure mechanism to the language: exception, tagged result, error value, optional value, status code or database condition. Show which failures are recoverable and ensure cleanup and context are preserved.

## Complete runnable example

Expected failures are returned as `error` values and wrapped with `%w` so callers can inspect causes using `errors.Is` or `errors.As`. `panic`/`recover` are shown only at an explicit boundary; ordinary validation and operational failures should remain returned errors. `recover` works only from a deferred function in the panicking goroutine.

The following is the complete source used for the recorded local run. The module file is in the companion directory `content/examples/go/errors-panic-and-recover` with `go 1.23`.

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

Run from the example directory with `go run .`.

### Observed local output (Go 1.23.2, linux/amd64)

```text
quantity=12 err=<nil>
invalid=true
boundary: recovered panic at process boundary: unexpected state
```

This is local execution evidence only. It is not trusted-runner verification and does not prove behavior under Go 1.27. The draft remains blocked from publication.
## Boundary conditions for this topic
Pin go toolchain and the module go directive. The specification and standard-library APIs evolve separately; verify release-specific claims against the chosen version.

The runnable sample covers the central contract and selected boundary behavior. It remains a teaching draft pending independent review, exact Go 1.27 toolchain execution and trusted-runner evidence.

## Common misconceptions
- Treating absence, invalid input and infrastructure failure as one condition.
- Catching or suppressing errors without preserving context.
- Assuming cleanup occurs unless the language construct guarantees it.

## Engineering checklist
- Pin Go toolchain and record the complete version/build mode before comparing behavior.
- Add normal, boundary and invalid-input tests that isolate the rule being taught.
- Keep the example minimal; label browser, VM, runtime, standard-library and database behavior separately from language semantics.
- Preserve diagnostics and error context; do not publish observed output until the exact code hash has passing execution evidence.

## Source sections checked

- [The Go Programming Language Specification](https://go.dev/ref/spec) — Errors; Run-time panics.
- [Defer, Panic, and Recover — The Go Blog](https://go.dev/blog/defer-panic-and-recover) — Defer statement execution; panic propagation; recover in deferred functions; public APIs conventionally return errors.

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
