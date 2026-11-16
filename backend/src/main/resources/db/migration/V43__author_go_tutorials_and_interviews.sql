-- Codivara V55: substantive Go tutorial and interview authoring for all 12 existing topics.

-- UPDATE-only: preserves IDs, relationships and all DRAFT/PENDING review/publication states.

-- Existing Go reference examples and their local-only evidence are not promoted to trusted-runner status.

-- Rehearse on clean and existing MySQL 8.4 schemas with verified backup before applying.

SET NAMES utf8mb4;

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Go toolchain, workspace and package structure — Go practical lab', x.summary='A topic-specific Go lab for Go toolchain, workspace and package structure, with reproducible steps, edge cases, extension work and verification requirements.', x.difficulty='BEGINNER',
    x.estimated_minutes=30, x.prerequisites='A terminal and Go installed; run `go version` before interpreting any result.', x.content_markdown='# Practical lab: Go toolchain, workspace and package structure in Go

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
    fmt.Printf("toolchain=%s\\n", runtime.Version())
    fmt.Printf("target=%s/%s\\n", runtime.GOOS, runtime.GOARCH)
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

This is the recorded local Go 1.23.2 result where shown. It is not trusted-runner evidence and does not establish behavior on the curriculum''s Go 1.27 target.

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
Language: Go
Version baseline: Go 1.27 curriculum target; local example evidence is Go 1.23.2 only
Source review: exact source sections identified/opened; independent review pending
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
',
    x.code_language='Go', x.language_version='Go 1.27 curriculum target; local sample evidence Go 1.23.2 only',
    x.code_example='package main

import (
    "fmt"
    "runtime"
)

func main() {
    fmt.Printf("toolchain=%s\\n", runtime.Version())
    fmt.Printf("target=%s/%s\\n", runtime.GOOS, runtime.GOARCH)
}
', x.expected_output='toolchain=go1.23.2
target=linux/amd64
',
    x.walkthrough='1. Inspect `go.mod`: record the module path and `go` directive. Do not treat the directive as a command that installs a compiler.
2. Run `go env GOTOOLCHAIN GOMOD GOPATH GOOS GOARCH` and record the selected toolchain and target.
3. Run `go run .` from the module root, then run `go list -m` and `go list ./...` to inspect module/package discovery.
4. Copy the project to a clean directory and repeat without relying on a workspace file from a parent directory.
5. For a multi-module repository, create a deliberate `go.work` file and compare package resolution with and without workspace mode.', x.project_exercise='Create a two-module workspace with one library module and one command module. Pin the module paths, document the go directive and toolchain, then demonstrate that the command builds both with an intentional workspace and with a published module version. Do not add network dependencies to the basic lab.',
    x.official_source_url='https://go.dev/doc/install', x.code_sha256='aea35d953e0d73eb1742fa2138f261ee5b26a62e3dc03dbb51a8df7c4fbf2652',
    x.review_status='DRAFT', x.code_verification_status='PENDING', x.status='DRAFT'
WHERE l.slug='go' AND t.slug='go-toolchain-workspace-and-package-structure' AND x.slug='go-toolchain-workspace-and-package-structure-practical-lab' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='Download and install Go', s.source_url='https://go.dev/doc/install',
    s.source_section_hint='Go installation; verify the selected toolchain with go version; Create a module; module path; go.mod and dependency version tracking; Create a module for your code; multi-module workspace and go.work', s.source_version='Go 1.27 curriculum target; source pages identified/opened 2026-11-15',
    s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='TUTORIAL' AND s.content_id=(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug='go') AND slug='go-toolchain-workspace-and-package-structure-practical-lab') AND s.source_review_status='PENDING';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Go toolchain, workspace and package structure — Go interview', x.question_text='How do the Go toolchain, package, module and workspace differ, and what must be pinned for a reproducible build?', x.short_answer='The toolchain supplies Go commands and compiler/runtime; a package is a directory-level compilation unit; a module is a versioned collection of packages identified by a module path and go.mod; a workspace (go.work) coordinates multiple local modules. Record the exact toolchain, go directive, module graph and build flags.',
    x.detailed_answer='A package groups source files compiled together under one package name. A module is the dependency/versioning unit declared by go.mod and can contain multiple packages. A workspace file lets the Go command work with multiple local modules together; it does not replace their module declarations. The `go` directive declares the minimum Go language/module semantics required by the module and may affect toolchain selection, but it is not itself an installer. Reproducibility requires a pinned compiler distribution/version, target GOOS/GOARCH, dependency graph (including go.sum), workspace policy and command/flags. A clean CI build should not depend on an untracked parent go.work file or a developer-specific module cache.', x.difficulty='BEGINNER', x.experience_level='FRESHER',
    x.code_language='Go', x.language_version='Go 1.27 curriculum target; local sample evidence Go 1.23.2 only', x.code_example='package main

import (
    "fmt"
    "runtime"
)

func main() {
    fmt.Printf("toolchain=%s\\n", runtime.Version())
    fmt.Printf("target=%s/%s\\n", runtime.GOOS, runtime.GOARCH)
}
',
    x.expected_output='toolchain=go1.23.2
target=linux/amd64
', x.follow_up_questions='1. What changes when a `go.work` file is discovered in a parent directory?
2. Does the `go` directive install the compiler?
3. Why can `go run .` work locally but fail in a clean CI checkout?
4. How would you pin the toolchain and dependency graph?',
    x.interviewer_intent='Evaluates whether the candidate can explain Go toolchain, workspace and package structure in Go, distinguish language guarantees from toolchain/runtime behavior, identify a realistic boundary and propose reproducible tests.',
    x.official_source_url='https://go.dev/doc/install', x.code_sha256='aea35d953e0d73eb1742fa2138f261ee5b26a62e3dc03dbb51a8df7c4fbf2652',
    x.review_status='DRAFT', x.code_verification_status='PENDING', x.status='DRAFT'
WHERE l.slug='go' AND t.slug='go-toolchain-workspace-and-package-structure' AND x.slug='go-toolchain-workspace-and-package-structure-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='Download and install Go', s.source_url='https://go.dev/doc/install',
    s.source_section_hint='Go installation; verify the selected toolchain with go version; Create a module; module path; go.mod and dependency version tracking; Create a module for your code; multi-module workspace and go.work', s.source_version='Go 1.27 curriculum target; source pages identified/opened 2026-11-15',
    s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='INTERVIEW' AND s.content_id=(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug='go') AND slug='go-toolchain-workspace-and-package-structure-interview') AND s.source_review_status='PENDING';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Declarations, types and zero values — Go practical lab', x.summary='A topic-specific Go lab for Declarations, types and zero values, with reproducible steps, edge cases, extension work and verification requirements.', x.difficulty='BEGINNER',
    x.estimated_minutes=30, x.prerequisites='Basic variables, functions and composite literals.', x.content_markdown='# Practical lab: Declarations, types and zero values in Go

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
    fmt.Printf("zero=%d,%q,%t,%v,%v,%+v\\n", count, label, active, items, balances, account)
    fmt.Printf("inferred=%T:%v\\n", inferred, inferred)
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

This is the recorded local Go 1.23.2 result where shown. It is not trusted-runner evidence and does not establish behavior on the curriculum''s Go 1.27 target.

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
Language: Go
Version baseline: Go 1.27 curriculum target; local example evidence is Go 1.23.2 only
Source review: exact source sections identified/opened; independent review pending
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
',
    x.code_language='Go', x.language_version='Go 1.27 curriculum target; local sample evidence Go 1.23.2 only',
    x.code_example='package main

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
    fmt.Printf("zero=%d,%q,%t,%v,%v,%+v\\n", count, label, active, items, balances, account)
    fmt.Printf("inferred=%T:%v\\n", inferred, inferred)
}
', x.expected_output='zero=0,"",false,[],map[],{ID:0 Name: Active:false}
inferred=int:42
',
    x.walkthrough='1. Run the example and identify each variable declaration form (`var`, short declaration and composite literal).
2. List the language-defined zero value for each field before any assignment.
3. Read from the nil map and compare the result with a missing key in an initialized map.
4. Attempt a map assignment only after `make`; explain why nil-map reads and writes differ.
5. Add a pointer and interface field to the struct and distinguish a nil interface from an interface holding a typed nil pointer.', x.project_exercise='Design a configuration struct with safe zero-value behavior. Add a constructor only for invariants that cannot be represented by the zero value, and tests for nil map, absent key, empty string and optional pointer fields.',
    x.official_source_url='https://go.dev/ref/spec', x.code_sha256='94361ebe5e06627f4849327e7216f5c50c00c25067ffae89cc4254cd7ab6ce30',
    x.review_status='DRAFT', x.code_verification_status='PENDING', x.status='DRAFT'
WHERE l.slug='go' AND t.slug='declarations-types-and-zero-values' AND x.slug='declarations-types-and-zero-values-practical-lab' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='The Go Programming Language Specification', s.source_url='https://go.dev/ref/spec',
    s.source_section_hint='Declarations and scope; Types; Properties of types and values; zero values', s.source_version='Go 1.27 curriculum target; source pages identified/opened 2026-11-15',
    s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='TUTORIAL' AND s.content_id=(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug='go') AND slug='declarations-types-and-zero-values-practical-lab') AND s.source_review_status='PENDING';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Declarations, types and zero values — Go interview', x.question_text='What is a Go zero value, and why does a nil map behave differently for reads and writes?', x.short_answer='Every Go variable has a type and a zero value when no explicit initializer is supplied. A nil map can be read safely and returns the element zero value, but assignment to a nil map panics; initialize it with `make` or a map literal before writing.',
    x.detailed_answer='Zero values are type-specific defaults: numeric values are zero, booleans false, strings empty, pointers/maps/slices/functions/channels/interfaces nil, and structs/arrays recursively contain their fields’ zero values. This makes many Go types useful without constructors, but zero-value usability must be designed intentionally. A nil map has no backing hash table: lookup is defined and returns the zero value (plus `ok=false` for comma-ok lookup), while assignment requires initialized storage and panics. A nil slice, by contrast, can be appended to because append may allocate a new backing array. Do not infer that all nil-capable types share identical operations.', x.difficulty='BEGINNER', x.experience_level='FRESHER',
    x.code_language='Go', x.language_version='Go 1.27 curriculum target; local sample evidence Go 1.23.2 only', x.code_example='package main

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
    fmt.Printf("zero=%d,%q,%t,%v,%v,%+v\\n", count, label, active, items, balances, account)
    fmt.Printf("inferred=%T:%v\\n", inferred, inferred)
}
',
    x.expected_output='zero=0,"",false,[],map[],{ID:0 Name: Active:false}
