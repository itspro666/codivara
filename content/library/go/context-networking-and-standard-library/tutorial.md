# Practical lab: Context, networking and standard library in Go

## Measurable outcome
Propagate request cancellation and deadlines through standard-library calls without storing request context in long-lived structs.

## Prerequisites
Functions, interfaces, error handling and basic networking.

## Starting point
The companion example is a complete local Go package. Read the `go.mod` and source before running it; note that local execution evidence is not trusted-runner approval.

**`main.go`**

```go
package main

import (
    "context"
    "fmt"
    "io"
    "net"
    "time"
)

func main() {
    ctx, cancel := context.WithTimeout(context.Background(), time.Second)
    defer cancel()

    left, right := net.Pipe()
    defer left.Close()
    defer right.Close()
    go func() {
        defer right.Close()
        _, _ = right.Write([]byte("request"))
    }()
    payload := make([]byte, len("request"))
    if _, err := io.ReadFull(left, payload); err != nil {
        panic(err)
    }
    host, port, err := net.SplitHostPort("127.0.0.1:8080")
    if err != nil { panic(err) }
    select {
    case <-ctx.Done():
        fmt.Println("context:", ctx.Err())
    default:
        fmt.Printf("payload=%s endpoint=%s:%s\n", payload, host, port)
    }
}
```


**`go.mod`**

```text
module example.com/codivara/contextnet

go 1.23
```

## Guided investigation
1. Create a context with a deadline and defer its cancel function.
2. Pass the context explicitly through each operation that may block.
3. Use select on `ctx.Done()` when waiting on a channel or a custom operation.
4. Distinguish cancellation from deadline expiry using `ctx.Err()` and `context.Cause` when appropriate.
5. For an HTTP request, construct it with `http.NewRequestWithContext` and ensure the server/client timeout policy is also explicit.

## Observed local result
```text
payload=request endpoint=127.0.0.1:8080
```

This is the recorded local Go 1.23.2 result where shown. It is not trusted-runner evidence and does not establish behavior on the curriculum's Go 1.27 target.

## Extension exercise
Build a request handler that fans out to two simulated dependencies, uses one overall deadline, cancels both on client cancellation and returns a distinct error for timeout versus application failure.

## Verification record required before publication
- Exact source files and SHA-256 (`8a57eb4ce95705ebeb7721ea6b03a5edd1571dfc634b23c7cfdd142395ae6ca2` for the primary source shown above).
- Pinned Go toolchain, `go` directive, GOOS/GOARCH and build flags.
- Exact command, clean environment, stdout, stderr and exit status.
- Normal, boundary, invalid-input and cancellation tests appropriate to this topic.
- Trusted-runner identity and passing result; local execution alone is insufficient.
- Independent reviewer confirmation that the example teaches the stated topic.

## Source sections checked
- [Go standard library: context](https://go.dev/src/context/context.go) — Context type; cancellation; deadlines; request-scoped values.
- [Go standard library: net](https://go.dev/src/net/net.go) — Dial, Listen, Conn, Listener, IP and host/network operations.

Source-location research checked on 2026-11-15. Independent technical/editorial approval remains pending.

---
Status: DRAFT
Publication: NOT_PUBLISHED
Language: Go
Version baseline: Go 1.27 curriculum target; local example evidence is Go 1.23.2 only
Source review: exact source sections identified/opened; independent review pending
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW


## V75 Go 1.27 source additions (traceability only)

These version-aware Go project sources supplement the package links. Go 1.27.4 is current stable at the review date; some default pkg.go.dev pages resolved to go1.26.5 and warned they were not latest. These links are mirrored for traceability; tutorial/interview claim prose was not claim-reviewed in V75.

- [Go context package source](https://go.dev/src/context/context.go) — Context propagation, cancellation, deadlines and request-scoped values.
- [Go net package source](https://go.dev/src/net/net.go) — Network I/O, TCP/UDP, DNS and listener APIs.
