# Interfaces and type assertions in Go

## Concept and motivation
Interfaces are satisfied implicitly by implementing their method set; a nil interface and an interface holding a typed nil are not identical.

## Design and reasoning model
Separate identity, state, representation and behavior. Explain dispatch and composition before inheritance, and identify constructor/destructor or initialization rules that affect invariants and resource lifetime.

## Complete runnable example

A type implements an interface implicitly by providing its method set. The comma-ok assertion avoids a panic when the dynamic value is not the requested concrete type. A type switch branches on the dynamic type; a nil interface and an interface containing a typed nil pointer are distinct states and should be tested explicitly in production APIs.

The following is the complete source used for the recorded local run. The module file is in the companion directory `content/examples/go/interfaces-and-type-assertions` with `go 1.23`.

**`main.go`**

```go
package main

import "fmt"

type Notifier interface { Notify() string }
type Email struct { Address string }
func (e Email) Notify() string { return "email:" + e.Address }
type SMS struct { Number string }
func (s SMS) Notify() string { return "sms:" + s.Number }

func describe(n Notifier) {
    switch value := n.(type) {
    case Email:
        fmt.Println("email destination:", value.Address)
    case SMS:
        fmt.Println("sms destination:", value.Number)
    default:
        fmt.Printf("other notifier: %T\n", value)
    }
}

func main() {
    var n Notifier = Email{Address: "ops@example.test"}
    fmt.Println(n.Notify())
    email, ok := n.(Email)
    fmt.Printf("asserted=%t address=%s\n", ok, email.Address)
    describe(n)
}
```

Run from the example directory with `go run .`.

### Observed local output (Go 1.23.2, linux/amd64)

```text
email:ops@example.test
asserted=true address=ops@example.test
email destination: ops@example.test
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

- [The Go Programming Language Specification](https://go.dev/ref/spec) — Interface types; type sets; implementations; Type assertions; type switch statements.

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