inferred=int:42
', x.follow_up_questions='1. Why is reading a nil map legal but writing to it not?
2. How does comma-ok lookup distinguish an absent key from a stored zero value?
3. When is a constructor still useful despite zero values?
4. What is the difference between a nil interface and a typed nil value inside an interface?',
    x.interviewer_intent='Evaluates whether the candidate can explain Declarations, types and zero values in Go, distinguish language guarantees from toolchain/runtime behavior, identify a realistic boundary and propose reproducible tests.',
    x.official_source_url='https://go.dev/ref/spec', x.code_sha256='94361ebe5e06627f4849327e7216f5c50c00c25067ffae89cc4254cd7ab6ce30',
    x.review_status='DRAFT', x.code_verification_status='PENDING', x.status='DRAFT'
WHERE l.slug='go' AND t.slug='declarations-types-and-zero-values' AND x.slug='declarations-types-and-zero-values-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='The Go Programming Language Specification', s.source_url='https://go.dev/ref/spec',
    s.source_section_hint='Declarations and scope; Types; Properties of types and values; zero values', s.source_version='Go 1.27 curriculum target; source pages identified/opened 2026-11-15',
    s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='INTERVIEW' AND s.content_id=(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug='go') AND slug='declarations-types-and-zero-values-interview') AND s.source_review_status='PENDING';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Control flow, functions and multiple returns — Go practical lab', x.summary='A topic-specific Go lab for Control flow, functions and multiple returns, with reproducible steps, edge cases, extension work and verification requirements.', x.difficulty='BEGINNER',
    x.estimated_minutes=30, x.prerequisites='Functions, conditionals, loops and basic error handling.', x.content_markdown='# Practical lab: Control flow, functions and multiple returns in Go

## Measurable outcome
Use Go control flow and multiple return values to make success and failure paths explicit.

## Prerequisites
Functions, conditionals, loops and basic error handling.

## Starting point
The companion example is a complete local Go package. Read the `go.mod` and source before running it; note that local execution evidence is not trusted-runner approval.

**`main.go`**

```go
package main

import (
    "errors"
    "fmt"
)

func subtotal(prices []int) (int, error) {
    if prices == nil {
        return 0, errors.New("prices must not be nil")
    }
    total := 0
    for _, price := range prices {
        if price < 0 {
            return 0, fmt.Errorf("negative price: %d", price)
        }
        total += price
    }
    return total, nil
}

func main() {
    total, err := subtotal([]int{12, 7, 5})
    if err != nil {
        fmt.Println("error:", err)
        return
    }
    switch {
    case total == 0:
        fmt.Println("empty total")
    case total > 20:
        fmt.Println("large total:", total)
    default:
        fmt.Println("total:", total)
    }
}
```


**`go.mod`**

```text
module example.com/codivara/controlflow

go 1.23
```

## Guided investigation
1. Trace the `for range` loop and identify whether it ranges over values or indexes.
2. Follow each return path and note that result and error are separate values.
3. Add a malformed input case and verify the function returns a non-nil error instead of a sentinel that looks successful.
4. Add a `switch` for a domain classification and test each branch plus the default branch.
5. Use a table-driven test for empty, negative, valid and overflow inputs.

## Observed local result
```text
large total: 24
```

This is the recorded local Go 1.23.2 result where shown. It is not trusted-runner evidence and does not establish behavior on the curriculum''s Go 1.27 target.

## Extension exercise
Implement a function that totals a slice of integer quantities. Return an error for negative quantities and integer overflow; add table-driven tests for empty input, a normal list, a negative value and the overflow boundary.

## Verification record required before publication
- Exact source files and SHA-256 (`a2522a8105c4f5208108f25acb9942c6a17e08f33412bbea7d8e966247b5b54a` for the primary source shown above).
- Pinned Go toolchain, `go` directive, GOOS/GOARCH and build flags.
- Exact command, clean environment, stdout, stderr and exit status.
- Normal, boundary, invalid-input and cancellation tests appropriate to this topic.
- Trusted-runner identity and passing result; local execution alone is insufficient.
- Independent reviewer confirmation that the example teaches the stated topic.

## Source sections checked
- [The Go Programming Language Specification](https://go.dev/ref/spec) — Statements; Function declarations; Method declarations; Calls; Function literals; return statements.

Source-location research checked on 2026-11-15. Independent technical/editorial approval remains pending.

---
Status: DRAFT
Language: Go
Version baseline: Go 1.27 curriculum target; local example evidence is Go 1.23.2 only
Source review: exact source sections identified/opened; independent review pending
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
',
    x.code_language='Go', x.language_version='Go 1.27 curriculum target; local sample evidence Go 1.23.2 only',
    x.code_example='package main

import (
    "errors"
    "fmt"
)

func subtotal(prices []int) (int, error) {
    if prices == nil {
        return 0, errors.New("prices must not be nil")
    }
    total := 0
    for _, price := range prices {
        if price < 0 {
            return 0, fmt.Errorf("negative price: %d", price)
        }
        total += price
    }
    return total, nil
}

func main() {
    total, err := subtotal([]int{12, 7, 5})
    if err != nil {
        fmt.Println("error:", err)
        return
    }
    switch {
    case total == 0:
        fmt.Println("empty total")
    case total > 20:
        fmt.Println("large total:", total)
    default:
        fmt.Println("total:", total)
    }
}
', x.expected_output='large total: 24
',
    x.walkthrough='1. Trace the `for range` loop and identify whether it ranges over values or indexes.
2. Follow each return path and note that result and error are separate values.
3. Add a malformed input case and verify the function returns a non-nil error instead of a sentinel that looks successful.
4. Add a `switch` for a domain classification and test each branch plus the default branch.
5. Use a table-driven test for empty, negative, valid and overflow inputs.', x.project_exercise='Implement a function that totals a slice of integer quantities. Return an error for negative quantities and integer overflow; add table-driven tests for empty input, a normal list, a negative value and the overflow boundary.',
    x.official_source_url='https://go.dev/ref/spec', x.code_sha256='a2522a8105c4f5208108f25acb9942c6a17e08f33412bbea7d8e966247b5b54a',
    x.review_status='DRAFT', x.code_verification_status='PENDING', x.status='DRAFT'
WHERE l.slug='go' AND t.slug='control-flow-functions-and-multiple-returns' AND x.slug='control-flow-functions-and-multiple-returns-practical-lab' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='The Go Programming Language Specification', s.source_url='https://go.dev/ref/spec',
    s.source_section_hint='Statements; Function declarations; Method declarations; Calls; Function literals; return statements', s.source_version='Go 1.27 curriculum target; source pages identified/opened 2026-11-15',
    s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='TUTORIAL' AND s.content_id=(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug='go') AND slug='control-flow-functions-and-multiple-returns-practical-lab') AND s.source_review_status='PENDING';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Control flow, functions and multiple returns — Go interview', x.question_text='Why does Go commonly return `(value, error)`, and what ordering rule should callers follow?', x.short_answer='Go functions can return multiple values, commonly a result and an error. Callers should check the error first and only use the result when the error is nil; this keeps expected failures explicit in the function signature.',
    x.detailed_answer='Multiple results are ordinary values in Go, not exceptions. The `(T, error)` convention makes failure visible to callers and composes with wrapping and inspection via the errors package. The caller should branch on `err != nil` before using the result because the function may return a zero or partial value alongside an error. A good API documents whether a partial result is meaningful. Control flow should make every case explicit: empty inputs, overflow, cancellation and default switch branches need intentional behavior rather than assumptions about typical data.', x.difficulty='BEGINNER', x.experience_level='FRESHER',
    x.code_language='Go', x.language_version='Go 1.27 curriculum target; local sample evidence Go 1.23.2 only', x.code_example='package main

import (
    "errors"
    "fmt"
)

func subtotal(prices []int) (int, error) {
    if prices == nil {
        return 0, errors.New("prices must not be nil")
    }
    total := 0
    for _, price := range prices {
        if price < 0 {
            return 0, fmt.Errorf("negative price: %d", price)
        }
        total += price
    }
    return total, nil
}

func main() {
    total, err := subtotal([]int{12, 7, 5})
    if err != nil {
        fmt.Println("error:", err)
        return
    }
    switch {
    case total == 0:
        fmt.Println("empty total")
    case total > 20:
        fmt.Println("large total:", total)
    default:
        fmt.Println("total:", total)
    }
}
',
    x.expected_output='large total: 24
', x.follow_up_questions='1. Can a function return a useful partial result with a non-nil error?
2. Why should callers inspect `err` before using the result?
3. How would you test integer overflow in a total function?
4. When is a `switch` clearer than a chain of `if` statements?',
    x.interviewer_intent='Evaluates whether the candidate can explain Control flow, functions and multiple returns in Go, distinguish language guarantees from toolchain/runtime behavior, identify a realistic boundary and propose reproducible tests.',
    x.official_source_url='https://go.dev/ref/spec', x.code_sha256='a2522a8105c4f5208108f25acb9942c6a17e08f33412bbea7d8e966247b5b54a',
    x.review_status='DRAFT', x.code_verification_status='PENDING', x.status='DRAFT'
WHERE l.slug='go' AND t.slug='control-flow-functions-and-multiple-returns' AND x.slug='control-flow-functions-and-multiple-returns-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='The Go Programming Language Specification', s.source_url='https://go.dev/ref/spec',
    s.source_section_hint='Statements; Function declarations; Method declarations; Calls; Function literals; return statements', s.source_version='Go 1.27 curriculum target; source pages identified/opened 2026-11-15',
    s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='INTERVIEW' AND s.content_id=(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug='go') AND slug='control-flow-functions-and-multiple-returns-interview') AND s.source_review_status='PENDING';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Arrays, slices, maps and strings — Go practical lab', x.summary='A topic-specific Go lab for Arrays, slices, maps and strings, with reproducible steps, edge cases, extension work and verification requirements.', x.difficulty='INTERMEDIATE',
    x.estimated_minutes=30, x.prerequisites='Indexing, loops and basic composite types.', x.content_markdown='# Practical lab: Arrays, slices, maps and strings in Go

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
    fmt.Printf("array=%v copied=%v\\n", fixed, copied)
    fmt.Printf("slice=%v view=%v\\n", values, view)
    fmt.Printf("map=%d present=%t\\n", count, ok)
    fmt.Printf("string_bytes=%d runes=%d valid=%t\\n", len(word), utf8.RuneCountInString(word), utf8.ValidString(word))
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

