# Session 1 source-section research — Go and TypeScript (V39)

**Research date:** 2026-11-15  
**Purpose:** Record topic-level official documentation sections that were opened and checked for relevance. This is source-location research, not independent editorial approval or code verification.

## Go — 12/12 topics mapped

The Go language specification currently identifies language version go1.27. The standard library pages consulted identify go1.27.4. Toolchain, module, workspace, memory-model, diagnostics and API behavior are documented separately from core language semantics.

| Topic | Opened source sections |
|---|---|
| Toolchain, workspace and package structure | [Download and install](https://go.dev/doc/install); [Create a Go module](https://go.dev/doc/tutorial/create-module); [Multi-module workspaces](https://go.dev/doc/tutorial/workspaces) |
| Declarations, types and zero values | [Go specification](https://go.dev/ref/spec): Declarations and scope; Types; Properties of types and values |
| Control flow, functions and multiple returns | [Go specification](https://go.dev/ref/spec): Statements; Function declarations; Method declarations; Calls; Function literals; return statements |
| Arrays, slices, maps and strings | [Go specification](https://go.dev/ref/spec): String types; Array types; Slice types; Map types; indexing and slice expressions |
| Structs, methods and embedding | [Go specification](https://go.dev/ref/spec): Struct types; embedded fields; Method declarations; method sets |
| Interfaces and type assertions | [Go specification](https://go.dev/ref/spec): Interface types; type sets; implementations; Type assertions; type switch statements |
| Errors, panic and recover | [Go specification](https://go.dev/ref/spec): Errors; Run-time panics; [Defer, Panic, and Recover](https://go.dev/blog/defer-panic-and-recover) |
| Packages, modules and dependency management | [Go specification](https://go.dev/ref/spec): Packages; source file organization; initialization; [Go Modules Reference](https://go.dev/ref/mod); [Create a Go module](https://go.dev/doc/tutorial/create-module) |
| Goroutines, channels and select | [Go specification](https://go.dev/ref/spec): Channel types; Go statements; Select statements; send and receive operations |
| Synchronization and memory model | [Go Memory Model](https://go.dev/ref/mem): Informal Overview; data races; synchronization; [sync](https://pkg.go.dev/sync); [sync/atomic](https://pkg.go.dev/sync/atomic) |
| Context, networking and standard library | [context package](https://pkg.go.dev/context): Context, cancellation, deadlines and request-scoped values; [net package](https://pkg.go.dev/net): dialing, listeners, connections and IP/network APIs |
| Testing, profiling and tooling | [Add a test](https://go.dev/doc/tutorial/add-a-test); [Diagnostics](https://go.dev/doc/diagnostics): profiling, tracing, debugging and runtime statistics; [Fuzzing](https://go.dev/doc/security/fuzz/); [Coverage profiling](https://go.dev/doc/build-cover) |

## Go example execution evidence (separate from source mapping)

All 12 Go reference examples now have complete source packages under `content/examples/go/`. They were run locally with Go 1.23.2 on linux/amd64; all 12 passed. The race-sensitive synchronization example was run with `go run -race`; the testing/tooling example used `go test -race -cover`. Exact file hashes and stdout are stored in `content/go-track-execution-evidence-v1.json`.

This is **not** Go 1.27 verification and is **not** trusted-runner evidence. The current trusted runner supports Python, Java, C++ and Node.js only. Go support and a pinned Go 1.27 runner image remain required before the Go content can pass its execution gate.

## TypeScript — 11/12 complete; 1 partial

The TypeScript Handbook is maintained official documentation, not a formal language standard. Examples must pin TypeScript compiler version, ECMAScript target, module mode and runtime/host separately. The TypeScript 6.0 release notes were opened for current-version context.

| Topic | Opened source sections |
|---|---|
| Setup, compiler and project configuration | [What is tsconfig.json](https://www.typescriptlang.org/docs/handbook/tsconfig-json.html); [TSConfig Reference](https://www.typescriptlang.org/tsconfig/); [TypeScript 6.0 release notes](https://www.typescriptlang.org/docs/handbook/release-notes/typescript-6-0.html) |
| Everyday types and inference | [Everyday Types](https://www.typescriptlang.org/docs/handbook/2/everyday-types.html): primitives; arrays; any; variable annotations; type inference; null/undefined |
| Functions, object types and arrays | [More on Functions](https://www.typescriptlang.org/docs/handbook/2/functions.html); [Object Types](https://www.typescriptlang.org/docs/handbook/2/objects.html); Everyday Types: arrays and tuples |
| Unions, intersections and narrowing | [Narrowing](https://www.typescriptlang.org/docs/handbook/2/narrowing.html): guards, discriminated unions and exhaustiveness; Everyday Types: unions and intersections |
| Interfaces, aliases and structural typing | Everyday Types: type aliases and interfaces; [Type Compatibility](https://www.typescriptlang.org/docs/handbook/type-compatibility.html): structural subtyping and soundness |
| Generics and reusable APIs | [Generics](https://www.typescriptlang.org/docs/handbook/2/generics.html): generic functions, types, classes and constraints |
| Classes and access modifiers | [Classes](https://www.typescriptlang.org/docs/handbook/2/classes.html): members, visibility, inheritance, static and abstract classes |
| Modules, declaration files and resolution | [Modules](https://www.typescriptlang.org/docs/handbook/2/modules.html); [Modules Reference](https://www.typescriptlang.org/docs/handbook/modules/reference.html); [Declaration Files — Introduction](https://www.typescriptlang.org/docs/handbook/declaration-files/introduction.html) |
| Conditional, mapped and template-literal types | [Creating Types from Types](https://www.typescriptlang.org/docs/handbook/2/types-from-types.html): conditional, mapped and template-literal types; keyof and indexed access |
| Utility types and type-level programming | [Utility Types](https://www.typescriptlang.org/docs/handbook/utility-types.html): Partial, Required, Readonly, Pick, Omit, Record, Exclude, Extract, NonNullable, ReturnType, Parameters and Awaited |
| JavaScript interoperability and runtime validation | **Partial:** [JS Projects Utilizing TypeScript](https://www.typescriptlang.org/docs/handbook/intro-to-js-ts.html): JSDoc and @ts-check; [Type Checking JavaScript Files](https://www.typescriptlang.org/docs/handbook/type-checking-javascript-files.html). A dedicated source for runtime validation of untrusted input and a complete explanation are still required. |
| Compiler options, build and project references | [TSConfig Reference](https://www.typescriptlang.org/tsconfig/); [tsc CLI Options](https://www.typescriptlang.org/docs/handbook/compiler-options.html); [Project References](https://www.typescriptlang.org/docs/handbook/project-references.html) |

## Remaining source work

- 144 topics across C, C++, C#, Dart, Java, JavaScript, Kotlin, PHP, Ruby, Rust, SQL and Swift have not yet had exact source sections opened and mapped.
- The TypeScript interoperability/runtime-validation topic is partial. TypeScript's static checking does not establish runtime validity of untrusted values; this lesson needs an explicit runtime-validation source and careful separation of compile-time and runtime guarantees.
- All 540 records remain `DRAFT`. All independent editorial reviews remain pending. Source mapping alone does not change publication eligibility.
- No code-bearing record is promoted to trusted-runner verified by this research increment.
