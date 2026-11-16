# Practical lab: Arrays, slices, maps and strings in Go

## Measurable outcome
Distinguish array value semantics, slice descriptors, map lookup and UTF-8 byte/rune behavior.

## Prerequisites
Indexing, loops and basic composite types.

## Starting point
The companion example is a complete local Go package. Read the `go.mod` and source before running it; note that local execution evidence is not trusted-runner approval.

**`main.go`**

```go
package main

import (
    "fmt"
    "unicode/utf8"
)

func main() {
    fixed := [3]int{12, 7, 5}
    copied := fixed
    copied[0] = 99

    values := []int{12, 7, 5}
    view := values[:2]
    view[0] = 99

    counts := map[string]int{"go": 2}
    count, ok := counts["rust"]

    word := "café"
    fmt.Printf("array=%v copied=%v\n", fixed, copied)
    fmt.Printf("slice=%v view=%v\n", values, view)
    fmt.Printf("map=%d present=%t\n", count, ok)
    fmt.Printf("string_bytes=%d runes=%d valid=%t\n", len(word), utf8.RuneCountInString(word), utf8.ValidString(word))
}
```


**`go.mod`**

```text
module example.com/codivara/collections

go 1.23
```

## Guided investigation
1. Assign an array to another variable and mutate one copy; compare the original.
2. Create a subslice and mutate an element; observe the shared backing array.
3. Append beyond capacity and inspect whether a new backing array is used without relying on a specific growth factor.
4. Use comma-ok map lookup to distinguish a missing key from a key storing zero.
5. Compare `len(s)` with `utf8.RuneCountInString(s)` for a non-ASCII string; explain that rune count is not grapheme-cluster count.

## Observed local result
```text
array=[12 7 5] copied=[99 7 5]
slice=[99 7 5] view=[99 7]
map=0 present=false
string_bytes=5 runes=4 valid=true
```

This is the recorded local Go 1.23.2 result where shown. It is not trusted-runner evidence and does not establish behavior on the curriculum's Go 1.27 target.

## Extension exercise
Build a small inventory counter that safely reads missing map keys, copies an input array when isolation is required, and reports both UTF-8 byte length and rune count for product labels.

## Verification record required before publication
- Exact source files and SHA-256 (`48a103d823c0dc5099588dc63b9b1553f7f276e6ddff9bb564af66c7a8360a52` for the primary source shown above).
- Pinned Go toolchain, `go` directive, GOOS/GOARCH and build flags.
- Exact command, clean environment, stdout, stderr and exit status.
- Normal, boundary, invalid-input and cancellation tests appropriate to this topic.
- Trusted-runner identity and passing result; local execution alone is insufficient.
- Independent reviewer confirmation that the example teaches the stated topic.

## Source sections checked
- [The Go Programming Language Specification](https://go.dev/ref/spec) — String types; Array types; Slice types; Map types; indexing and slice expressions.

Source-location research checked on 2026-11-15. Independent technical/editorial approval remains pending.

---
Status: DRAFT
Publication: NOT_PUBLISHED
Language: Go
Version baseline: Go 1.27 curriculum target; local example evidence is Go 1.23.2 only
Source review: exact source sections identified/opened; independent review pending
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