This is the recorded local Go 1.23.2 result where shown. It is not trusted-runner evidence and does not establish behavior on the curriculum''s Go 1.27 target.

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
Language: Go
Version baseline: Go 1.27 curriculum target; local example evidence is Go 1.23.2 only
Source review: exact source sections identified/opened; independent review pending
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
',
    x.code_language='Go', x.language_version='Go 1.27 curriculum target; local sample evidence Go 1.23.2 only',
    x.code_example='package main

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
    fmt.Printf("array=%v copied=%v\\n", fixed, copied)
    fmt.Printf("slice=%v view=%v\\n", values, view)
    fmt.Printf("map=%d present=%t\\n", count, ok)
    fmt.Printf("string_bytes=%d runes=%d valid=%t\\n", len(word), utf8.RuneCountInString(word), utf8.ValidString(word))
}
', x.expected_output='array=[12 7 5] copied=[99 7 5]
slice=[99 7 5] view=[99 7]
map=0 present=false
string_bytes=5 runes=4 valid=true
',
    x.walkthrough='1. Assign an array to another variable and mutate one copy; compare the original.
2. Create a subslice and mutate an element; observe the shared backing array.
3. Append beyond capacity and inspect whether a new backing array is used without relying on a specific growth factor.
4. Use comma-ok map lookup to distinguish a missing key from a key storing zero.
5. Compare `len(s)` with `utf8.RuneCountInString(s)` for a non-ASCII string; explain that rune count is not grapheme-cluster count.', x.project_exercise='Build a small inventory counter that safely reads missing map keys, copies an input array when isolation is required, and reports both UTF-8 byte length and rune count for product labels.',
    x.official_source_url='https://go.dev/ref/spec', x.code_sha256='48a103d823c0dc5099588dc63b9b1553f7f276e6ddff9bb564af66c7a8360a52',
    x.review_status='DRAFT', x.code_verification_status='PENDING', x.status='DRAFT'
WHERE l.slug='go' AND t.slug='arrays-slices-maps-and-strings' AND x.slug='arrays-slices-maps-and-strings-practical-lab' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='The Go Programming Language Specification', s.source_url='https://go.dev/ref/spec',
    s.source_section_hint='String types; Array types; Slice types; Map types; indexing and slice expressions', s.source_version='Go 1.27 curriculum target; source pages identified/opened 2026-11-15',
    s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='TUTORIAL' AND s.content_id=(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug='go') AND slug='arrays-slices-maps-and-strings-practical-lab') AND s.source_review_status='PENDING';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Arrays, slices, maps and strings — Go interview', x.question_text='What is the difference between an array and a slice, and why is `len(string)` not a character count?', x.short_answer='Arrays have a fixed length and are values; assigning one copies all elements. A slice is a descriptor over an underlying array, so subslices can share storage. Go strings are immutable byte sequences, normally UTF-8; `len` counts bytes, not Unicode code points or grapheme clusters.',
    x.detailed_answer='An array’s length is part of its type and assignment copies the entire array. A slice contains a pointer to an underlying array plus length and capacity; copying a slice copies that descriptor, not the backing elements. This creates aliasing between slices until append allocates new storage. Map lookup’s comma-ok form separates an absent key from a present key whose value is the zero value. A string stores bytes; UTF-8 decoding yields runes (Unicode code points), while user-perceived graphemes may combine multiple runes. Never use byte length as a UI character count.', x.difficulty='INTERMEDIATE', x.experience_level='FRESHER',
    x.code_language='Go', x.language_version='Go 1.27 curriculum target; local sample evidence Go 1.23.2 only', x.code_example='package main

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
    fmt.Printf("array=%v copied=%v\\n", fixed, copied)
    fmt.Printf("slice=%v view=%v\\n", values, view)
    fmt.Printf("map=%d present=%t\\n", count, ok)
    fmt.Printf("string_bytes=%d runes=%d valid=%t\\n", len(word), utf8.RuneCountInString(word), utf8.ValidString(word))
}
',
    x.expected_output='array=[12 7 5] copied=[99 7 5]
slice=[99 7 5] view=[99 7]
map=0 present=false
string_bytes=5 runes=4 valid=true
', x.follow_up_questions='1. When can append cause slices to stop sharing storage?
2. Why is a map lookup with comma-ok important?
3. How can a string contain fewer runes than bytes?
4. Why is rune count still not the same as grapheme count?',
    x.interviewer_intent='Evaluates whether the candidate can explain Arrays, slices, maps and strings in Go, distinguish language guarantees from toolchain/runtime behavior, identify a realistic boundary and propose reproducible tests.',
    x.official_source_url='https://go.dev/ref/spec', x.code_sha256='48a103d823c0dc5099588dc63b9b1553f7f276e6ddff9bb564af66c7a8360a52',
    x.review_status='DRAFT', x.code_verification_status='PENDING', x.status='DRAFT'
WHERE l.slug='go' AND t.slug='arrays-slices-maps-and-strings' AND x.slug='arrays-slices-maps-and-strings-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='The Go Programming Language Specification', s.source_url='https://go.dev/ref/spec',
    s.source_section_hint='String types; Array types; Slice types; Map types; indexing and slice expressions', s.source_version='Go 1.27 curriculum target; source pages identified/opened 2026-11-15',
    s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='INTERVIEW' AND s.content_id=(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug='go') AND slug='arrays-slices-maps-and-strings-interview') AND s.source_review_status='PENDING';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Structs, methods and embedding — Go practical lab', x.summary='A topic-specific Go lab for Structs, methods and embedding, with reproducible steps, edge cases, extension work and verification requirements.', x.difficulty='INTERMEDIATE',
    x.estimated_minutes=30, x.prerequisites='Struct literals, pointers and method calls.', x.content_markdown='# Practical lab: Structs, methods and embedding in Go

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
    fmt.Printf("%s total=%d\\n", order.OwnerLabel(), order.Total)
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

This is the recorded local Go 1.23.2 result where shown. It is not trusted-runner evidence and does not establish behavior on the curriculum''s Go 1.27 target.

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
Language: Go
Version baseline: Go 1.27 curriculum target; local example evidence is Go 1.23.2 only
Source review: exact source sections identified/opened; independent review pending
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
',
    x.code_language='Go', x.language_version='Go 1.27 curriculum target; local sample evidence Go 1.23.2 only',
    x.code_example='package main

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
    fmt.Printf("%s total=%d\\n", order.OwnerLabel(), order.Total)
}
', x.expected_output='owner:system total=40
',
    x.walkthrough='1. Inspect the embedded field and identify which selectors are promoted.
2. Call the promoted method through the outer struct and trace the receiver.
3. Use a pointer receiver for a method that mutates state; compare calling it on an addressable value and a non-addressable expression.
4. Add validation to prevent an invalid state transition and verify the original value remains unchanged on error.
5. Write a test that proves embedding does not create subtype inheritance or virtual override semantics.', x.project_exercise='Create an `Order` struct that embeds an `Audit` struct, exposes an owner label through a promoted method and applies a discount through a pointer receiver. Reject discounts outside the domain range and test that a rejected update leaves the order unchanged.',
    x.official_source_url='https://go.dev/ref/spec', x.code_sha256='f51fec848bc39a9ff24e908ae7508d0bc8ea3025d57fd8d1d06cd994444c101c',
    x.review_status='DRAFT', x.code_verification_status='PENDING', x.status='DRAFT'
WHERE l.slug='go' AND t.slug='structs-methods-and-embedding' AND x.slug='structs-methods-and-embedding-practical-lab' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='The Go Programming Language Specification', s.source_url='https://go.dev/ref/spec',
    s.source_section_hint='Struct types; embedded fields; Method declarations; method sets', s.source_version='Go 1.27 curriculum target; source pages identified/opened 2026-11-15',
    s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='TUTORIAL' AND s.content_id=(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug='go') AND slug='structs-methods-and-embedding-practical-lab') AND s.source_review_status='PENDING';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Structs, methods and embedding — Go interview', x.question_text='What does Go embedding do, and when should a method use a pointer receiver?', x.short_answer='Embedding promotes selected fields and methods into the outer type’s selector set; it is composition, not inheritance. Use a pointer receiver when the method mutates the receiver, avoids copying a large value or needs consistent method-set behavior.',
    x.detailed_answer='A struct is a product type whose fields form its data layout. An embedded field is declared without an explicit field name and may promote selectors, which can make composition convenient. It does not create a superclass relationship or automatic virtual dispatch. Method sets differ for `T` and `*T`; a pointer receiver is appropriate for mutation, large structs, or methods that should operate on one shared instance. The address-taking convenience for an addressable value is syntax sugar, not a reason to ignore method-set rules when satisfying interfaces.', x.difficulty='INTERMEDIATE', x.experience_level='FRESHER',
    x.code_language='Go', x.language_version='Go 1.27 curriculum target; local sample evidence Go 1.23.2 only', x.code_example='package main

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
    fmt.Printf("%s total=%d\\n", order.OwnerLabel(), order.Total)
}
',
    x.expected_output='owner:system total=40
', x.follow_up_questions='1. How do method sets differ for `T` and `*T`?
2. Does embedding make the outer type a subtype of the embedded type?
3. When can a value receiver accidentally copy too much state?
4. How can promoted field-name collisions affect selector resolution?',
    x.interviewer_intent='Evaluates whether the candidate can explain Structs, methods and embedding in Go, distinguish language guarantees from toolchain/runtime behavior, identify a realistic boundary and propose reproducible tests.',
    x.official_source_url='https://go.dev/ref/spec', x.code_sha256='f51fec848bc39a9ff24e908ae7508d0bc8ea3025d57fd8d1d06cd994444c101c',
    x.review_status='DRAFT', x.code_verification_status='PENDING', x.status='DRAFT'
WHERE l.slug='go' AND t.slug='structs-methods-and-embedding' AND x.slug='structs-methods-and-embedding-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='The Go Programming Language Specification', s.source_url='https://go.dev/ref/spec',
    s.source_section_hint='Struct types; embedded fields; Method declarations; method sets', s.source_version='Go 1.27 curriculum target; source pages identified/opened 2026-11-15',
    s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='INTERVIEW' AND s.content_id=(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug='go') AND slug='structs-methods-and-embedding-interview') AND s.source_review_status='PENDING';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Interfaces and type assertions — Go practical lab', x.summary='A topic-specific Go lab for Interfaces and type assertions, with reproducible steps, edge cases, extension work and verification requirements.', x.difficulty='INTERMEDIATE',
    x.estimated_minutes=30, x.prerequisites='Methods, structs and interface declarations.', x.content_markdown='# Practical lab: Interfaces and type assertions in Go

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
        fmt.Printf("other notifier: %T\\n", value)
    }
}

