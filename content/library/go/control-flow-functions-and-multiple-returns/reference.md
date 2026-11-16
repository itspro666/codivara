# Control flow, functions and multiple returns in Go

## Concept and motivation
Go has explicit control flow and functions can return multiple values, commonly pairing a result with an error.

## Design and reasoning model
Treat a function as a contract: identify inputs, output, effects, captured state, error path and lifetime of any returned reference or closure. Explain parameter passing precisely; do not assume that syntax borrowed from another language has the same semantics.

## Complete runnable example

The function returns two values: a result and an error. Callers must inspect the error before relying on the result. The `for range` loop iterates over the slice; the expressionless `switch` selects the first matching case. The nil-slice and negative-value checks are explicit domain policies, not automatic Go runtime validation.

The following is the complete source used for the recorded local run. The module file is in the companion directory `content/examples/go/control-flow-functions-and-multiple-returns` with `go 1.23`.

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

Run from the example directory with `go run .`.

### Observed local output (Go 1.23.2, linux/amd64)

```text
large total: 24
```

This is local execution evidence only. It is not trusted-runner verification and does not prove behavior under Go 1.27. The draft remains blocked from publication.
## Boundary conditions for this topic
Pin go toolchain and the module go directive. The specification and standard-library APIs evolve separately; verify release-specific claims against the chosen version.

The runnable sample covers the central contract and selected boundary behavior. It remains a teaching draft pending independent review, exact Go 1.27 toolchain execution and trusted-runner evidence.

## Common misconceptions
- Assuming parameter passing or closure capture works the same across languages.
- Ignoring lifetime and mutation of captured/shared values.
- Treating an exception or callback failure as impossible because the happy path works.

## Engineering checklist
- Pin Go toolchain and record the complete version/build mode before comparing behavior.
- Add normal, boundary and invalid-input tests that isolate the rule being taught.
- Keep the example minimal; label browser, VM, runtime, standard-library and database behavior separately from language semantics.
- Preserve diagnostics and error context; do not publish observed output until the exact code hash has passing execution evidence.

## Source sections checked

- [The Go Programming Language Specification](https://go.dev/ref/spec) — Statements; Function declarations; Method declarations; Calls; Function literals; return statements.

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
