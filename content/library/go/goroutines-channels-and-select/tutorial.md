# Practical lab: Goroutines, channels and select in Go

## Measurable outcome
Coordinate concurrent work with goroutines, channels and select while preventing leaks and unbounded work.

## Prerequisites
Functions, channels and basic concurrency concepts.

## Starting point
The companion example is a complete local Go package. Read the `go.mod` and source before running it; note that local execution evidence is not trusted-runner approval.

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


**`go.mod`**

```text
module example.com/codivara/concurrency

go 1.23
```

## Guided investigation
1. Trace the worker goroutine and identify which goroutine owns channel closure.
2. Send a bounded number of jobs and collect one result per job.
3. Add a cancellation path and ensure workers can stop when the consumer exits early.
4. Use select to choose between a result and cancellation/deadline.
5. Add a test that detects a blocked sender or goroutine leak under early cancellation.

## Observed local result
```text
sum: 10
```

This is the recorded local Go 1.23.2 result where shown. It is not trusted-runner evidence and does not establish behavior on the curriculum's Go 1.27 target.

## Extension exercise
Build a bounded worker pool that processes jobs, returns results and stops promptly when a context is cancelled. Define channel ownership and ensure every goroutine has a clear exit path.

## Verification record required before publication
- Exact source files and SHA-256 (`104d69626fea96eeb96a01d3739e169c5fc8cc9bd8cc61ed342f9748417aa5e2` for the primary source shown above).
- Pinned Go toolchain, `go` directive, GOOS/GOARCH and build flags.
- Exact command, clean environment, stdout, stderr and exit status.
- Normal, boundary, invalid-input and cancellation tests appropriate to this topic.
- Trusted-runner identity and passing result; local execution alone is insufficient.
- Independent reviewer confirmation that the example teaches the stated topic.

## Source sections checked
- [The Go Programming Language Specification](https://go.dev/ref/spec) — Channel types; Go statements; Select statements; send and receive operations.

Source-location research checked on 2026-11-15. Independent technical/editorial approval remains pending.

---
Status: DRAFT
Publication: NOT_PUBLISHED
Language: Go
Version baseline: Go 1.27 curriculum target; local example evidence is Go 1.23.2 only
Source review: exact source sections identified/opened; independent review pending
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
