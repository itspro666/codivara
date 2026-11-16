# Goroutines, channels and select in Go

## Concept and motivation
Goroutines are lightweight concurrent executions; channels communicate values and select coordinates channel operations.

## Design and reasoning model
Distinguish concurrency from parallel execution. Identify the scheduler/runtime, shared-state model, synchronization guarantees, cancellation path and resource lifecycle; an async keyword alone does not guarantee a new thread.

## Complete runnable example

The goroutine computes independently and communicates its result through a channel. The buffered channel allows the worker to send even if the receiver has not yet been scheduled. `select` waits for one ready communication or the timeout. The timeout is a defensive bound; it is not a guarantee of scheduling fairness or a substitute for cancellation in a long-lived service.

The following is the complete source used for the recorded local run. The module file is in the companion directory `content/examples/go/goroutines-channels-and-select` with `go 1.23`.

**`main.go`**

```go
package main

import (
    "fmt"
    "time"
)

func sum(values []int) <-chan int {
    result := make(chan int, 1)
    go func() {
        total := 0
        for _, value := range values { total += value }
        result <- total
        close(result)
    }()
    return result
}

func main() {
    result := sum([]int{2, 3, 5})
    select {
    case total := <-result:
        fmt.Println("sum:", total)
    case <-time.After(time.Second):
        fmt.Println("timed out")
    }
}
```

Run from the example directory with `go run .`.

### Observed local output (Go 1.23.2, linux/amd64)

```text
sum: 10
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

- [The Go Programming Language Specification](https://go.dev/ref/spec) — Channel types; Go statements; Select statements; send and receive operations.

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
