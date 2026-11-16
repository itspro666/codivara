# Practical lab: Declarations, types and zero values in Go

## Measurable outcome
Reason about Go declarations, inferred types, zero values and nil-capable types without confusing zero values with allocated storage.

## Prerequisites
Basic variables, functions and composite literals.

## Starting point
The companion example is a complete local Go package. Read the `go.mod` and source before running it; note that local execution evidence is not trusted-runner approval.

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


**`go.mod`**

```text
module example.com/codivara/declarations

go 1.23
```

## Guided investigation
1. Run the example and identify each variable declaration form (`var`, short declaration and composite literal).
2. List the language-defined zero value for each field before any assignment.
3. Read from the nil map and compare the result with a missing key in an initialized map.
4. Attempt a map assignment only after `make`; explain why nil-map reads and writes differ.
5. Add a pointer and interface field to the struct and distinguish a nil interface from an interface holding a typed nil pointer.

## Observed local result
```text
zero=0,"",false,[],map[],{ID:0 Name: Active:false}
inferred=int:42
```

This is the recorded local Go 1.23.2 result where shown. It is not trusted-runner evidence and does not establish behavior on the curriculum's Go 1.27 target.

## Extension exercise
Design a configuration struct with safe zero-value behavior. Add a constructor only for invariants that cannot be represented by the zero value, and tests for nil map, absent key, empty string and optional pointer fields.

## Verification record required before publication
- Exact source files and SHA-256 (`94361ebe5e06627f4849327e7216f5c50c00c25067ffae89cc4254cd7ab6ce30` for the primary source shown above).
- Pinned Go toolchain, `go` directive, GOOS/GOARCH and build flags.
- Exact command, clean environment, stdout, stderr and exit status.
- Normal, boundary, invalid-input and cancellation tests appropriate to this topic.
- Trusted-runner identity and passing result; local execution alone is insufficient.
- Independent reviewer confirmation that the example teaches the stated topic.

## Source sections checked
- [The Go Programming Language Specification](https://go.dev/ref/spec) — Declarations and scope; Types; Properties of types and values; zero values.

Source-location research checked on 2026-11-15. Independent technical/editorial approval remains pending.

---
Status: DRAFT
Publication: NOT_PUBLISHED
Language: Go
Version baseline: Go 1.27 curriculum target; local example evidence is Go 1.23.2 only
Source review: exact source sections identified/opened; independent review pending
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
