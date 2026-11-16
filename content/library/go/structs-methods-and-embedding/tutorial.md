# Practical lab: Structs, methods and embedding in Go

## Measurable outcome
Model data with structs, select value or pointer receivers, and use embedding as composition rather than class inheritance.

## Prerequisites
Struct literals, pointers and method calls.

## Starting point
The companion example is a complete local Go package. Read the `go.mod` and source before running it; note that local execution evidence is not trusted-runner approval.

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


**`go.mod`**

```text
module example.com/codivara/structs

go 1.23
```

## Guided investigation
1. Inspect the embedded field and identify which selectors are promoted.
2. Call the promoted method through the outer struct and trace the receiver.
3. Use a pointer receiver for a method that mutates state; compare calling it on an addressable value and a non-addressable expression.
4. Add validation to prevent an invalid state transition and verify the original value remains unchanged on error.
5. Write a test that proves embedding does not create subtype inheritance or virtual override semantics.

## Observed local result
```text
owner:system total=40
```

This is the recorded local Go 1.23.2 result where shown. It is not trusted-runner evidence and does not establish behavior on the curriculum's Go 1.27 target.

## Extension exercise
Create an `Order` struct that embeds an `Audit` struct, exposes an owner label through a promoted method and applies a discount through a pointer receiver. Reject discounts outside the domain range and test that a rejected update leaves the order unchanged.

## Verification record required before publication
- Exact source files and SHA-256 (`f51fec848bc39a9ff24e908ae7508d0bc8ea3025d57fd8d1d06cd994444c101c` for the primary source shown above).
- Pinned Go toolchain, `go` directive, GOOS/GOARCH and build flags.
- Exact command, clean environment, stdout, stderr and exit status.
- Normal, boundary, invalid-input and cancellation tests appropriate to this topic.
- Trusted-runner identity and passing result; local execution alone is insufficient.
- Independent reviewer confirmation that the example teaches the stated topic.

## Source sections checked
- [The Go Programming Language Specification](https://go.dev/ref/spec) — Struct types; embedded fields; Method declarations; method sets.

Source-location research checked on 2026-11-15. Independent technical/editorial approval remains pending.

---
Status: DRAFT
Publication: NOT_PUBLISHED
Language: Go
Version baseline: Go 1.27 curriculum target; local example evidence is Go 1.23.2 only
Source review: exact source sections identified/opened; independent review pending
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
