# Practical lab: Testing, profiling and tooling in Go

## Measurable outcome
Use Go’s testing, coverage, fuzzing and profiling tools to gather reproducible evidence rather than relying on one happy-path run.

## Prerequisites
Packages, functions and command-line use of the Go toolchain.

## Starting point
The companion example is a complete local Go package. Read the `go.mod` and source before running it; note that local execution evidence is not trusted-runner approval.

**`main.go`**

```go
package billing

func Add(a, b int) int { return a + b }
```


**`billing_test.go`**

```go
package billing

import "testing"

func TestAdd(t *testing.T) {
    tests := []struct { name string; a, b, want int }{
        {"positive", 2, 3, 5},
        {"zero", 0, 0, 0},
        {"negative", -2, 1, -1},
    }
    for _, test := range tests {
        t.Run(test.name, func(t *testing.T) {
            if got := Add(test.a, test.b); got != test.want {
                t.Fatalf("Add(%d,%d)=%d want %d", test.a, test.b, got, test.want)
            }
        })
    }
}

func BenchmarkAdd(b *testing.B) {
    for i := 0; i < b.N; i++ { _ = Add(i, i+1) }
}
```


**`go.mod`**

```text
module example.com/codivara/testing

go 1.23
```

## Guided investigation
1. Run `go test ./...` and inspect failures rather than relying on `go run` output.
2. Use table-driven cases for valid, boundary and invalid input.
3. Add a fuzz target whose input is arbitrary bytes and ensure the function does not panic.
4. Run `go test -race -cover ./...` and record both the race and coverage result.
5. Use a benchmark or CPU/heap profile only after defining a representative workload and baseline; do not infer production performance from a tiny sample.

## Observed local result
```text
ok  	example.com/codivara/testing	1.011s	coverage: 100.0% of statements
```

This is the recorded local Go 1.23.2 result where shown. It is not trusted-runner evidence and does not establish behavior on the curriculum's Go 1.27 target.

## Extension exercise
Create a package with table tests, a fuzz test and a benchmark. Record Go version, command, seed corpus, race/coverage output and benchmark environment; document why coverage percentage is not a correctness proof.

## Verification record required before publication
- Exact source files and SHA-256 (`667f1fd63dce4b8cb0c66d3d3a43d6ed7fba3964d52c000dd533a90e0f63c71f` for the primary source shown above).
- Pinned Go toolchain, `go` directive, GOOS/GOARCH and build flags.
- Exact command, clean environment, stdout, stderr and exit status.
- Normal, boundary, invalid-input and cancellation tests appropriate to this topic.
- Trusted-runner identity and passing result; local execution alone is insufficient.
- Independent reviewer confirmation that the example teaches the stated topic.

## Source sections checked
- [Add a test — Go tutorial](https://go.dev/doc/tutorial/add-a-test) — Testing package; _test.go naming; go test; valid and invalid test cases.
- [Diagnostics — Go documentation](https://go.dev/doc/diagnostics) — Profiling; tracing; debugging; runtime statistics and events.
- [Go Fuzzing — Go documentation](https://go.dev/doc/security/fuzz/) — Fuzz tests and generated inputs.
- [Coverage profiling support for integration tests](https://go.dev/doc/build-cover) — Coverage instrumentation and integration-test coverage.

Source-location research checked on 2026-11-15. Independent technical/editorial approval remains pending.

---
Status: DRAFT
Publication: NOT_PUBLISHED
Language: Go
Version baseline: Go 1.27 curriculum target; local example evidence is Go 1.23.2 only
Source review: exact source sections identified/opened; independent review pending
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
