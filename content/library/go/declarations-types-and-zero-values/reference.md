# Declarations, types and zero values in Go

## Concept and motivation
Go is statically typed; declarations, inferred types and zero values determine the initial state of variables.

## Design and reasoning model
Trace each expression’s type, evaluation order, branch condition and resulting state. Pay attention to short-circuit behavior, conversions, scope and whether the construct returns a value. Avoid relying on side effects whose order is not guaranteed.

## Complete runnable example

The `var` declarations show each type’s zero value: numeric zero, empty string, false, nil slice, nil map and a struct whose fields are zero-valued. A nil map can be read but must be initialized before assignment. Short declaration (`:=`) infers a type from the right-hand expression and is valid inside functions.

The following is the complete source used for the recorded local run. The module file is in the companion directory `content/examples/go/declarations-types-and-zero-values` with `go 1.23`.

**`main.go`**

```go
package main

import "fmt"

type Account struct {
    ID int
    Name string
    Active bool
}

func main() {
    var count int
    var label string
    var active bool
    var items []string
    var balances map[string]int
    var account Account
    inferred := 42
    fmt.Printf("zero=%d,%q,%t,%v,%v,%+v\n", count, label, active, items, balances, account)
    fmt.Printf("inferred=%T:%v\n", inferred, inferred)
}
```

Run from the example directory with `go run .`.

### Observed local output (Go 1.23.2, linux/amd64)

```text
zero=0,"",false,[],map[],{ID:0 Name: Active:false}
inferred=int:42
```

This is local execution evidence only. It is not trusted-runner verification and does not prove behavior under Go 1.27. The draft remains blocked from publication.
## Boundary conditions for this topic
Pin go toolchain and the module go directive. The specification and standard-library APIs evolve separately; verify release-specific claims against the chosen version.

The runnable sample covers the central contract and selected boundary behavior. It remains a teaching draft pending independent review, exact Go 1.27 toolchain execution and trusted-runner evidence.

## Common misconceptions
- Assuming precedence removes the need for parentheses in code with side effects.
- Assuming all operands are evaluated when a language defines short-circuit evaluation.
- Ignoring implicit conversions and boundary overflow/precision behavior.

## Engineering checklist
- Pin Go toolchain and record the complete version/build mode before comparing behavior.
- Add normal, boundary and invalid-input tests that isolate the rule being taught.
- Keep the example minimal; label browser, VM, runtime, standard-library and database behavior separately from language semantics.
- Preserve diagnostics and error context; do not publish observed output until the exact code hash has passing execution evidence.

## Source sections checked

- [The Go Programming Language Specification](https://go.dev/ref/spec) — Declarations and scope; Types; Properties of types and values; zero values.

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
