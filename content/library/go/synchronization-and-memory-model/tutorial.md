# Practical lab: Synchronization and memory model in Go

## Measurable outcome
Establish happens-before relationships for shared state and verify concurrent code with the race detector.

## Prerequisites
Goroutines, mutexes and basic shared-memory concepts.

## Starting point
The companion example is a complete local Go package. Read the `go.mod` and source before running it; note that local execution evidence is not trusted-runner approval.

**`main.go`**

```go
package main

import (
    "fmt"
    "sync"
)

func main() {
    var wg sync.WaitGroup
    var mu sync.Mutex
    total := 0
    for i := 0; i < 3; i++ {
        wg.Add(1)
        go func() {
            defer wg.Done()
            mu.Lock()
            total++
            mu.Unlock()
        }()
    }
    wg.Wait()
    fmt.Println("total:", total)
}
```


**`go.mod`**

```text
module example.com/codivara/synchronization

go 1.23
```

## Guided investigation
1. Run the counter example with multiple goroutines and inspect the final total.
2. Remove the mutex in a separate copy and run `go test -race` or `go run -race` to observe the race detector.
3. Restore synchronization and identify the critical section protected by the mutex.
4. Use a WaitGroup only for lifecycle coordination; do not mistake it for a general data lock.
5. Compare a mutex-protected counter with an atomic counter and document why atomic operations do not make multi-field invariants automatically safe.

## Observed local result
```text
total: 3
```

This is the recorded local Go 1.23.2 result where shown. It is not trusted-runner evidence and does not establish behavior on the curriculum's Go 1.27 target.

## Extension exercise
Implement a concurrent in-memory metrics accumulator. Define the invariant, protect compound updates, run race detection and write a test that repeats concurrent updates under varied scheduling.

## Verification record required before publication
- Exact source files and SHA-256 (`13a8b93e8b42f703571233c410245676c902d0a092b0ef307fde8bb52a3ce9f7` for the primary source shown above).
- Pinned Go toolchain, `go` directive, GOOS/GOARCH and build flags.
- Exact command, clean environment, stdout, stderr and exit status.
- Normal, boundary, invalid-input and cancellation tests appropriate to this topic.
- Trusted-runner identity and passing result; local execution alone is insufficient.
- Independent reviewer confirmation that the example teaches the stated topic.

## Source sections checked
- [The Go Memory Model](https://go.dev/ref/mem) — Informal Overview; Data Race Free programs; Synchronization; channel, mutex and atomic synchronization.
- [Go standard library: sync](https://go.dev/src/sync/mutex.go) — Package sync types and synchronization primitives.
- [Go standard library: sync/atomic](https://go.dev/src/sync/mutex.go/atomic) — Package sync/atomic atomic operations.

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

- [Go sync.Mutex source](https://go.dev/src/sync/mutex.go) — Mutex semantics, zero value, copying restrictions and synchronization-before relation.
- [Go sync/atomic package source](https://go.dev/src/sync/atomic/doc.go) — Atomic memory primitives and sequential consistency.
