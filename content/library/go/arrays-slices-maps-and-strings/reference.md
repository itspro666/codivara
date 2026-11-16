# Arrays, slices, maps and strings in Go

## Concept and motivation
Arrays have fixed length and are values; slices describe a segment of an underlying array and may share backing storage.

## Design and reasoning model
Choose a collection based on ordering, uniqueness, lookup complexity, mutability and ownership. Distinguish a view/iterator from a materialized copy, and document whether mutations can affect shared backing storage.

## Complete runnable example

Arrays have a fixed length and assignment copies the array. A slice is a descriptor over an underlying array, so changing an element through a subslice can change the original slice. Map lookup’s second result distinguishes a missing key from a stored zero value. String length counts bytes; rune count counts UTF-8 code points, not user-perceived grapheme clusters.

The following is the complete source used for the recorded local run. The module file is in the companion directory `content/examples/go/arrays-slices-maps-and-strings` with `go 1.23`.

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

Run from the example directory with `go run .`.

### Observed local output (Go 1.23.2, linux/amd64)

```text
array=[12 7 5] copied=[99 7 5]
slice=[99 7 5] view=[99 7]
map=0 present=false
string_bytes=5 runes=4 valid=true
```

This is local execution evidence only. It is not trusted-runner verification and does not prove behavior under Go 1.27. The draft remains blocked from publication.
## Boundary conditions for this topic
Pin go toolchain and the module go directive. The specification and standard-library APIs evolve separately; verify release-specific claims against the chosen version.

The runnable sample covers the central contract and selected boundary behavior. It remains a teaching draft pending independent review, exact Go 1.27 toolchain execution and trusted-runner evidence.

## Common misconceptions
- Assuming every collection preserves insertion order or permits duplicates.
- Confusing a view/iterator with a snapshot or copy.
- Ignoring empty input and mutation/iterator invalidation rules.

## Engineering checklist
- Pin Go toolchain and record the complete version/build mode before comparing behavior.
- Add normal, boundary and invalid-input tests that isolate the rule being taught.
- Keep the example minimal; label browser, VM, runtime, standard-library and database behavior separately from language semantics.
- Preserve diagnostics and error context; do not publish observed output until the exact code hash has passing execution evidence.

## Source sections checked

- [The Go Programming Language Specification](https://go.dev/ref/spec) — String types; Array types; Slice types; Map types; indexing and slice expressions.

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