func main() {
    var n Notifier = Email{Address: "ops@example.test"}
    fmt.Println(n.Notify())
    email, ok := n.(Email)
    fmt.Printf("asserted=%t address=%s\\n", ok, email.Address)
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

This is the recorded local Go 1.23.2 result where shown. It is not trusted-runner evidence and does not establish behavior on the curriculum''s Go 1.27 target.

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
Language: Go
Version baseline: Go 1.27 curriculum target; local example evidence is Go 1.23.2 only
Source review: exact source sections identified/opened; independent review pending
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
',
    x.code_language='Go', x.language_version='Go 1.27 curriculum target; local sample evidence Go 1.23.2 only',
    x.code_example='package main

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
        fmt.Printf("other notifier: %T\\n", value)
    }
}

func main() {
    var n Notifier = Email{Address: "ops@example.test"}
    fmt.Println(n.Notify())
    email, ok := n.(Email)
    fmt.Printf("asserted=%t address=%s\\n", ok, email.Address)
    describe(n)
}
', x.expected_output='email:ops@example.test
asserted=true address=ops@example.test
email destination: ops@example.test
',
    x.walkthrough='1. Define a consumer-owned interface with only the behavior it needs.
2. Make a concrete type satisfy it by implementing the required method; do not add an explicit declaration.
3. Use a comma-ok assertion for an optional concrete capability.
4. Add a type switch for two known implementations and a default case.
5. Create an interface containing a typed nil pointer and compare it with a nil interface value.', x.project_exercise='Implement a notification dispatcher that accepts a minimal `Notifier` interface. Add an optional `Address() string` capability using comma-ok assertion and test a non-supporting implementation and a typed-nil implementation.',
    x.official_source_url='https://go.dev/ref/spec', x.code_sha256='190a3d4a95223ac304b05e4d536bfcb1987b6c6f1cc38dcf02687d00d4287532',
    x.review_status='DRAFT', x.code_verification_status='PENDING', x.status='DRAFT'
WHERE l.slug='go' AND t.slug='interfaces-and-type-assertions' AND x.slug='interfaces-and-type-assertions-practical-lab' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='The Go Programming Language Specification', s.source_url='https://go.dev/ref/spec',
    s.source_section_hint='Interface types; type sets; implementations; Type assertions; type switch statements', s.source_version='Go 1.27 curriculum target; source pages identified/opened 2026-11-15',
    s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='TUTORIAL' AND s.content_id=(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug='go') AND slug='interfaces-and-type-assertions-practical-lab') AND s.source_review_status='PENDING';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Interfaces and type assertions — Go interview', x.question_text='How does implicit interface implementation work in Go, and what is the typed-nil interface pitfall?', x.short_answer='A concrete type implements an interface implicitly when its method set satisfies the interface. An interface value carries a dynamic type and dynamic value; an interface holding a typed nil pointer is not equal to nil because its dynamic type is present.',
    x.detailed_answer='Go interfaces describe method sets. A type satisfies an interface without an `implements` declaration, which encourages small interfaces at the point of use. A type assertion checks the dynamic value’s concrete type; the comma-ok form avoids panic on mismatch. An interface value is nil only when both its dynamic type and dynamic value are absent. If it contains `(*T)(nil)`, the interface itself is non-nil, which can surprise error-returning APIs and nil checks. Design methods to handle nil receivers only when that behavior is intentional and documented.', x.difficulty='INTERMEDIATE', x.experience_level='FRESHER',
    x.code_language='Go', x.language_version='Go 1.27 curriculum target; local sample evidence Go 1.23.2 only', x.code_example='package main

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
        fmt.Printf("other notifier: %T\\n", value)
    }
}

func main() {
    var n Notifier = Email{Address: "ops@example.test"}
    fmt.Println(n.Notify())
    email, ok := n.(Email)
    fmt.Printf("asserted=%t address=%s\\n", ok, email.Address)
    describe(n)
}
',
    x.expected_output='email:ops@example.test
asserted=true address=ops@example.test
email destination: ops@example.test
', x.follow_up_questions='1. Why are small interfaces usually easier to compose?
2. What does the comma-ok form of a type assertion return?
3. Why can an `error` interface containing a nil pointer be non-nil?
4. When should a type switch be preferred over repeated assertions?',
    x.interviewer_intent='Evaluates whether the candidate can explain Interfaces and type assertions in Go, distinguish language guarantees from toolchain/runtime behavior, identify a realistic boundary and propose reproducible tests.',
    x.official_source_url='https://go.dev/ref/spec', x.code_sha256='190a3d4a95223ac304b05e4d536bfcb1987b6c6f1cc38dcf02687d00d4287532',
    x.review_status='DRAFT', x.code_verification_status='PENDING', x.status='DRAFT'
WHERE l.slug='go' AND t.slug='interfaces-and-type-assertions' AND x.slug='interfaces-and-type-assertions-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='The Go Programming Language Specification', s.source_url='https://go.dev/ref/spec',
    s.source_section_hint='Interface types; type sets; implementations; Type assertions; type switch statements', s.source_version='Go 1.27 curriculum target; source pages identified/opened 2026-11-15',
    s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='INTERVIEW' AND s.content_id=(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug='go') AND slug='interfaces-and-type-assertions-interview') AND s.source_review_status='PENDING';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Errors, panic and recover — Go practical lab', x.summary='A topic-specific Go lab for Errors, panic and recover, with reproducible steps, edge cases, extension work and verification requirements.', x.difficulty='INTERMEDIATE',
    x.estimated_minutes=30, x.prerequisites='Functions, multiple return values and deferred calls.', x.content_markdown='# Practical lab: Errors, panic and recover in Go

## Measurable outcome
Return ordinary failures as errors, preserve causes while wrapping, and contain panic recovery at deliberate process boundaries.

## Prerequisites
Functions, multiple return values and deferred calls.

## Starting point
The companion example is a complete local Go package. Read the `go.mod` and source before running it; note that local execution evidence is not trusted-runner approval.

**`main.go`**

```go
package main

import (
    "errors"
    "fmt"
    "strconv"
)

var ErrInvalidQuantity = errors.New("invalid quantity")

func parseQuantity(raw string) (int, error) {
    n, err := strconv.Atoi(raw)
    if err != nil {
        return 0, fmt.Errorf("parse quantity %q: %w", raw, err)
    }
    if n < 0 {
        return 0, fmt.Errorf("%w: %d", ErrInvalidQuantity, n)
    }
    return n, nil
}

func recoverBoundary(fn func()) (err error) {
    defer func() {
        if value := recover(); value != nil {
            err = fmt.Errorf("recovered panic at process boundary: %v", value)
        }
    }()
    fn()
    return nil
}

func main() {
    quantity, err := parseQuantity("12")
    fmt.Printf("quantity=%d err=%v\\n", quantity, err)
    _, err = parseQuantity("-1")
    fmt.Printf("invalid=%t\\n", errors.Is(err, ErrInvalidQuantity))
    err = recoverBoundary(func() { panic("unexpected state") })
    fmt.Println("boundary:", err)
}
```


**`go.mod`**

```text
module example.com/codivara/errors

go 1.23
```

## Guided investigation
1. Run the success and invalid-input paths and inspect the returned error.
2. Wrap an underlying error with `%w` and test it using `errors.Is` or `errors.As`.
3. Use `defer` to release a resource even when a function returns early.
4. Trigger a panic only in the isolated demonstration and recover in a deferred boundary function in the same goroutine.
5. Explain why recovering a panic in a different goroutine does not work and why normal validation should not use panic.

## Observed local result
```text
quantity=12 err=<nil>
invalid=true
boundary: recovered panic at process boundary: unexpected state
```

This is the recorded local Go 1.23.2 result where shown. It is not trusted-runner evidence and does not establish behavior on the curriculum''s Go 1.27 target.

## Extension exercise
Implement a parser that wraps `strconv.ErrSyntax` with field context. Add a top-level worker boundary that logs and converts an unexpected panic into a failed job result, while ordinary validation errors remain returned values.

## Verification record required before publication
- Exact source files and SHA-256 (`cbd14eedf755d1f7ed014c6e93d0f40df20617f99d23f027d360f79aaaf0c8de` for the primary source shown above).
- Pinned Go toolchain, `go` directive, GOOS/GOARCH and build flags.
- Exact command, clean environment, stdout, stderr and exit status.
- Normal, boundary, invalid-input and cancellation tests appropriate to this topic.
- Trusted-runner identity and passing result; local execution alone is insufficient.
- Independent reviewer confirmation that the example teaches the stated topic.

