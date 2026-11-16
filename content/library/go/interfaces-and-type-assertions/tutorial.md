# Practical lab: Interfaces and type assertions in Go

## Measurable outcome
Design small implicit interfaces and use safe type assertions while understanding typed nil interface values.

## Prerequisites
Methods, structs and interface declarations.

## Starting point
The companion example is a complete local Go package. Read the `go.mod` and source before running it; note that local execution evidence is not trusted-runner approval.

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


**`go.mod`**

```text
module example.com/codivara/interfaces

go 1.23
```

## Guided investigation
1. Define a consumer-owned interface with only the behavior it needs.
2. Make a concrete type satisfy it by implementing the required method; do not add an explicit declaration.
3. Use a comma-ok assertion for an optional concrete capability.
4. Add a type switch for two known implementations and a default case.
5. Create an interface containing a typed nil pointer and compare it with a nil interface value.

## Observed local result
```text
email:ops@example.test
asserted=true address=ops@example.test
email destination: ops@example.test
```

This is the recorded local Go 1.23.2 result where shown. It is not trusted-runner evidence and does not establish behavior on the curriculum's Go 1.27 target.

## Extension exercise
Implement a notification dispatcher that accepts a minimal `Notifier` interface. Add an optional `Address() string` capability using comma-ok assertion and test a non-supporting implementation and a typed-nil implementation.

## Verification record required before publication
- Exact source files and SHA-256 (`190a3d4a95223ac304b05e4d536bfcb1987b6c6f1cc38dcf02687d00d4287532` for the primary source shown above).
- Pinned Go toolchain, `go` directive, GOOS/GOARCH and build flags.
- Exact command, clean environment, stdout, stderr and exit status.
- Normal, boundary, invalid-input and cancellation tests appropriate to this topic.
- Trusted-runner identity and passing result; local execution alone is insufficient.
- Independent reviewer confirmation that the example teaches the stated topic.

## Source sections checked
- [The Go Programming Language Specification](https://go.dev/ref/spec) — Interface types; type sets; implementations; Type assertions; type switch statements.

Source-location research checked on 2026-11-15. Independent technical/editorial approval remains pending.

---
Status: DRAFT
Publication: NOT_PUBLISHED
Language: Go
Version baseline: Go 1.27 curriculum target; local example evidence is Go 1.23.2 only
Source review: exact source sections identified/opened; independent review pending
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
