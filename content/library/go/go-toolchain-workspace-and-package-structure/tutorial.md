# Practical lab: Go toolchain, workspace and package structure in Go

## Measurable outcome
Create a reproducible Go command package and distinguish toolchain, module, package and workspace responsibilities.

## Prerequisites
A terminal and Go installed; run `go version` before interpreting any result.

## Starting point
The companion example is a complete local Go package. Read the `go.mod` and source before running it; note that local execution evidence is not trusted-runner approval.

**`main.go`**

```go
package main

import (
    "fmt"
    "runtime"
)

func main() {
    fmt.Printf("toolchain=%s\n", runtime.Version())
    fmt.Printf("target=%s/%s\n", runtime.GOOS, runtime.GOARCH)
}
```


**`go.mod`**

```text
module example.com/codivara/toolchain

go 1.23
```

## Guided investigation
1. Inspect `go.mod`: record the module path and `go` directive. Do not treat the directive as a command that installs a compiler.
2. Run `go env GOTOOLCHAIN GOMOD GOPATH GOOS GOARCH` and record the selected toolchain and target.
3. Run `go run .` from the module root, then run `go list -m` and `go list ./...` to inspect module/package discovery.
4. Copy the project to a clean directory and repeat without relying on a workspace file from a parent directory.
5. For a multi-module repository, create a deliberate `go.work` file and compare package resolution with and without workspace mode.

## Observed local result
```text
toolchain=go1.23.2
target=linux/amd64
```

This is the recorded local Go 1.23.2 result where shown. It is not trusted-runner evidence and does not establish behavior on the curriculum's Go 1.27 target.

## Extension exercise
Create a two-module workspace with one library module and one command module. Pin the module paths, document the go directive and toolchain, then demonstrate that the command builds both with an intentional workspace and with a published module version. Do not add network dependencies to the basic lab.

## Verification record required before publication
- Exact source files and SHA-256 (`aea35d953e0d73eb1742fa2138f261ee5b26a62e3dc03dbb51a8df7c4fbf2652` for the primary source shown above).
- Pinned Go toolchain, `go` directive, GOOS/GOARCH and build flags.
- Exact command, clean environment, stdout, stderr and exit status.
- Normal, boundary, invalid-input and cancellation tests appropriate to this topic.
- Trusted-runner identity and passing result; local execution alone is insufficient.
- Independent reviewer confirmation that the example teaches the stated topic.

## Source sections checked
- [Download and install Go](https://go.dev/doc/install) — Go installation; verify the selected toolchain with go version.
- [Tutorial: Create a Go module](https://go.dev/doc/tutorial/create-module) — Create a module; module path; go.mod and dependency version tracking.
- [Tutorial: Getting started with multi-module workspaces](https://go.dev/doc/tutorial/workspaces) — Create a module for your code; multi-module workspace and go.work.

Source-location research checked on 2026-11-15. Independent technical/editorial approval remains pending.

---
Status: DRAFT
Publication: NOT_PUBLISHED
Language: Go
Version baseline: Go 1.27 curriculum target; local example evidence is Go 1.23.2 only
Source review: exact source sections identified/opened; independent review pending
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW


## V75 Go 1.27 source additions (traceability only)

These version-aware Go project sources supplement the package links. Go 1.27.4 is current stable at the review date; some default pkg.go.dev pages resolved to go1.26.5 and warned they were not latest. These links are mirrored for traceability; tutorial/interview claim prose was not claim-reviewed in V75.

- [Go 1.27 release notes](https://go.dev/blog/go1.27) — Version-specific language, toolchain and standard-library changes for Go 1.27.

- [Go release history](https://go.dev/doc/devel/release) — Official stable-release and patch history; the V75 reader cache returned older Go 1.26.5 content, so verify the live page before publication.