## Source sections checked
- [The Go Programming Language Specification](https://go.dev/ref/spec) — Errors; Run-time panics.
- [Defer, Panic, and Recover — The Go Blog](https://go.dev/blog/defer-panic-and-recover) — Defer statement execution; panic propagation; recover in deferred functions; public APIs conventionally return errors.

Source-location research checked on 2026-11-15. Independent technical/editorial approval remains pending.

---
Status: DRAFT
Language: Go
Version baseline: Go 1.27 curriculum target; local example evidence is Go 1.23.2 only
Source review: exact source sections identified/opened; independent review pending
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
',
    x.code_language='Go', x.language_version='Go 1.27 curriculum target; local sample evidence Go 1.23.2 only',
    x.code_example='package main

import (
    "errors"
    "fmt"
    "strconv"
)

var ErrInvalidQuantity = errors.New("invalid quantity")

func parseQuantity(raw string) (int, error) {
    n, err := strconv.Atoi(raw)
    if err != nil {
        return 0, fmt.Errorf("parse quantity %q: %w", raw, err)
    }
    if n < 0 {
        return 0, fmt.Errorf("%w: %d", ErrInvalidQuantity, n)
    }
    return n, nil
}

func recoverBoundary(fn func()) (err error) {
    defer func() {
        if value := recover(); value != nil {
            err = fmt.Errorf("recovered panic at process boundary: %v", value)
        }
    }()
    fn()
    return nil
}

func main() {
    quantity, err := parseQuantity("12")
    fmt.Printf("quantity=%d err=%v\\n", quantity, err)
    _, err = parseQuantity("-1")
    fmt.Printf("invalid=%t\\n", errors.Is(err, ErrInvalidQuantity))
    err = recoverBoundary(func() { panic("unexpected state") })
    fmt.Println("boundary:", err)
}
', x.expected_output='quantity=12 err=<nil>
invalid=true
boundary: recovered panic at process boundary: unexpected state
',
    x.walkthrough='1. Run the success and invalid-input paths and inspect the returned error.
2. Wrap an underlying error with `%w` and test it using `errors.Is` or `errors.As`.
3. Use `defer` to release a resource even when a function returns early.
4. Trigger a panic only in the isolated demonstration and recover in a deferred boundary function in the same goroutine.
5. Explain why recovering a panic in a different goroutine does not work and why normal validation should not use panic.', x.project_exercise='Implement a parser that wraps `strconv.ErrSyntax` with field context. Add a top-level worker boundary that logs and converts an unexpected panic into a failed job result, while ordinary validation errors remain returned values.',
    x.official_source_url='https://go.dev/ref/spec', x.code_sha256='cbd14eedf755d1f7ed014c6e93d0f40df20617f99d23f027d360f79aaaf0c8de',
    x.review_status='DRAFT', x.code_verification_status='PENDING', x.status='DRAFT'
WHERE l.slug='go' AND t.slug='errors-panic-and-recover' AND x.slug='errors-panic-and-recover-practical-lab' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='The Go Programming Language Specification', s.source_url='https://go.dev/ref/spec',
    s.source_section_hint='Errors; Run-time panics; Defer statement execution; panic propagation; recover in deferred functions; public APIs conventionally return errors', s.source_version='Go 1.27 curriculum target; source pages identified/opened 2026-11-15',
    s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='TUTORIAL' AND s.content_id=(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug='go') AND slug='errors-panic-and-recover-practical-lab') AND s.source_review_status='PENDING';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Errors, panic and recover — Go interview', x.question_text='When should Go code return an error, and where is `recover` effective?', x.short_answer='Return errors for expected operational and validation failures; wrap with `%w` to preserve inspectable causes. `recover` only stops a panic when called by a deferred function in the same panicking goroutine, so use it only at a deliberate boundary.',
    x.detailed_answer='Go’s error interface represents ordinary failure as a value. Add context with `fmt.Errorf("...: %w", err)` so callers can use `errors.Is` and `errors.As`. `defer` runs during normal return and panic unwinding, making it useful for cleanup. A panic indicates an unexpected condition or violated invariant; it should not replace normal input validation. `recover` is effective only inside a deferred function on the same goroutine that is panicking. A service may recover at a request/job boundary to prevent one faulty task from crashing a worker process, but must capture stack/context, mark the operation failed and avoid silently continuing with corrupted state.', x.difficulty='INTERMEDIATE', x.experience_level='FRESHER',
    x.code_language='Go', x.language_version='Go 1.27 curriculum target; local sample evidence Go 1.23.2 only', x.code_example='package main

import (
    "errors"
    "fmt"
    "strconv"
)

var ErrInvalidQuantity = errors.New("invalid quantity")

func parseQuantity(raw string) (int, error) {
    n, err := strconv.Atoi(raw)
    if err != nil {
        return 0, fmt.Errorf("parse quantity %q: %w", raw, err)
    }
    if n < 0 {
        return 0, fmt.Errorf("%w: %d", ErrInvalidQuantity, n)
    }
    return n, nil
}

func recoverBoundary(fn func()) (err error) {
    defer func() {
        if value := recover(); value != nil {
            err = fmt.Errorf("recovered panic at process boundary: %v", value)
        }
    }()
    fn()
    return nil
}

func main() {
    quantity, err := parseQuantity("12")
    fmt.Printf("quantity=%d err=%v\\n", quantity, err)
    _, err = parseQuantity("-1")
    fmt.Printf("invalid=%t\\n", errors.Is(err, ErrInvalidQuantity))
    err = recoverBoundary(func() { panic("unexpected state") })
    fmt.Println("boundary:", err)
}
',
    x.expected_output='quantity=12 err=<nil>
invalid=true
boundary: recovered panic at process boundary: unexpected state
', x.follow_up_questions='1. Why use `%w` rather than `%v` when wrapping?
2. How do `errors.Is` and `errors.As` differ?
3. Can one goroutine recover a panic from another?
4. Why should a parser return an error instead of panicking for invalid user input?',
    x.interviewer_intent='Evaluates whether the candidate can explain Errors, panic and recover in Go, distinguish language guarantees from toolchain/runtime behavior, identify a realistic boundary and propose reproducible tests.',
    x.official_source_url='https://go.dev/ref/spec', x.code_sha256='cbd14eedf755d1f7ed014c6e93d0f40df20617f99d23f027d360f79aaaf0c8de',
    x.review_status='DRAFT', x.code_verification_status='PENDING', x.status='DRAFT'
WHERE l.slug='go' AND t.slug='errors-panic-and-recover' AND x.slug='errors-panic-and-recover-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='The Go Programming Language Specification', s.source_url='https://go.dev/ref/spec',
    s.source_section_hint='Errors; Run-time panics; Defer statement execution; panic propagation; recover in deferred functions; public APIs conventionally return errors', s.source_version='Go 1.27 curriculum target; source pages identified/opened 2026-11-15',
    s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='INTERVIEW' AND s.content_id=(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug='go') AND slug='errors-panic-and-recover-interview') AND s.source_review_status='PENDING';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Packages, modules and dependency management — Go practical lab', x.summary='A topic-specific Go lab for Packages, modules and dependency management, with reproducible steps, edge cases, extension work and verification requirements.', x.difficulty='INTERMEDIATE',
    x.estimated_minutes=30, x.prerequisites='Basic Go files, imports and command-line usage.', x.content_markdown='# Practical lab: Packages, modules and dependency management in Go

## Measurable outcome
Separate package boundaries from module versioning and keep dependency resolution reproducible.

## Prerequisites
Basic Go files, imports and command-line usage.

## Starting point
The companion example is a complete local Go package. Read the `go.mod` and source before running it; note that local execution evidence is not trusted-runner approval.

**`main.go`**

```go
package main

import (
    "fmt"
    "example.com/codivara/billing/money"
)

func main() {
    amount := money.Amount{Cents: 1250}
    fmt.Println(amount.String())
}
```


**`money/money.go`**

```go
package money

import "fmt"

type Amount struct { Cents int64 }

func (a Amount) String() string {
    return fmt.Sprintf("$%d.%02d", a.Cents/100, a.Cents%100)
}
```


**`go.mod`**

```text
module example.com/codivara/billing

go 1.23
```

## Guided investigation
1. Inspect the module path in go.mod and identify which directory is the command package.
2. Move a domain type into a separate package and export only the identifiers needed by the caller.
3. Import the local package by its module-qualified path and run `go test ./...`.
4. Inspect go.mod and go.sum after adding a dependency; explain what each records.
5. Run `go mod tidy` and review the diff instead of treating it as a harmless formatting command.

## Observed local result
```text
$12.50
```

This is the recorded local Go 1.23.2 result where shown. It is not trusted-runner evidence and does not establish behavior on the curriculum''s Go 1.27 target.

## Extension exercise
Split a small application into `cmd/app` and `internal/money`. Expose a minimal API, keep implementation details unexported, add package tests and document dependency update policy.

## Verification record required before publication
- Exact source files and SHA-256 (`66e932fa23727761127add54ae3ee8912b716431ac25ce94c610819df55e9ed8` for the primary source shown above).
- Pinned Go toolchain, `go` directive, GOOS/GOARCH and build flags.
- Exact command, clean environment, stdout, stderr and exit status.
- Normal, boundary, invalid-input and cancellation tests appropriate to this topic.
- Trusted-runner identity and passing result; local execution alone is insufficient.
- Independent reviewer confirmation that the example teaches the stated topic.

