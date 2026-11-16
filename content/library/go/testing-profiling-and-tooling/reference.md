# Testing, profiling and tooling in Go

## Concept and motivation
The testing package, race detector, pprof and go vet address different quality concerns and should be used together.

## Design and reasoning model
Follow the full path from source or project metadata to the artifact that actually runs. Separate language rules from compiler, linker, interpreter, build-tool, package-manager and host-runtime behavior. Reproducibility depends on recording versions and flags.

## Complete runnable example

The `_test.go` file uses Go’s built-in testing package and table-driven subtests. `go test -race -cover ./...` executes tests with race detection and reports statement coverage. `go test -bench . -benchmem` runs the benchmark and reports allocation metrics; benchmark numbers are machine- and toolchain-specific and must not be generalized without controlled measurements.

The following is the complete source used for the recorded local run. The module file is in the companion directory `content/examples/go/testing-profiling-and-tooling` with `go 1.23`.

**`billing.go`**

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

Run from the example directory with `go test -race -cover ./...`.

### Observed local output (Go 1.23.2, linux/amd64)

```text
ok  	example.com/codivara/testing	1.011s	coverage: 100.0% of statements
```

This is local execution evidence only. It is not trusted-runner verification and does not prove behavior under Go 1.27. The draft remains blocked from publication.
## Boundary conditions for this topic
Pin go toolchain and the module go directive. The specification and standard-library APIs evolve separately; verify release-specific claims against the chosen version.

The runnable sample covers the central contract and selected boundary behavior. It remains a teaching draft pending independent review, exact Go 1.27 toolchain execution and trusted-runner evidence.

## Common misconceptions
- Assuming the compiler, interpreter, build tool and runtime are interchangeable.
- Assuming a successful local build proves reproducibility on a clean machine.
- Treating a tool-specific option as a language guarantee.

## Engineering checklist
- Pin Go toolchain and record the complete version/build mode before comparing behavior.
- Add normal, boundary and invalid-input tests that isolate the rule being taught.
- Keep the example minimal; label browser, VM, runtime, standard-library and database behavior separately from language semantics.
- Preserve diagnostics and error context; do not publish observed output until the exact code hash has passing execution evidence.

## Source sections checked

- [Add a test — Go tutorial](https://go.dev/doc/tutorial/add-a-test) — Testing package; _test.go naming; go test; valid and invalid test cases.
- [Diagnostics — Go documentation](https://go.dev/doc/diagnostics) — Profiling; tracing; debugging; runtime statistics and events.
- [Go Fuzzing — Go documentation](https://go.dev/doc/security/fuzz/) — Fuzz tests and generated inputs.
- [Coverage profiling support for integration tests](https://go.dev/doc/build-cover) — Coverage instrumentation and integration-test coverage.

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
