# Structs, methods and embedding in Go

## Concept and motivation
Structs compose fields and methods; embedding promotes selectors but is not inheritance in the class-based sense.

## Design and reasoning model
Separate identity, state, representation and behavior. Explain dispatch and composition before inheritance, and identify constructor/destructor or initialization rules that affect invariants and resource lifetime.

## Complete runnable example

Embedding `Audit` promotes its exported method into the selector set of `Order`, so `order.OwnerLabel()` is available. It is composition, not class inheritance. `ApplyDiscount` has a pointer receiver because it mutates the order; the method guards the domain boundary rather than allowing a negative total.

The following is the complete source used for the recorded local run. The module file is in the companion directory `content/examples/go/structs-methods-and-embedding` with `go 1.23`.

**`main.go`**

```go
package main

import "fmt"

type Audit struct {
    CreatedBy string
}

func (a Audit) OwnerLabel() string { return "owner:" + a.CreatedBy }

type Order struct {
    Audit
    Total int
}

func (o *Order) ApplyDiscount(amount int) {
    if amount > 0 && amount <= o.Total {
        o.Total -= amount
    }
}

func main() {
    order := Order{Audit: Audit{CreatedBy: "system"}, Total: 50}
    order.ApplyDiscount(10)
    fmt.Printf("%s total=%d\n", order.OwnerLabel(), order.Total)
}
```

Run from the example directory with `go run .`.

### Observed local output (Go 1.23.2, linux/amd64)

```text
owner:system total=40
```

This is local execution evidence only. It is not trusted-runner verification and does not prove behavior under Go 1.27. The draft remains blocked from publication.
## Boundary conditions for this topic
Pin go toolchain and the module go directive. The specification and standard-library APIs evolve separately; verify release-specific claims against the chosen version.

The runnable sample covers the central contract and selected boundary behavior. It remains a teaching draft pending independent review, exact Go 1.27 toolchain execution and trusted-runner evidence.

## Common misconceptions
- Assuming a value type and a reference type have identical copy/identity behavior.
- Assuming inheritance is always preferable to composition.
- Ignoring initialization, dispatch or resource-lifetime rules.

## Engineering checklist
- Pin Go toolchain and record the complete version/build mode before comparing behavior.
- Add normal, boundary and invalid-input tests that isolate the rule being taught.
- Keep the example minimal; label browser, VM, runtime, standard-library and database behavior separately from language semantics.
- Preserve diagnostics and error context; do not publish observed output until the exact code hash has passing execution evidence.

## Source sections checked

- [The Go Programming Language Specification](https://go.dev/ref/spec) — Struct types; embedded fields; Method declarations; method sets.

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