## Source sections checked
- [The Go Programming Language Specification](https://go.dev/ref/spec) — Packages; source file organization; package initialization and program execution.
- [Go Modules Reference](https://go.dev/ref/mod) — go.mod files; module paths; versions; module graph and module requirements.
- [Tutorial: Create a Go module](https://go.dev/doc/tutorial/create-module) — Create a module; importing and calling code from another module.

Source-location research checked on 2026-11-15. Independent technical/editorial approval remains pending.

---
Status: DRAFT
Language: Go
Version baseline: Go 1.27 curriculum target; local example evidence is Go 1.23.2 only
Source review: exact source sections identified/opened; independent review pending
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
',
    x.code_language='Go', x.language_version='Go 1.27 curriculum target; local sample evidence Go 1.23.2 only',
    x.code_example='package main

import (
    "fmt"
    "example.com/codivara/billing/money"
)

func main() {
    amount := money.Amount{Cents: 1250}
    fmt.Println(amount.String())
}
', x.expected_output='$12.50
',
    x.walkthrough='1. Inspect the module path in go.mod and identify which directory is the command package.
2. Move a domain type into a separate package and export only the identifiers needed by the caller.
3. Import the local package by its module-qualified path and run `go test ./...`.
4. Inspect go.mod and go.sum after adding a dependency; explain what each records.
5. Run `go mod tidy` and review the diff instead of treating it as a harmless formatting command.', x.project_exercise='Split a small application into `cmd/app` and `internal/money`. Expose a minimal API, keep implementation details unexported, add package tests and document dependency update policy.',
    x.official_source_url='https://go.dev/ref/spec', x.code_sha256='66e932fa23727761127add54ae3ee8912b716431ac25ce94c610819df55e9ed8',
    x.review_status='DRAFT', x.code_verification_status='PENDING', x.status='DRAFT'
WHERE l.slug='go' AND t.slug='packages-modules-and-dependency-management' AND x.slug='packages-modules-and-dependency-management-practical-lab' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='The Go Programming Language Specification', s.source_url='https://go.dev/ref/spec',
    s.source_section_hint='Packages; source file organization; package initialization and program execution; go.mod files; module paths; versions; module graph and module requirements; Create a module; importing and calling code from another module', s.source_version='Go 1.27 curriculum target; source pages identified/opened 2026-11-15',
    s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='TUTORIAL' AND s.content_id=(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug='go') AND slug='packages-modules-and-dependency-management-practical-lab') AND s.source_review_status='PENDING';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Packages, modules and dependency management — Go interview', x.question_text='What is the relationship between Go packages, modules, go.mod and go.sum?', x.short_answer='A package is a set of source files in one directory compiled together. A module is a versioned collection of packages with a module path and go.mod requirements. go.sum records checksums used to verify downloaded module content.',
    x.detailed_answer='Package boundaries are directory-based and define importable units; exported names begin with an uppercase letter. A module can contain many packages and is identified by the module path in go.mod. The module graph resolves required versions and transitive dependencies. go.sum records cryptographic checksums for module content and go.mod files so the Go command can verify downloaded data. `go mod tidy` adds missing and removes unused requirements based on packages/tests in the module; review changes because it can alter the dependency graph. Internal packages provide an import boundary enforced by the Go toolchain, not a security sandbox.', x.difficulty='INTERMEDIATE', x.experience_level='FRESHER',
    x.code_language='Go', x.language_version='Go 1.27 curriculum target; local sample evidence Go 1.23.2 only', x.code_example='package main

import (
    "fmt"
    "example.com/codivara/billing/money"
)

func main() {
    amount := money.Amount{Cents: 1250}
    fmt.Println(amount.String())
}
',
    x.expected_output='$12.50
', x.follow_up_questions='1. Can one module contain multiple packages?
2. What integrity purpose does go.sum serve?
3. What does the internal directory rule enforce?
4. Why should go mod tidy changes be reviewed?',
    x.interviewer_intent='Evaluates whether the candidate can explain Packages, modules and dependency management in Go, distinguish language guarantees from toolchain/runtime behavior, identify a realistic boundary and propose reproducible tests.',
    x.official_source_url='https://go.dev/ref/spec', x.code_sha256='66e932fa23727761127add54ae3ee8912b716431ac25ce94c610819df55e9ed8',
    x.review_status='DRAFT', x.code_verification_status='PENDING', x.status='DRAFT'
WHERE l.slug='go' AND t.slug='packages-modules-and-dependency-management' AND x.slug='packages-modules-and-dependency-management-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='The Go Programming Language Specification', s.source_url='https://go.dev/ref/spec',
    s.source_section_hint='Packages; source file organization; package initialization and program execution; go.mod files; module paths; versions; module graph and module requirements; Create a module; importing and calling code from another module', s.source_version='Go 1.27 curriculum target; source pages identified/opened 2026-11-15',
    s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='INTERVIEW' AND s.content_id=(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug='go') AND slug='packages-modules-and-dependency-management-interview') AND s.source_review_status='PENDING';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Goroutines, channels and select — Go practical lab', x.summary='A topic-specific Go lab for Goroutines, channels and select, with reproducible steps, edge cases, extension work and verification requirements.', x.difficulty='ADVANCED',
    x.estimated_minutes=30, x.prerequisites='Functions, channels and basic concurrency concepts.', x.content_markdown='# Practical lab: Goroutines, channels and select in Go

## Measurable outcome
Coordinate concurrent work with goroutines, channels and select while preventing leaks and unbounded work.

## Prerequisites
Functions, channels and basic concurrency concepts.

## Starting point
The companion example is a complete local Go package. Read the `go.mod` and source before running it; note that local execution evidence is not trusted-runner approval.

**`main.go`**

```go
package main

import (
    "fmt"
    "time"
)

func sum(values []int) <-chan int {
    result := make(chan int, 1)
    go func() {
        total := 0
        for _, value := range values { total += value }
        result <- total
        close(result)
    }()
    return result
}

func main() {
    result := sum([]int{2, 3, 5})
    select {
    case total := <-result:
        fmt.Println("sum:", total)
    case <-time.After(time.Second):
        fmt.Println("timed out")
    }
}
```


**`go.mod`**

```text
module example.com/codivara/concurrency

go 1.23
```

## Guided investigation
1. Trace the worker goroutine and identify which goroutine owns channel closure.
2. Send a bounded number of jobs and collect one result per job.
3. Add a cancellation path and ensure workers can stop when the consumer exits early.
4. Use select to choose between a result and cancellation/deadline.
5. Add a test that detects a blocked sender or goroutine leak under early cancellation.

## Observed local result
```text
sum: 10
```

This is the recorded local Go 1.23.2 result where shown. It is not trusted-runner evidence and does not establish behavior on the curriculum''s Go 1.27 target.

## Extension exercise
Build a bounded worker pool that processes jobs, returns results and stops promptly when a context is cancelled. Define channel ownership and ensure every goroutine has a clear exit path.

## Verification record required before publication
- Exact source files and SHA-256 (`104d69626fea96eeb96a01d3739e169c5fc8cc9bd8cc61ed342f9748417aa5e2` for the primary source shown above).
- Pinned Go toolchain, `go` directive, GOOS/GOARCH and build flags.
- Exact command, clean environment, stdout, stderr and exit status.
- Normal, boundary, invalid-input and cancellation tests appropriate to this topic.
- Trusted-runner identity and passing result; local execution alone is insufficient.
- Independent reviewer confirmation that the example teaches the stated topic.

## Source sections checked
- [The Go Programming Language Specification](https://go.dev/ref/spec) — Channel types; Go statements; Select statements; send and receive operations.

Source-location research checked on 2026-11-15. Independent technical/editorial approval remains pending.

---
Status: DRAFT
Language: Go
Version baseline: Go 1.27 curriculum target; local example evidence is Go 1.23.2 only
Source review: exact source sections identified/opened; independent review pending
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
',
    x.code_language='Go', x.language_version='Go 1.27 curriculum target; local sample evidence Go 1.23.2 only',
    x.code_example='package main

import (
    "fmt"
    "time"
)

func sum(values []int) <-chan int {
    result := make(chan int, 1)
    go func() {
        total := 0
        for _, value := range values { total += value }
        result <- total
        close(result)
    }()
    return result
}

func main() {
    result := sum([]int{2, 3, 5})
    select {
    case total := <-result:
        fmt.Println("sum:", total)
    case <-time.After(time.Second):
        fmt.Println("timed out")
    }
}
', x.expected_output='sum: 10
',
    x.walkthrough='1. Trace the worker goroutine and identify which goroutine owns channel closure.
2. Send a bounded number of jobs and collect one result per job.
3. Add a cancellation path and ensure workers can stop when the consumer exits early.
4. Use select to choose between a result and cancellation/deadline.
5. Add a test that detects a blocked sender or goroutine leak under early cancellation.', x.project_exercise='Build a bounded worker pool that processes jobs, returns results and stops promptly when a context is cancelled. Define channel ownership and ensure every goroutine has a clear exit path.',
    x.official_source_url='https://go.dev/ref/spec', x.code_sha256='104d69626fea96eeb96a01d3739e169c5fc8cc9bd8cc61ed342f9748417aa5e2',
    x.review_status='DRAFT', x.code_verification_status='PENDING', x.status='DRAFT'
WHERE l.slug='go' AND t.slug='goroutines-channels-and-select' AND x.slug='goroutines-channels-and-select-practical-lab' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='The Go Programming Language Specification', s.source_url='https://go.dev/ref/spec',
    s.source_section_hint='Channel types; Go statements; Select statements; send and receive operations', s.source_version='Go 1.27 curriculum target; source pages identified/opened 2026-11-15',
    s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='TUTORIAL' AND s.content_id=(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug='go') AND slug='goroutines-channels-and-select-practical-lab') AND s.source_review_status='PENDING';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Goroutines, channels and select — Go interview', x.question_text='What problem do channels and select solve, and how do you prevent goroutine leaks?', x.short_answer='Goroutines run functions concurrently; channels communicate values and establish synchronization; select waits on multiple channel operations. Prevent leaks by defining cancellation, channel ownership, bounded work and a guaranteed receive/send completion path.',
    x.detailed_answer='A goroutine is a lightweight concurrent execution unit managed by the Go runtime. Channels let goroutines communicate and synchronize; unbuffered sends and receives rendezvous, while buffered channels allow a limited number of queued values. `select` chooses among ready communications and can include a cancellation channel or timer. A goroutine leak occurs when a goroutine remains blocked after its work is no longer needed. Use context cancellation, bounded worker pools, clear channel-closing ownership and tests for early consumer exit. Do not assume select provides fairness or that a buffered channel is a substitute for back-pressure.', x.difficulty='ADVANCED', x.experience_level='FRESHER',
    x.code_language='Go', x.language_version='Go 1.27 curriculum target; local sample evidence Go 1.23.2 only', x.code_example='package main

import (
    "fmt"
    "time"
)

func sum(values []int) <-chan int {
    result := make(chan int, 1)
    go func() {
        total := 0
        for _, value := range values { total += value }
        result <- total
        close(result)
    }()
    return result
}

func main() {
    result := sum([]int{2, 3, 5})
    select {
    case total := <-result:
        fmt.Println("sum:", total)
    case <-time.After(time.Second):
        fmt.Println("timed out")
    }
}
',
    x.expected_output='sum: 10
', x.follow_up_questions='1. Who should close a channel?
2. What is the difference between buffered and unbuffered channels?
3. How does context cancellation stop a blocked worker?
4. Why is a fixed worker pool a form of back-pressure?',
    x.interviewer_intent='Evaluates whether the candidate can explain Goroutines, channels and select in Go, distinguish language guarantees from toolchain/runtime behavior, identify a realistic boundary and propose reproducible tests.',
    x.official_source_url='https://go.dev/ref/spec', x.code_sha256='104d69626fea96eeb96a01d3739e169c5fc8cc9bd8cc61ed342f9748417aa5e2',
    x.review_status='DRAFT', x.code_verification_status='PENDING', x.status='DRAFT'
WHERE l.slug='go' AND t.slug='goroutines-channels-and-select' AND x.slug='goroutines-channels-and-select-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='The Go Programming Language Specification', s.source_url='https://go.dev/ref/spec',
    s.source_section_hint='Channel types; Go statements; Select statements; send and receive operations', s.source_version='Go 1.27 curriculum target; source pages identified/opened 2026-11-15',
    s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='INTERVIEW' AND s.content_id=(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug='go') AND slug='goroutines-channels-and-select-interview') AND s.source_review_status='PENDING';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Synchronization and memory model — Go practical lab', x.summary='A topic-specific Go lab for Synchronization and memory model, with reproducible steps, edge cases, extension work and verification requirements.', x.difficulty='EXPERT',
    x.estimated_minutes=30, x.prerequisites='Goroutines, mutexes and basic shared-memory concepts.', x.content_markdown='# Practical lab: Synchronization and memory model in Go

## Measurable outcome
Establish happens-before relationships for shared state and verify concurrent code with the race detector.

## Prerequisites
Goroutines, mutexes and basic shared-memory concepts.

## Starting point
The companion example is a complete local Go package. Read the `go.mod` and source before running it; note that local execution evidence is not trusted-runner approval.

**`main.go`**

```go
package main

import (
    "fmt"
    "sync"
)

func main() {
    var wg sync.WaitGroup
    var mu sync.Mutex
    total := 0
    for i := 0; i < 3; i++ {
        wg.Add(1)
        go func() {
            defer wg.Done()
            mu.Lock()
            total++
            mu.Unlock()
        }()
    }
    wg.Wait()
    fmt.Println("total:", total)
}
```


**`go.mod`**

```text
module example.com/codivara/synchronization

go 1.23
```

## Guided investigation
1. Run the counter example with multiple goroutines and inspect the final total.
2. Remove the mutex in a separate copy and run `go test -race` or `go run -race` to observe the race detector.
3. Restore synchronization and identify the critical section protected by the mutex.
4. Use a WaitGroup only for lifecycle coordination; do not mistake it for a general data lock.
5. Compare a mutex-protected counter with an atomic counter and document why atomic operations do not make multi-field invariants automatically safe.

## Observed local result
```text
total: 3
```

This is the recorded local Go 1.23.2 result where shown. It is not trusted-runner evidence and does not establish behavior on the curriculum''s Go 1.27 target.

## Extension exercise
Implement a concurrent in-memory metrics accumulator. Define the invariant, protect compound updates, run race detection and write a test that repeats concurrent updates under varied scheduling.

