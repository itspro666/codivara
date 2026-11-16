# Practical lab: Control flow, functions and multiple returns in Go

## Measurable outcome
Use Go control flow and multiple return values to make success and failure paths explicit.

## Prerequisites
Functions, conditionals, loops and basic error handling.

## Starting point
The companion example is a complete local Go package. Read the `go.mod` and source before running it; note that local execution evidence is not trusted-runner approval.

**`main.go`**

```go
package main

import (
    "errors"
    "fmt"
)

func subtotal(prices []int) (int, error) {
    if prices == nil {
        return 0, errors.New("prices must not be nil")
    }
    total := 0
    for _, price := range prices {
        if price < 0 {
            return 0, fmt.Errorf("negative price: %d", price)
        }
        total += price
    }
    return total, nil
}

func main() {
    total, err := subtotal([]int{12, 7, 5})
    if err != nil {
        fmt.Println("error:", err)
        return
    }
    switch {
    case total == 0:
        fmt.Println("empty total")
    case total > 20:
        fmt.Println("large total:", total)
    default:
        fmt.Println("total:", total)
    }
}
```


**`go.mod`**

```text
module example.com/codivara/controlflow

go 1.23
```

## Guided investigation
1. Trace the `for range` loop and identify whether it ranges over values or indexes.
2. Follow each return path and note that result and error are separate values.
3. Add a malformed input case and verify the function returns a non-nil error instead of a sentinel that looks successful.
4. Add a `switch` for a domain classification and test each branch plus the default branch.
5. Use a table-driven test for empty, negative, valid and overflow inputs.

## Observed local result
```text
large total: 24
```

This is the recorded local Go 1.23.2 result where shown. It is not trusted-runner evidence and does not establish behavior on the curriculum's Go 1.27 target.

## Extension exercise
Implement a function that totals a slice of integer quantities. Return an error for negative quantities and integer overflow; add table-driven tests for empty input, a normal list, a negative value and the overflow boundary.

## Verification record required before publication
- Exact source files and SHA-256 (`a2522a8105c4f5208108f25acb9942c6a17e08f33412bbea7d8e966247b5b54a` for the primary source shown above).
- Pinned Go toolchain, `go` directive, GOOS/GOARCH and build flags.
- Exact command, clean environment, stdout, stderr and exit status.
- Normal, boundary, invalid-input and cancellation tests appropriate to this topic.
- Trusted-runner identity and passing result; local execution alone is insufficient.
- Independent reviewer confirmation that the example teaches the stated topic.

## Source sections checked
- [The Go Programming Language Specification](https://go.dev/ref/spec) — Statements; Function declarations; Method declarations; Calls; Function literals; return statements.

Source-location research checked on 2026-11-15. Independent technical/editorial approval remains pending.

---
Status: DRAFT
Publication: NOT_PUBLISHED
Language: Go
Version baseline: Go 1.27 curriculum target; local example evidence is Go 1.23.2 only
Source review: exact source sections identified/opened; independent review pending
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
