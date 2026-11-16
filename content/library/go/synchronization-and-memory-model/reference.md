# Synchronization and memory model in Go

## Concept and motivation
The Go memory model specifies synchronization and visibility; data races remain bugs even if the program appears to work.

## Design and reasoning model
Distinguish concurrency from parallel execution. Identify the scheduler/runtime, shared-state model, synchronization guarantees, cancellation path and resource lifecycle; an async keyword alone does not guarantee a new thread.

## Complete runnable example

The mutex serializes concurrent writes to `total`; WaitGroup coordinates completion before the final read. Without the lock, concurrent increments would race. The Go memory model requires synchronization for shared mutable state; use channels or synchronization primitives and verify race-sensitive code with the race detector.

The following is the complete source used for the recorded local run. The module file is in the companion directory `content/examples/go/synchronization-and-memory-model` with `go 1.23`.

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

Run from the example directory with `go run -race .`.

### Observed local output (Go 1.23.2, linux/amd64)

```text
total: 3
```

This is local execution evidence only. It is not trusted-runner verification and does not prove behavior under Go 1.27. The draft remains blocked from publication.
## Boundary conditions for this topic
Pin go toolchain and the module go directive. The specification and standard-library APIs evolve separately; verify release-specific claims against the chosen version.

The runnable sample covers the central contract and selected boundary behavior. It remains a teaching draft pending independent review, exact Go 1.27 toolchain execution and trusted-runner evidence.

## Common misconceptions
- Equating asynchronous execution with parallel execution.
- Assuming task completion order or shared-state visibility without a synchronization guarantee.
- Forgetting cancellation, backpressure and resource limits.

## Engineering checklist
- Pin Go toolchain and record the complete version/build mode before comparing behavior.
- Add normal, boundary and invalid-input tests that isolate the rule being taught.
- Keep the example minimal; label browser, VM, runtime, standard-library and database behavior separately from language semantics.
- Preserve diagnostics and error context; do not publish observed output until the exact code hash has passing execution evidence.

## Source sections checked

- [The Go Memory Model](https://go.dev/ref/mem) — Informal Overview; Data Race Free programs; Synchronization; channel, mutex and atomic synchronization.
- [Go standard library: sync](https://go.dev/src/sync/mutex.go) — Package sync types and synchronization primitives.
- [Go standard library: sync/atomic](https://go.dev/src/sync/mutex.go/atomic) — Package sync/atomic atomic operations.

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


## V75 Go 1.27 source additions

These version-aware Go project sources supplement the package links. The Go release history identifies Go 1.27.4 as the current stable patch at the review date. Some default `pkg.go.dev` pages resolved to Go 1.26.5 and displayed a not-latest warning; the source-code links below provide current Go project references.

- [Go sync.Mutex source](https://go.dev/src/sync/mutex.go) — Mutex semantics, zero value, copying restrictions and synchronization-before relation.
- [Go sync/atomic package source](https://go.dev/src/sync/atomic/doc.go) — Atomic memory primitives and sequential consistency.