## Verification record required before publication
- Exact source files and SHA-256 (`13a8b93e8b42f703571233c410245676c902d0a092b0ef307fde8bb52a3ce9f7` for the primary source shown above).
- Pinned Go toolchain, `go` directive, GOOS/GOARCH and build flags.
- Exact command, clean environment, stdout, stderr and exit status.
- Normal, boundary, invalid-input and cancellation tests appropriate to this topic.
- Trusted-runner identity and passing result; local execution alone is insufficient.
- Independent reviewer confirmation that the example teaches the stated topic.

## Source sections checked
- [The Go Memory Model](https://go.dev/ref/mem) — Informal Overview; Data Race Free programs; Synchronization; channel, mutex and atomic synchronization.
- [Go standard library: sync](https://pkg.go.dev/sync) — Package sync types and synchronization primitives.
- [Go standard library: sync/atomic](https://pkg.go.dev/sync/atomic) — Package sync/atomic atomic operations.

Source-location research checked on 2026-11-15. Independent technical/editorial approval remains pending.

---
Status: DRAFT
Language: Go
Version baseline: Go 1.27 curriculum target; local example evidence is Go 1.23.2 only
Source review: exact source sections identified/opened; independent review pending
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
',
    x.code_language='Go', x.language_version='Go 1.27 curriculum target; local sample evidence Go 1.23.2 only',
    x.code_example='package main

import (
    "fmt"
    "sync"
)

func main() {
    var wg sync.WaitGroup
    var mu sync.Mutex
    total := 0
    for i := 0; i < 3; i++ {
        wg.Add(1)
        go func() {
            defer wg.Done()
            mu.Lock()
            total++
            mu.Unlock()
        }()
    }
    wg.Wait()
    fmt.Println("total:", total)
}
', x.expected_output='total: 3
',
    x.walkthrough='1. Run the counter example with multiple goroutines and inspect the final total.
2. Remove the mutex in a separate copy and run `go test -race` or `go run -race` to observe the race detector.
3. Restore synchronization and identify the critical section protected by the mutex.
4. Use a WaitGroup only for lifecycle coordination; do not mistake it for a general data lock.
5. Compare a mutex-protected counter with an atomic counter and document why atomic operations do not make multi-field invariants automatically safe.', x.project_exercise='Implement a concurrent in-memory metrics accumulator. Define the invariant, protect compound updates, run race detection and write a test that repeats concurrent updates under varied scheduling.',
    x.official_source_url='https://go.dev/ref/mem', x.code_sha256='13a8b93e8b42f703571233c410245676c902d0a092b0ef307fde8bb52a3ce9f7',
    x.review_status='DRAFT', x.code_verification_status='PENDING', x.status='DRAFT'
WHERE l.slug='go' AND t.slug='synchronization-and-memory-model' AND x.slug='synchronization-and-memory-model-practical-lab' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='The Go Memory Model', s.source_url='https://go.dev/ref/mem',
    s.source_section_hint='Informal Overview; Data Race Free programs; Synchronization; channel, mutex and atomic synchronization; Package sync types and synchronization primitives; Package sync/atomic atomic operations', s.source_version='Go 1.27 curriculum target; source pages identified/opened 2026-11-15',
    s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='TUTORIAL' AND s.content_id=(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug='go') AND slug='synchronization-and-memory-model-practical-lab') AND s.source_review_status='PENDING';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Synchronization and memory model — Go interview', x.question_text='What is a data race in Go, and how do synchronization operations establish visibility?', x.short_answer='A data race is conflicting concurrent access to the same memory location without synchronization, where at least one access writes. Mutexes, channels, atomics and other synchronization operations establish ordering/visibility; use `go test -race` to detect many races in exercised paths.',
    x.detailed_answer='The Go memory model defines when one goroutine’s writes are guaranteed to be visible to another. A data race occurs when concurrent accesses conflict and are not ordered by synchronization. A mutex unlock synchronizes before a later lock returns for the same mutex; channel operations and atomic operations also provide defined synchronization relationships. WaitGroup coordinates completion but does not protect arbitrary shared variables while goroutines are running. The race detector is dynamic: it finds races on executed paths, not all possible races. Correctness still requires an invariant-driven synchronization design and tests under representative concurrency.', x.difficulty='EXPERT', x.experience_level='FRESHER',
    x.code_language='Go', x.language_version='Go 1.27 curriculum target; local sample evidence Go 1.23.2 only', x.code_example='package main

import (
    "fmt"
    "sync"
)

func main() {
    var wg sync.WaitGroup
    var mu sync.Mutex
    total := 0
    for i := 0; i < 3; i++ {
        wg.Add(1)
        go func() {
            defer wg.Done()
            mu.Lock()
            total++
            mu.Unlock()
        }()
    }
    wg.Wait()
    fmt.Println("total:", total)
}
',
    x.expected_output='total: 3
', x.follow_up_questions='1. Why does WaitGroup not replace a mutex for shared writes?
2. What ordering guarantee does a mutex provide?
3. What does a clean race-detector run fail to prove?
4. When are atomics appropriate, and when is a mutex clearer?',
    x.interviewer_intent='Evaluates whether the candidate can explain Synchronization and memory model in Go, distinguish language guarantees from toolchain/runtime behavior, identify a realistic boundary and propose reproducible tests.',
    x.official_source_url='https://go.dev/ref/mem', x.code_sha256='13a8b93e8b42f703571233c410245676c902d0a092b0ef307fde8bb52a3ce9f7',
    x.review_status='DRAFT', x.code_verification_status='PENDING', x.status='DRAFT'
WHERE l.slug='go' AND t.slug='synchronization-and-memory-model' AND x.slug='synchronization-and-memory-model-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='The Go Memory Model', s.source_url='https://go.dev/ref/mem',
    s.source_section_hint='Informal Overview; Data Race Free programs; Synchronization; channel, mutex and atomic synchronization; Package sync types and synchronization primitives; Package sync/atomic atomic operations', s.source_version='Go 1.27 curriculum target; source pages identified/opened 2026-11-15',
    s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='INTERVIEW' AND s.content_id=(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug='go') AND slug='synchronization-and-memory-model-interview') AND s.source_review_status='PENDING';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Context, networking and standard library — Go practical lab', x.summary='A topic-specific Go lab for Context, networking and standard library, with reproducible steps, edge cases, extension work and verification requirements.', x.difficulty='ADVANCED',
    x.estimated_minutes=30, x.prerequisites='Functions, interfaces, error handling and basic networking.', x.content_markdown='# Practical lab: Context, networking and standard library in Go

## Measurable outcome
Propagate request cancellation and deadlines through standard-library calls without storing request context in long-lived structs.

## Prerequisites
Functions, interfaces, error handling and basic networking.

## Starting point
The companion example is a complete local Go package. Read the `go.mod` and source before running it; note that local execution evidence is not trusted-runner approval.

**`main.go`**

```go
package main

import (
    "context"
    "fmt"
    "io"
    "net"
    "time"
)

func main() {
    ctx, cancel := context.WithTimeout(context.Background(), time.Second)
    defer cancel()

    left, right := net.Pipe()
    defer left.Close()
    defer right.Close()
    go func() {
        defer right.Close()
        _, _ = right.Write([]byte("request"))
    }()
    payload := make([]byte, len("request"))
    if _, err := io.ReadFull(left, payload); err != nil {
        panic(err)
    }
    host, port, err := net.SplitHostPort("127.0.0.1:8080")
    if err != nil { panic(err) }
    select {
    case <-ctx.Done():
        fmt.Println("context:", ctx.Err())
    default:
        fmt.Printf("payload=%s endpoint=%s:%s\\n", payload, host, port)
    }
}
```


**`go.mod`**

```text
module example.com/codivara/contextnet

go 1.23
```

## Guided investigation
1. Create a context with a deadline and defer its cancel function.
2. Pass the context explicitly through each operation that may block.
3. Use select on `ctx.Done()` when waiting on a channel or a custom operation.
4. Distinguish cancellation from deadline expiry using `ctx.Err()` and `context.Cause` when appropriate.
5. For an HTTP request, construct it with `http.NewRequestWithContext` and ensure the server/client timeout policy is also explicit.

## Observed local result
```text
payload=request endpoint=127.0.0.1:8080
```

This is the recorded local Go 1.23.2 result where shown. It is not trusted-runner evidence and does not establish behavior on the curriculum''s Go 1.27 target.

## Extension exercise
Build a request handler that fans out to two simulated dependencies, uses one overall deadline, cancels both on client cancellation and returns a distinct error for timeout versus application failure.

## Verification record required before publication
- Exact source files and SHA-256 (`8a57eb4ce95705ebeb7721ea6b03a5edd1571dfc634b23c7cfdd142395ae6ca2` for the primary source shown above).
- Pinned Go toolchain, `go` directive, GOOS/GOARCH and build flags.
- Exact command, clean environment, stdout, stderr and exit status.
- Normal, boundary, invalid-input and cancellation tests appropriate to this topic.
- Trusted-runner identity and passing result; local execution alone is insufficient.
- Independent reviewer confirmation that the example teaches the stated topic.

## Source sections checked
- [Go standard library: context](https://pkg.go.dev/context) — Context type; cancellation; deadlines; request-scoped values.
- [Go standard library: net](https://pkg.go.dev/net) — Dial, Listen, Conn, Listener, IP and host/network operations.

Source-location research checked on 2026-11-15. Independent technical/editorial approval remains pending.

---
Status: DRAFT
Language: Go
Version baseline: Go 1.27 curriculum target; local example evidence is Go 1.23.2 only
Source review: exact source sections identified/opened; independent review pending
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
',
    x.code_language='Go', x.language_version='Go 1.27 curriculum target; local sample evidence Go 1.23.2 only',
    x.code_example='package main

import (
    "context"
    "fmt"
    "io"
    "net"
    "time"
)

func main() {
    ctx, cancel := context.WithTimeout(context.Background(), time.Second)
    defer cancel()

    left, right := net.Pipe()
    defer left.Close()
    defer right.Close()
    go func() {
        defer right.Close()
        _, _ = right.Write([]byte("request"))
    }()
    payload := make([]byte, len("request"))
    if _, err := io.ReadFull(left, payload); err != nil {
        panic(err)
    }
    host, port, err := net.SplitHostPort("127.0.0.1:8080")
    if err != nil { panic(err) }
    select {
    case <-ctx.Done():
        fmt.Println("context:", ctx.Err())
    default:
        fmt.Printf("payload=%s endpoint=%s:%s\\n", payload, host, port)
    }
}
', x.expected_output='payload=request endpoint=127.0.0.1:8080
',
    x.walkthrough='1. Create a context with a deadline and defer its cancel function.
2. Pass the context explicitly through each operation that may block.
3. Use select on `ctx.Done()` when waiting on a channel or a custom operation.
4. Distinguish cancellation from deadline expiry using `ctx.Err()` and `context.Cause` when appropriate.
5. For an HTTP request, construct it with `http.NewRequestWithContext` and ensure the server/client timeout policy is also explicit.', x.project_exercise='Build a request handler that fans out to two simulated dependencies, uses one overall deadline, cancels both on client cancellation and returns a distinct error for timeout versus application failure.',
    x.official_source_url='https://pkg.go.dev/context', x.code_sha256='8a57eb4ce95705ebeb7721ea6b03a5edd1571dfc634b23c7cfdd142395ae6ca2',
    x.review_status='DRAFT', x.code_verification_status='PENDING', x.status='DRAFT'
WHERE l.slug='go' AND t.slug='context-networking-and-standard-library' AND x.slug='context-networking-and-standard-library-practical-lab' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='Go standard library: context', s.source_url='https://pkg.go.dev/context',
    s.source_section_hint='Context type; cancellation; deadlines; request-scoped values; Dial, Listen, Conn, Listener, IP and host/network operations', s.source_version='Go 1.27 curriculum target; source pages identified/opened 2026-11-15',
    s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='TUTORIAL' AND s.content_id=(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug='go') AND slug='context-networking-and-standard-library-practical-lab') AND s.source_review_status='PENDING';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Context, networking and standard library — Go interview', x.question_text='Why should context be passed explicitly, and how do cancellation and deadlines propagate?', x.short_answer='A context carries cancellation, deadlines and request-scoped values across API boundaries. Pass it as the first parameter, propagate it to blocking operations and call cancel functions to release resources; do not store per-request contexts in long-lived structs.',
    x.detailed_answer='Context provides a cancellation tree. A child is cancelled when its parent is cancelled or its own deadline expires; the Done channel closes and Err reports cancellation or deadline exceeded. Functions should accept context explicitly, conventionally as the first parameter, and pass it to database, HTTP and other blocking APIs. A context is not a general-purpose optional-parameter bag: values should be request-scoped metadata crossing API boundaries, not dependencies or configuration. Always call returned cancel functions to release timers/resources, and combine context deadlines with explicit client/server and downstream resource limits.', x.difficulty='ADVANCED', x.experience_level='FRESHER',
    x.code_language='Go', x.language_version='Go 1.27 curriculum target; local sample evidence Go 1.23.2 only', x.code_example='package main

import (
    "context"
    "fmt"
    "io"
    "net"
    "time"
)

func main() {
    ctx, cancel := context.WithTimeout(context.Background(), time.Second)
    defer cancel()

    left, right := net.Pipe()
    defer left.Close()
    defer right.Close()
    go func() {
        defer right.Close()
        _, _ = right.Write([]byte("request"))
    }()
    payload := make([]byte, len("request"))
    if _, err := io.ReadFull(left, payload); err != nil {
        panic(err)
    }
    host, port, err := net.SplitHostPort("127.0.0.1:8080")
    if err != nil { panic(err) }
    select {
    case <-ctx.Done():
        fmt.Println("context:", ctx.Err())
    default:
        fmt.Printf("payload=%s endpoint=%s:%s\\n", payload, host, port)
    }
}
',
    x.expected_output='payload=request endpoint=127.0.0.1:8080
', x.follow_up_questions='1. What is the difference between context cancellation and a deadline?
2. Why should a context not be stored in a long-lived struct?
3. How do you distinguish timeout from a domain error?
4. Does context cancellation forcibly terminate arbitrary CPU-bound code?',
    x.interviewer_intent='Evaluates whether the candidate can explain Context, networking and standard library in Go, distinguish language guarantees from toolchain/runtime behavior, identify a realistic boundary and propose reproducible tests.',
    x.official_source_url='https://pkg.go.dev/context', x.code_sha256='8a57eb4ce95705ebeb7721ea6b03a5edd1571dfc634b23c7cfdd142395ae6ca2',
    x.review_status='DRAFT', x.code_verification_status='PENDING', x.status='DRAFT'
WHERE l.slug='go' AND t.slug='context-networking-and-standard-library' AND x.slug='context-networking-and-standard-library-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='Go standard library: context', s.source_url='https://pkg.go.dev/context',
    s.source_section_hint='Context type; cancellation; deadlines; request-scoped values; Dial, Listen, Conn, Listener, IP and host/network operations', s.source_version='Go 1.27 curriculum target; source pages identified/opened 2026-11-15',
    s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='INTERVIEW' AND s.content_id=(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug='go') AND slug='context-networking-and-standard-library-interview') AND s.source_review_status='PENDING';

UPDATE tutorials x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Testing, profiling and tooling — Go practical lab', x.summary='A topic-specific Go lab for Testing, profiling and tooling, with reproducible steps, edge cases, extension work and verification requirements.', x.difficulty='ADVANCED',
    x.estimated_minutes=30, x.prerequisites='Packages, functions and command-line use of the Go toolchain.', x.content_markdown='# Practical lab: Testing, profiling and tooling in Go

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

This is the recorded local Go 1.23.2 result where shown. It is not trusted-runner evidence and does not establish behavior on the curriculum''s Go 1.27 target.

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
Language: Go
Version baseline: Go 1.27 curriculum target; local example evidence is Go 1.23.2 only
Source review: exact source sections identified/opened; independent review pending
Code verification: PENDING_TRUSTED_RUNNER
Editorial review: PENDING_INDEPENDENT_REVIEW
',
    x.code_language='Go', x.language_version='Go 1.27 curriculum target; local sample evidence Go 1.23.2 only',
    x.code_example='package billing

func Add(a, b int) int { return a + b }
', x.expected_output='ok  	example.com/codivara/testing	1.011s	coverage: 100.0% of statements
',
    x.walkthrough='1. Run `go test ./...` and inspect failures rather than relying on `go run` output.
2. Use table-driven cases for valid, boundary and invalid input.
3. Add a fuzz target whose input is arbitrary bytes and ensure the function does not panic.
4. Run `go test -race -cover ./...` and record both the race and coverage result.
5. Use a benchmark or CPU/heap profile only after defining a representative workload and baseline; do not infer production performance from a tiny sample.', x.project_exercise='Create a package with table tests, a fuzz test and a benchmark. Record Go version, command, seed corpus, race/coverage output and benchmark environment; document why coverage percentage is not a correctness proof.',
    x.official_source_url='https://go.dev/doc/tutorial/add-a-test', x.code_sha256='667f1fd63dce4b8cb0c66d3d3a43d6ed7fba3964d52c000dd533a90e0f63c71f',
    x.review_status='DRAFT', x.code_verification_status='PENDING', x.status='DRAFT'
WHERE l.slug='go' AND t.slug='testing-profiling-and-tooling' AND x.slug='testing-profiling-and-tooling-practical-lab' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='Add a test — Go tutorial', s.source_url='https://go.dev/doc/tutorial/add-a-test',
    s.source_section_hint='Testing package; _test.go naming; go test; valid and invalid test cases; Profiling; tracing; debugging; runtime statistics and events; Fuzz tests and generated inputs; Coverage instrumentation and integration-test coverage', s.source_version='Go 1.27 curriculum target; source pages identified/opened 2026-11-15',
    s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='TUTORIAL' AND s.content_id=(SELECT id FROM tutorials WHERE language_id=(SELECT id FROM languages WHERE slug='go') AND slug='testing-profiling-and-tooling-practical-lab') AND s.source_review_status='PENDING';

UPDATE interview_questions x JOIN languages l ON l.id=x.language_id JOIN language_topics t ON t.id=x.topic_id
SET x.title='Testing, profiling and tooling — Go interview', x.question_text='How do Go unit tests, fuzzing, race detection and profiling complement each other?', x.short_answer='Unit tests assert known behavior; fuzzing explores generated inputs; the race detector finds exercised data races; coverage measures executed code; benchmarks and profiles help explain performance. Each tool answers a different question and none alone proves correctness.',
    x.detailed_answer='The `testing` package provides tests, benchmarks and fuzz targets. Table-driven tests make boundary cases explicit and reduce duplication. Fuzzing explores inputs beyond hand-written examples and can retain a failing input as a regression corpus. `-race` instruments executed paths for data races. Coverage reports which statements were executed, not whether assertions are sufficient. Benchmarks need stable, representative workloads and controlled environments; CPU and heap profiles should guide optimization rather than justify guesses. Record toolchain version, command, flags and environment so evidence can be reproduced.', x.difficulty='ADVANCED', x.experience_level='FRESHER',
    x.code_language='Go', x.language_version='Go 1.27 curriculum target; local sample evidence Go 1.23.2 only', x.code_example='package billing

func Add(a, b int) int { return a + b }
',
    x.expected_output='ok  	example.com/codivara/testing	1.011s	coverage: 100.0% of statements
', x.follow_up_questions='1. Why is 100% statement coverage not a proof of correctness?
2. How does a fuzz failure become a regression test?
3. What does the race detector instrument?
4. When should CPU profiling precede an optimization?',
    x.interviewer_intent='Evaluates whether the candidate can explain Testing, profiling and tooling in Go, distinguish language guarantees from toolchain/runtime behavior, identify a realistic boundary and propose reproducible tests.',
    x.official_source_url='https://go.dev/doc/tutorial/add-a-test', x.code_sha256='667f1fd63dce4b8cb0c66d3d3a43d6ed7fba3964d52c000dd533a90e0f63c71f',
    x.review_status='DRAFT', x.code_verification_status='PENDING', x.status='DRAFT'
WHERE l.slug='go' AND t.slug='testing-profiling-and-tooling' AND x.slug='testing-profiling-and-tooling-interview' AND x.status='DRAFT' AND x.review_status='DRAFT';

UPDATE learning_content_sources s
SET s.source_title='Add a test — Go tutorial', s.source_url='https://go.dev/doc/tutorial/add-a-test',
    s.source_section_hint='Testing package; _test.go naming; go test; valid and invalid test cases; Profiling; tracing; debugging; runtime statistics and events; Fuzz tests and generated inputs; Coverage instrumentation and integration-test coverage', s.source_version='Go 1.27 curriculum target; source pages identified/opened 2026-11-15',
    s.source_review_status='PENDING', s.source_reviewed_by=NULL, s.source_reviewed_at=NULL, s.source_review_notes=NULL
WHERE s.content_type='INTERVIEW' AND s.content_id=(SELECT id FROM interview_questions WHERE language_id=(SELECT id FROM languages WHERE slug='go') AND slug='testing-profiling-and-tooling-interview') AND s.source_review_status='PENDING';
